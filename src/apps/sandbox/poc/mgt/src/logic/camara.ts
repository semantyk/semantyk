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
  fov?: number;
  d?: number;
  faz?: boolean;
};

export function camaraInicial(): Camara {
  return {
    W: 800,
    H: 600,
    DPR: 1,
    yaw: YAW,
    pitch: PITCH,
    zoom: 1,
    panX: 0,
    panY: 0,
    a4: 0,
  };
}

export function rot(cam: Pick<Camara, "yaw" | "pitch" | "faz">, v: Vec): Vec {
  const c = Math.cos(cam.yaw);
  const q = Math.sin(cam.yaw);
  if (cam.faz) return [c * v[0] + q * v[2], v[1], -q * v[0] + c * v[2]];
  let [x, y, z] = [c * v[0] - q * v[1], q * v[0] + c * v[1], v[2]];
  const cp = Math.cos(cam.pitch);
  const qp = Math.sin(cam.pitch);
  [y, z] = [cp * y - qp * z, qp * y + cp * z];
  return [x, y, z];
}

export function unrot(cam: Pick<Camara, "yaw" | "pitch" | "faz">, v: Vec): Vec {
  const c = Math.cos(cam.yaw);
  const q = Math.sin(cam.yaw);
  if (cam.faz) return [c * v[0] - q * v[2], v[1], q * v[0] + c * v[2]];
  const cp = Math.cos(cam.pitch);
  const qp = Math.sin(cam.pitch);
  const y = cp * v[1] + qp * v[2];
  const z = -qp * v[1] + cp * v[2];
  return [c * v[0] + q * y, -q * v[0] + c * y, z];
}

export const R_BASE = (cam: Pick<Camara, "W" | "H">) => Math.min(cam.W, cam.H) * 0.42;

export const R0 = (cam: Camara) =>
  R_BASE(cam) * (cam.d === 1 || cam.d === 2 ? 1 : cam.zoom);

export const DIST = 8;
const distFov = (cam: Pick<Camara, "fov">) => (cam.fov === 2 ? DIST * 0.45 : DIST);

export function fovPerspectiva(cam: Pick<Camara, "W" | "H" | "fov">) {
  const halfH0 = cam.H / 2 / Math.max(R_BASE(cam), 1e-6);
  return (2 * Math.atan(halfH0 / distFov(cam)) * 180) / Math.PI;
}

export const ZOOM_MIN = 1e-30;
export const ZOOM_MAX = 1e30;

export function limitaZoom(z: number) {
  if (!Number.isFinite(z) || !(z > 0)) return 1;
  return Math.max(ZOOM_MIN, Math.min(ZOOM_MAX, z));
}

export function camaraDe(hs: Camara & {
  vis?: number;
  enCero?: () => boolean;
  enFaz?: () => boolean;
  ESP?: { d: number; en: boolean };
  VT?: { fov: number };
}): Camara & { vis?: number } {
  const cero = !!hs.enCero?.();
  const d = cero ? hs.ESP?.d : undefined;
  const fov = hs.VT?.fov ?? 1;
  return {
    W: hs.W, H: hs.H, DPR: hs.DPR ?? 1, yaw: hs.yaw, pitch: hs.pitch,
    zoom: hs.zoom, panX: hs.panX, panY: hs.panY, a4: hs.a4 ?? 0,
    d, vis: hs.vis, faz: !!hs.enFaz?.(), fov,
    focal: !!(cero && hs.ESP?.en && (d ?? 0) >= 3 && fov >= 1),
  };
}

export function dolly(estado: { zoom: number; panX: number; panY: number }, factor: number) {
  const z0 = limitaZoom(estado.zoom);
  const z = limitaZoom(z0 * factor);
  if (z0 > 0 && z !== z0) {
    estado.panX *= z / z0;
    estado.panY *= z / z0;
  }
  estado.zoom = z;
}

export function distVista(cam: { zoom: number; d?: number; focal?: boolean }) {
  if (!cam.focal) return DIST;
  const z = cam.d === 1 || cam.d === 2 ? 1 : cam.zoom;
  const zoom = Number.isFinite(z) && z > 0 ? z : 1;
  return DIST / Math.max(zoom, ZOOM_MIN);
}

export function nearVista(cam: { zoom: number; d?: number; focal?: boolean }) {
  const D = distVista(cam);
  return Math.max(Number.MIN_VALUE, Math.min(0.02 * (D / DIST), D * 0.25));
}

export function scr(cam: Camara, r: Vec) {
  const D = distVista(cam);
  const k = cam.focal ? D / Math.max(nearVista(cam), D + r[1]) : 1;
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
