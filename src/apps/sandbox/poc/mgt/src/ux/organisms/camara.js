import { limitaZoom } from "../../logic/camara.ts";
import { montaRegula } from "../molecules/regula.js";
import { selector, marca } from "../molecules/select.js";

export function instalarCamara(HS) {
  HS.CAMARAS = [
    ["Frente", [0, 0], "square"],
    ["Reverso", [Math.PI, 0], "square-rotated"],
    ["Izquierda", [-Math.PI / 2, 0], "arrow-left"],
    ["Derecha", [Math.PI / 2, 0], "arrow-right"],
    ["Superior", [0, -Math.PI / 2], "arrow-up"],
    ["Inferior", [0, Math.PI / 2], "arrow-down"],
    ["Libre", [-Math.PI / 4, Math.asin(1 / Math.sqrt(3))], "cube"],
  ];
  HS.FOVS = [["Isométrica", "cube"], ["Focal", "frustum"], ["Angular", "perspective"]];
  HS.centra = () => {
    const [y, p] = HS.enCero() ? HS.CAMARAS[HS.VT.cam][1] : [HS.YAW, HS.PITCH];
    const [z, x, v] = HS.enCero() ? HS.encuadre() : [1, 0, 0];
    HS.centro = {
      z: HS.zoom, x: HS.panX, y: HS.panY, z1: z, x1: x, y1: v,
      y0: HS.yaw, dy: ((y - HS.yaw) % HS.TAU + HS.TAU * 1.5) % HS.TAU - Math.PI,
      p0: HS.pitch, p1: p, p: 0,
    };
  };
  HS.$("c").onclick = () => HS.centra();
  HS.$("tema").onclick = () => {
    HS.TEMA = HS.CICLO[(HS.CICLO.indexOf(HS.TEMA) + 1) % 3];
    HS.aplicaTema();
  };

  const menu = (id, llena, alElegir, pinta) => {
    const caja = HS.$(id), b = caja?.querySelector("button"), m = caja?.querySelector(".menu");
    if (!caja || !b || !m) return () => {};
    if (llena) m.innerHTML = llena();
    const pon = () => pinta(caja, b, m);
    selector(HS, b, m, alElegir && (d => { alElegir(d); pon(); }), pon);
    pon();
    return pon;
  };

  HS.ponCam = menu("fov",
    () => HS.CAMARAS.map(([n,, i], k) => `<button data-cam="${k}" role="menuitem"><i class="ti ti-${i}"></i>${n}</button>`).join(""),
    ({ cam }) => { HS.VT.cam = +cam; HS.VT.camEle = true; HS.centra(); },
    (_, b, m) => {
      HS.fundeIcono(b, "ti ti-" + HS.CAMARAS[HS.VT.cam][2]);
      HS.rotula(b, "Orientación");
      marca(m, "cam", HS.VT.cam);
    });

  HS.ponFov = (() => {
    const caja = HS.$("persp"), b = caja?.querySelector("button"), m = caja?.querySelector(".menu");
    const rango = montaRegula(m?.querySelector(".regula"));
    if (!caja || !b || !m || !rango) return () => {};
    const sliderDe = fov => String(2 - fov);
    const pon = () => {
      const ok = HS.enCero() && HS.ESP.en && HS.ESP.d >= 3;
      caja.hidden = !ok;
      HS.apaga(b, m, ok);
      if (ok) HS.rotula(b, "FOV");
      HS.fundeIcono(b, "ti ti-photo-sensor-3");
      const v = sliderDe(HS.VT.fov);
      if (rango.value !== v) rango.value = v;
      rango.disabled = !ok;
      rango.setAttribute("aria-valuetext", HS.FOVS[HS.VT.fov]?.[0] ?? "");
    };
    selector(HS, b, m, null, pon);
    rango.addEventListener("input", () => {
      const fov = Math.max(0, Math.min(2, Math.round(2 - +rango.value)));
      if (fov === HS.VT.fov) return;
      HS.VT.fov = fov;
      HS.VT.fovEle = true;
      rango.setAttribute("aria-valuetext", HS.FOVS[fov][0]);
    });
    pon();
    return pon;
  })();

  HS.centrar = dt => {
    if (!HS.centro) return;
    const c = HS.centro;
    c.p = Math.min(1, c.p + dt / HS.DIS);
    const e = HS.ease(c.p);
    HS.zoom = limitaZoom(c.z ** (1 - e) * c.z1 ** e);
    HS.panX = c.x + (c.x1 - c.x) * e;
    HS.panY = c.y + (c.y1 - c.y) * e;
    HS.yaw = c.y0 + c.dy * e;
    HS.pitch = c.p0 + (c.p1 - c.p0) * e;
    if (c.p === 1) HS.centro = null;
  };

  HS.tg = (id, get, set, on, off) => {
    const el = HS.$(id);
    const show = () => {
      const t = get() ? on : off, l = el.querySelector("span");
      el.classList.toggle("on", get());
      el.setAttribute("aria-pressed", String(!!get()));
      if (l) l.textContent = t;
      else {
        HS.rotula(el, t);
        if (HS.tipDeGet() === el) HS.muestra(el);
      }
    };
    el.onclick = () => { set(!get()); show(); };
    show();
    return show;
  };

  HS.GIROS = [
    ["Levógiro", "arrow-left", -1, 0, 0], ["Dextrógiro", "arrow-right", 1, 0, 0],
    ["Ascendente", "arrow-up", 0, -1, 0], ["Descendente", "arrow-down", 0, 1, 0],
    ["Sinistroascendente", "arrow-up-left", -1, -1, 0], ["Dextroascendente", "arrow-up-right", 1, -1, 0],
    ["Sinistrodescendente", "arrow-down-left", -1, 1, 0], ["Dextrodescendente", "arrow-down-right", 1, 1, 0],
    ["Centrípeto", "arrows-minimize", 0, 0, 1], ["Centrífugo", "arrows-maximize", 0, 0, -1],
  ];
  const GIRO_DEF = 1;
  HS.GIRO_DEF = GIRO_DEF;
  HS.giro = Number.isInteger(HS.giro) ? HS.giro : GIRO_DEF;
  const camBloqueada = () => HS.enCero() && (!HS.ESP.en || HS.ESP.d < 2);

  HS.camara = menu("p",
    () => HS.GIROS.map(([n, i], k) => `<button data-giro="${k}"${k >= 8 ? " data-d3" : ""} role="menuitem"><i class="ti ti-${i}"></i>${n}</button>`).join(""),
    ({ giro }) => { HS.giro = +giro; },
    (_, b, m) => {
      const off = camBloqueada();
      HS.apaga(b, m, !off);
      const d3 = !HS.enCero() || HS.ESP.en && HS.ESP.d >= 3;
      for (const x of m.querySelectorAll("[data-d3]")) { x.hidden = !d3; x.disabled = !d3; }
      if (!d3 && HS.giro >= 8) HS.giro = GIRO_DEF;
      const g = HS.GIROS[HS.giro] ?? HS.GIROS[GIRO_DEF];
      HS.giro = HS.GIROS[HS.giro] ? HS.giro : GIRO_DEF;
      HS.fundeIcono(b, "ti ti-" + g[1]);
      if (!off) HS.rotula(b, g[0]);
      marca(m, "giro", HS.giro);
      if (!off && HS.tipDeGet() === b) HS.muestra(b);
    });

  HS.play = (() => {
    const boton = HS.$("run");
    const pon = () => {
      const off = camBloqueada();
      HS.apaga(boton, null, !off);
      if (off) HS.run = false;
      const on = !!HS.run;
      boton.classList.toggle("on", on);
      boton.setAttribute("aria-pressed", String(on));
      HS.fundeIcono(boton, on ? "ti ti-player-pause" : "ti ti-player-play");
      if (!off) HS.rotula(boton, on ? "Pausa" : "Play");
      if (!off && HS.tipDeGet() === boton) HS.muestra(boton);
    };
    boton.onclick = () => { if (camBloqueada()) return; HS.run = !HS.run; pon(); };
    pon();
    return pon;
  })();

  function giro(id, clave, bloqueado, activo = "Pausar Giro", inactivo = "Giro") {
    const boton = HS.$(id);
    const pinta = HS.tg(id, () => HS[clave], v => { HS[clave] = v && !bloqueado(); }, activo, inactivo);
    return () => {
      const off = bloqueado();
      HS.apaga(boton, null, !off);
      if (off) HS[clave] = false;
      pinta();
      if (off) HS.rotula(boton, null);
    };
  }
  HS.giro4 = giro("g", "run4", () => HS.enCero() && (!HS.ESP.en || HS.ESP.d !== 4));
  HS.giroForma = giro("b", "sweep", () => HS.tab !== 1);
  const giros = () => { HS.camara(); HS.play(); HS.giro4(); HS.giroForma(); };
  const pintaPanel = HS.sbPinta;
  HS.sbPinta = () => { pintaPanel(); giros(); HS.ponCam(); HS.ponFov(); };
  giros();
  HS.tg("f", () => HS.flow, v => { HS.flow = v; }, "Detener flujo", "Flujo de direcciones");
}
