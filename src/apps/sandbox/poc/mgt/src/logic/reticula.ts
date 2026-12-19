import { ease } from "./algebra";
import { R0, R_BASE, unrot, type Camara } from "./camara";

const PASO = 128;
const TOPE = 65536;
const PISO = Number.MIN_VALUE;

export function pasoDe(d = 1) {
  return d >= 3 ? PASO * 2 : PASO;
}
export function muestraDe(d = 1) {
  return d >= 3 ? 2 : d <= 0 ? 1 : 4;
}
export const DOT = 1.5;

export type CamReticula = {
  W: number; H: number; zoom: number; panX: number; panY: number;
  yaw: number; pitch: number; faz: boolean; focal?: boolean; d?: number; vis?: number;
};

export const VIS_DEF = 0.5;
export const LUZ_UNIDAD_GRUESO = 8;
export const LUZ_MEDIO = 5 / LUZ_UNIDAD_GRUESO;
export const LUZ_FINO = 3 / LUZ_UNIDAD_GRUESO;

export function escalaVis(vis?: number) {
  const t = Number.isFinite(vis) ? Math.max(0, Math.min(1, vis as number)) : VIS_DEF;
  return 2 ** ((t - VIS_DEF) * 2);
}

export function zoomEjes(d: number, zoom: number): [number, number, number] {
  const z = Number.isFinite(zoom) && zoom > 0 ? zoom : 1;
  if (d === 1) return [z, 1, 1];
  if (d === 2) return [z, 1, z];
  return [1, 1, 1];
}

export type LodReticula = { uf: number; fade: number; oct: number };
export type FogReticula = {
  near: number; far: number;
  centro: readonly [number, number, number];
  eje?: readonly [number, number, number];
};
export type VentanaReticula = {
  u: number; i0: number; j0: number; k0: number;
  ni: number; nj: number; nk: number; dim: number;
  box: { minX: number; maxX: number; minY: number; maxY: number; minZ: number; maxZ: number };
};

const dimDe = (d: number) => (d >= 4 ? 3 : Math.max(0, d));
const radio = (c: CamReticula, d = c.d ?? 3) => Math.max(R0({ W: c.W, H: c.H, zoom: c.zoom, d } as Camara), PISO);
const cubierta = (d: number, cam: CamReticula) => (d === 1 || d === 2 ? Math.max(zoomEjes(d, cam.zoom)[0], PISO) : 1);
const cuentaN = (n: number, dim: number) => (dim >= 3 ? n * n * n : dim === 2 ? n * n : n);

function centroVista(cam: CamReticula, d = cam.d ?? 3) {
  const R = radio(cam, d);
  const v = unrot(cam, [-cam.panX / R, 0, cam.panY / R]);
  const [zx, zy, zz] = zoomEjes(d, cam.zoom);
  return [v[0] / zx, v[1] / zy, v[2] / zz] as const;
}

function radioFog(d: number, cam: CamReticula, u: number) {
  const R = radio(cam, d);
  const D = Math.max(cam.W, cam.H) / (2 * R);
  const vista = Math.hypot(cam.W / R, cam.H / R, d <= 2 ? 0 : 2 * D);
  const pad = Math.max((6 * pasoDe(d)) / R / cubierta(d, cam), 2 * u) + (DOT + 2) / R / cubierta(d, cam);
  return (vista / cubierta(d, cam) / 2 + pad) * escalaVis(cam.vis);
}

function nVentana(d: number, cam: CamReticula, u: number, fade: number, ajustar = true): number {
  let n = Math.max(1, Math.ceil((2 * radioFog(d, cam, u)) / Math.max(u, PISO)) + 1);
  if (ajustar && fade < 1) n = Math.max(n, 2 * nVentana(d, cam, u * 2, 1, false) - 1);
  else if (ajustar) n = Math.max(n, Math.ceil((nVentana(d, cam, u / 2, 0, false) + 1) / 2));
  return n % 2 === 0 ? n + 1 : n;
}

function origen(c: number, u: number, n: number) {
  let i0 = Math.round(c / Math.max(u, PISO)) - Math.floor(n / 2);
  if ((((i0 % 2) + 2) % 2) !== 0) i0 -= 1;
  return i0;
}

export function lod(zoom: number, W: number, H: number, d = 1): LodReticula {
  const z = Number.isFinite(zoom) && zoom > 0 ? zoom : 1;
  const nivel = d <= 0 ? 0 : -Math.log2(z);
  const oct = Math.floor(nivel + 1e-9);
  const frac = nivel - oct;
  const fade = frac <= 0.5 ? 1 : ease(1 - (frac - 0.5) / 0.5);
  const uf = (pasoDe(d) / muestraDe(d) / Math.max(R_BASE({ W, H }), 1e-6)) * 2 ** oct;
  return { uf, fade, oct };
}

export function lodEfectivo(d: number, cam: CamReticula): LodReticula {
  let L = lod(cam.zoom, cam.W, cam.H, d);
  if (d <= 0) return L;
  const dim = dimDe(d);
  const base = { ...cam, vis: VIS_DEF };
  let guardia = 0;
  while (cuentaN(nVentana(d, base, Math.max(L.uf, PISO), L.fade >= 0.999 ? 1 : L.fade), dim) > TOPE && guardia++ < 64) {
    L = { uf: L.uf * 2, fade: 1, oct: L.oct + 1 };
  }
  return L;
}

export function fogDe(d: number, cam: CamReticula, L = lodEfectivo(d, cam)): FogReticula {
  const u = Math.max(L.uf, PISO);
  const [zx, zy, zz] = zoomEjes(d, cam.zoom);
  const c = centroVista(cam, d);
  const far = radioFog(d, cam, u) * cubierta(d, cam);
  return {
    near: far * 0.78, far,
    centro: [c[0] * zx, c[1] * zy, c[2] * zz],
    eje: d >= 3 ? unrot(cam, [0, 1, 0]) : undefined,
  };
}

export function ventanaReticula(d: number, cam: CamReticula, L = lodEfectivo(d, cam)): VentanaReticula {
  if (d <= 0) {
    return { u: 1, i0: 0, j0: 0, k0: 0, ni: 1, nj: 1, nk: 1, dim: 0,
      box: { minX: 0, maxX: 0, minY: 0, maxY: 0, minZ: 0, maxZ: 0 } };
  }
  const dim = dimDe(d);
  const u = Math.max(L.uf, PISO);
  let n = nVentana(d, cam, u, L.fade >= 0.999 ? 1 : L.fade);
  while (cuentaN(n, dim) > TOPE && n > 1) n -= 2;
  const c = centroVista(cam, d);
  const i0 = origen(c[0], u, n);
  const j0 = dim >= 3 ? origen(c[1], u, n) : 0;
  const k0 = dim >= 2 ? origen(c[2], u, n) : 0;
  const ni = n, nj = dim >= 3 ? n : 1, nk = dim >= 2 ? n : 1;
  return {
    u, i0, j0, k0, ni, nj, nk, dim,
    box: {
      minX: i0 * u, maxX: (i0 + ni - 1) * u,
      minY: dim >= 3 ? j0 * u : 0, maxY: dim >= 3 ? (j0 + nj - 1) * u : 0,
      minZ: dim >= 2 ? k0 * u : 0, maxZ: dim >= 2 ? (k0 + nk - 1) * u : 0,
    },
  };
}

export function cuentaVentana(v: VentanaReticula) {
  return v.ni * v.nj * v.nk;
}

export function uniformsReticula(d: number, cam: CamReticula) {
  const L = lodEfectivo(d, cam);
  return { L, fog: fogDe(d, cam, L), ventana: ventanaReticula(d, cam, L), ejes: zoomEjes(d, cam.zoom) };
}
