/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `score.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `score.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import type { VerovioToolkit as Toolkit } from "verovio/esm";

/** Ancho de página con el que el sistema sigue en una sola línea. */
const MIN_PAGE_WIDTH = 600;

type Session = { toolkit: Toolkit; mei: string };

let session: Promise<Session> | null = null;
let queue: Promise<unknown> = Promise.resolve();
const drawn = new Map<string, Promise<string>>();

const UNREADABLE = "Verovio no pudo leer el boceto";
/** Holgura del viewBox, en unidades de la página, para que el trazo no se corte. */
const CROP_PAD = 0.5;

function loadSession(): Promise<Session> {
  session ??= (async () => {
    try {
      const [{ default: createVerovioModule }, { VerovioToolkit }] = await Promise.all([
        import("verovio/wasm"),
        import("verovio/esm"),
      ]);
      const toolkit: Toolkit = new VerovioToolkit(await createVerovioModule());
      const response = await fetch("/score/demo-a.mei");
      if (!response.ok) throw new Error(UNREADABLE);
      return { toolkit, mei: await response.text() };
    } catch (error) {
      session = null;
      throw error;
    }
  })();
  return session;
}

/** El sistema único se justifica al ancho de la caja. El alto es el del trazo. */
async function engrave(width: number): Promise<string> {
  const { toolkit, mei } = await loadSession();
  toolkit.setOptions({
    svgViewBox: true,
    svgHtml5: true,
    svgRemoveXlink: true,
    header: "none",
    footer: "none",
    pageMarginTop: 0,
    pageMarginBottom: 0,
    pageMarginLeft: 0,
    pageMarginRight: 0,
    adjustPageHeight: true,
    adjustPageWidth: false,
    justifyVertically: false,
    minLastJustification: 0,
    scale: 100,
    pageWidth: Math.max(MIN_PAGE_WIDTH, Math.round(width)),
  });
  if (!toolkit.loadData(mei)) throw new Error(UNREADABLE);
  return crop(toolkit.renderToSVG(1));
}

type Box = { x: number; y: number; width: number; height: number };

/**
 * getBBox de un glifo incluye el cuerpo de la fuente, aire encima del trazo.
 * Aquí la caja es la del trazo, en coordenadas de la página.
 */
function inkBox(page: SVGGraphicsElement): Box | null {
  const pageCtm = page.getCTM();
  const svg = page.ownerSVGElement;
  if (!pageCtm || !svg) return null;
  const inverse = pageCtm.inverse();
  const context = document.createElement("canvas").getContext("2d");
  const point = svg.createSVGPoint();
  let minX = Infinity;
  let minY = Infinity;
  let maxX = -Infinity;
  let maxY = -Infinity;

  const include = (el: SVGGraphicsElement, left: number, top: number, right: number, bottom: number) => {
    const ctm = el.getCTM();
    if (!ctm) return;
    for (const [x, y] of [
      [left, top],
      [right, top],
      [left, bottom],
      [right, bottom],
    ] as const) {
      point.x = x;
      point.y = y;
      const user = point.matrixTransform(ctm).matrixTransform(inverse);
      minX = Math.min(minX, user.x);
      minY = Math.min(minY, user.y);
      maxX = Math.max(maxX, user.x);
      maxY = Math.max(maxY, user.y);
    }
  };

  if (context) {
    for (const tspan of page.querySelectorAll("tspan")) {
      if (tspan.querySelector("tspan") || !(tspan instanceof SVGGraphicsElement)) continue;
      const box = tspan.getBBox();
      if (!box.width && !box.height) continue;
      const size = tspan.getAttribute("font-size");
      const family = tspan.getAttribute("font-family") ?? "Times, serif";
      let above = 0;
      let below = 0;
      if (size) {
        context.font = `${size} ${family}`;
        const metrics = context.measureText(tspan.textContent ?? "");
        above = Math.max(0, metrics.fontBoundingBoxAscent - metrics.actualBoundingBoxAscent);
        below = Math.max(0, metrics.fontBoundingBoxDescent - metrics.actualBoundingBoxDescent);
      }
      include(tspan, box.x, box.y + above, box.x + box.width, box.y + box.height - below);
    }
  }

  for (const el of page.querySelectorAll("path, rect, line, polyline, polygon, use")) {
    if (!(el instanceof SVGGraphicsElement)) continue;
    const box = el.getBBox();
    if (!box.width && !box.height) continue;
    include(el, box.x, box.y, box.x + box.width, box.y + box.height);
  }

  if (!Number.isFinite(minX) || maxX <= minX || maxY <= minY) return null;
  return { x: minX, y: minY, width: maxX - minX, height: maxY - minY };
}

/**
 * El margen de página en 0 deja una franja sobre el sistema.
 * El viewBox se recorta a la caja del trazo.
 */
async function crop(markup: string): Promise<string> {
  if (typeof document === "undefined") return markup;
  const host = document.createElement("div");
  host.style.cssText = "position:fixed;left:-10000px;top:0";
  host.innerHTML = markup;
  document.body.appendChild(host);
  try {
    const outer = host.querySelector("svg");
    const page = outer?.querySelector(".page-margin");
    if (!(outer instanceof SVGSVGElement) || !outer.viewBox.baseVal.width) return markup;
    if (!(page instanceof SVGGraphicsElement)) return markup;
    await document.fonts.ready;
    const box = inkBox(page) ?? page.getBBox();
    if (!box.width || !box.height) return markup;
    const inner = outer.querySelector(":scope > svg");
    const n = (value: number) => Math.round(value * 100) / 100;
    if (inner instanceof SVGSVGElement && inner.viewBox.baseVal.width) {
      const scale = inner.viewBox.baseVal.width / outer.viewBox.baseVal.width;
      const pad = CROP_PAD * scale;
      inner.setAttribute(
        "viewBox",
        `${n(box.x - pad)} ${n(box.y - pad)} ${n(box.width + pad * 2)} ${n(box.height + pad * 2)}`,
      );
      outer.setAttribute("viewBox", `0 0 ${n((box.width + pad * 2) / scale)} ${n((box.height + pad * 2) / scale)}`);
    }
    return outer.outerHTML;
  } finally {
    host.remove();
  }
}

/** Graba el boceto al ancho de la caja y reutiliza ese SVG. */
let current = "";

export function drawScore(width: number): Promise<string> {
  const key = String(Math.round(width));
  current = key;
  const cached = drawn.get(key);
  if (cached) return cached;
  const pending = queue.then(() => engrave(Number(key)));
  queue = pending.then(
    () => undefined,
    () => undefined,
  );
  drawn.set(key, pending);
  pending.then(
    () => {
      if (current !== key) drawn.delete(key);
    },
    () => {
      if (drawn.get(key) === pending) drawn.delete(key);
    },
  );
  return pending;
}
