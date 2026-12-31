import { PITCH, YAW } from "../data/visual";
import type { Vec } from "./algebra";

export type Camara = {
  W: number;
  H: number;
  DPR: number;
  yaw: number;
  pitch: number;
  zoom: number;
  panX: number;
  panY: number;
  a4: number;
  focal?: boolean;
  fov: number;
  vis: number;
  d?: number;
};

/** Con más FOV la perspectiva se acentúa; en 0 es isométrica. */
export const FOV_MAX = 2;
export const FOV_DEF = 1;
/** De 0 a 1: qué tan lejos se ve la retícula, de la cuarta parte a cuatro veces lo de en medio. */
export const VIS_DEF = 0.5;

/** Con lo que abre. */
export const VISTA_INICIAL = { yaw: YAW, pitch: PITCH, zoom: 1, panX: 0, panY: 0, a4: 0, vis: VIS_DEF };

export function rot(cam: Pick<Camara, "yaw" | "pitch" | "d">, v: Vec): Vec {
  const c = Math.cos(cam.yaw);
  const q = Math.sin(cam.yaw);
  if (cam.d === 2) return [c * v[0] + q * v[2], v[1], -q * v[0] + c * v[2]];
  let [x, y, z] = [c * v[0] - q * v[1], q * v[0] + c * v[1], v[2]];
  const cp = Math.cos(cam.pitch);
  const qp = Math.sin(cam.pitch);
  [y, z] = [cp * y - qp * z, qp * y + cp * z];
  return [x, y, z];
}

export function unrot(cam: Pick<Camara, "yaw" | "pitch" | "d">, v: Vec): Vec {
  const c = Math.cos(cam.yaw);
  const q = Math.sin(cam.yaw);
  if (cam.d === 2) return [c * v[0] - q * v[2], v[1], q * v[0] + c * v[2]];
  const cp = Math.cos(cam.pitch);
  const qp = Math.sin(cam.pitch);
  const y = cp * v[1] + qp * v[2];
  const z = -qp * v[1] + cp * v[2];
  return [c * v[0] + q * y, -q * v[0] + c * y, z];
}

export const R_BASE = (cam: Pick<Camara, "W" | "H">) => Math.max(Math.min(cam.W, cam.H) * 0.42, 1e-6);

const ZOOM_MIN = 1e-30;
const ZOOM_MAX = 1e30;

export function limitaZoom(z: number) {
  if (!Number.isFinite(z) || !(z > 0)) return 1;
  return Math.max(ZOOM_MIN, Math.min(ZOOM_MAX, z));
}

/** En una línea o un plano el zoom va en los ejes, no en la cámara. */
const zoomVista = (cam: Pick<Camara, "zoom" | "d">) => (cam.d === 1 || cam.d === 2 ? 1 : limitaZoom(cam.zoom));

export const R0 = (cam: Camara) => R_BASE(cam) * zoomVista(cam);

/** Distancia de la cámara con FOV 1. */
const DIST = 8;

/** Ángulo con el que lo que está en el centro mide siempre lo mismo. */
export function fovPerspectiva(cam: Pick<Camara, "W" | "H" | "fov">) {
  return (2 * Math.atan((cam.H / 2 / R_BASE(cam) * cam.fov) / DIST) * 180) / Math.PI;
}

export function camaraDe(hs: Camara & {
  enCero?: () => boolean;
  ESP?: { d: number; en: boolean };
  VT: { fov: number };
}): Camara {
  const cero = !!hs.enCero?.();
  const d = cero ? hs.ESP?.d : undefined;
  const fov = hs.VT.fov;
  return {
    W: hs.W, H: hs.H, DPR: hs.DPR, yaw: hs.yaw, pitch: hs.pitch,
    zoom: hs.zoom, panX: hs.panX, panY: hs.panY, a4: hs.a4,
    d, vis: hs.vis, fov,
    focal: !!(cero && hs.ESP?.en && (d ?? 0) >= 3 && fov > 0),
  };
}

export function dolly(estado: { zoom: number; panX: number; panY: number }, factor: number) {
  const z0 = limitaZoom(estado.zoom);
  const z = limitaZoom(z0 * factor);
  estado.panX *= z / z0;
  estado.panY *= z / z0;
  estado.zoom = z;
}

export function distVista(cam: Pick<Camara, "zoom" | "d" | "focal" | "fov">) {
  return cam.focal ? DIST / cam.fov / zoomVista(cam) : DIST;
}

/** Con poco FOV la cámara está muy lejos: se recorta cerca del dibujo para no perder precisión en la profundidad. */
export function nearVista(cam: Pick<Camara, "zoom" | "d" | "focal" | "fov">) {
  const D = distVista(cam);
  return Math.max(Number.MIN_VALUE, D * 0.0025, D - (5 * DIST) / zoomVista(cam));
}

/** Cuánto agranda la perspectiva lo que está a esa profundidad. */
export function fuga(cam: Pick<Camara, "zoom" | "d" | "focal" | "fov">, y: number) {
  const D = distVista(cam);
  return cam.focal ? D / Math.max(nearVista(cam), D + y) : 1;
}

export function scr(cam: Camara, r: Vec) {
  const k = fuga(cam, r[1]);
  return {
    x: cam.W / 2 + cam.panX + R0(cam) * r[0] * k,
    y: cam.H / 2 + cam.panY - R0(cam) * r[2] * k,
    d: r[1],
  };
}

export const f = (v: number) => v.toFixed(2);

type Proyeccion = {
  rot: (v: Vec) => Vec;
  scr: (v: Vec) => ReturnType<typeof scr>;
  R0: () => number;
};

export function proyeccion(cam: Camara | Proyeccion): Proyeccion {
  if ("rot" in cam) return cam;
  return { rot: (v) => rot(cam, v), scr: (v) => scr(cam, v), R0: () => R0(cam) };
}
