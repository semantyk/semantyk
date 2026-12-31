import { ease } from "./algebra";
import { distVista, limitaZoom, nearVista, R0, R_BASE, rot, unrot, VIS_DEF, type Camara } from "./camara";

/** Una unidad, en px a zoom 1. */
export const PASO = 128;
/** Los puntos que caben en memoria. */
export const TOPE = 131072;
/** Los que habría a la redonda con la visibilidad de en medio: de ahí sale su separación. */
const DENSIDAD = 36 ** 3;
/** Desde qué parte del alcance se empiezan a disolver. */
const CERCA = 0.78;

/** Radio de cada puntito, en px. */
export const DOT = 2;

/** Opacidad de cada puntito, de cerca. Con profundidad los finos son mayoría y necesitan más. */
export const luzDe = (d: number) => d >= 3
  ? { grueso: 0.64, medio: 0.48, fino: 0.32 }
  : { grueso: 0.64, medio: 0.4, fino: 0.24 };
/** Lo que conservan de ella al fondo. */
export const LUZ_FONDO = 0.5;

export function zoomEjes(d: number, zoom: number): [number, number, number] {
  const z = limitaZoom(zoom);
  if (d === 1) return [z, 1, 1];
  if (d === 2) return [z, 1, z];
  return [1, 1, 1];
}

export type Lod = { uf: number; fade: number };
type FogReticula = { near: number; far: number; centro: readonly [number, number, number] };
const dimDe = (d: number) => (d >= 4 ? 3 : Math.max(0, d));

function centroVista(cam: Camara, d: number) {
  const R = R0({ ...cam, d });
  const v = unrot(cam, [-cam.panX / R, 0, cam.panY / R]);
  const [zx, zy, zz] = zoomEjes(d, cam.zoom);
  return [v[0] / zx, dimDe(d) >= 3 ? v[1] / zy : 0, v[2] / zz] as const;
}

/** Hasta dónde llegan los puntos desde el centro. Cambia de forma continua con el zoom. */
function alcance(d: number, cam: Camara) {
  const lado = R_BASE(cam) * 2;
  // En un plano, justo lo que se ve; con profundidad, también lo de atrás.
  const radio = d <= 2 ? Math.hypot(cam.W, cam.H) / lado / CERCA
    : Math.hypot(cam.W, cam.H, Math.max(cam.W, cam.H)) / lado + 4;
  return radio / limitaZoom(cam.zoom);
}

/** Lo que deja ver la visibilidad: de la cuarta parte a cuatro veces. En un plano no hay nada más allá de la pantalla. */
const visible = (d: number, cam: Camara) => alcance(d, cam) * 16 ** (d <= 2 ? Math.min(0, cam.vis - VIS_DEF) : cam.vis - VIS_DEF);

/** Separación entre puntos a zoom 1. */
const separacion = (d: number, cam: Pick<Camara, "W" | "H">) => (d === 1 || d === 2 ? PASO / 4 : PASO) / R_BASE(cam);

/** Al subir un nivel la separación se duplica; antes de llegar, los puntos de en medio ya se disolvieron. */
export function nivelLod(base: number, nivel: number): Lod {
  const oct = Math.floor(nivel + 1e-9);
  return { uf: base * 2 ** oct, fade: ease(Math.min(1, 1 - (nivel - oct))) };
}

/** El nivel del zoom o, si no cabrían tantos puntos, el que sí cabe. */
export function lodEfectivo(d: number, cam: Camara): Lod {
  const base = separacion(d, cam);
  if (d <= 0) return nivelLod(base, 0);
  const minima = (2 * alcance(d, cam)) / DENSIDAD ** (1 / dimDe(d));
  return nivelLod(base, Math.max(-Math.log2(limitaZoom(cam.zoom)), Math.log2(minima / base) + 1));
}

export function fogDe(d: number, cam: Camara): FogReticula {
  const [zx, zy, zz] = zoomEjes(d, cam.zoom);
  const c = centroVista(cam, d);
  const far = visible(d, cam) * zx;
  return { near: far * CERCA, far, centro: [c[0] * zx, c[1] * zy, c[2] * zz] };
}

/** Escribe en `salida` el lugar `[i, j, k]` de cada punto que se ve: dentro del alcance y de la pantalla. Devuelve cuántos. */
export function puntosReticula(d: number, cam: Camara, salida: Float32Array, L = lodEfectivo(d, cam)) {
  const dim = dimDe(d);
  if (!dim) { salida.fill(0, 0, 3); return 1; }
  const { far, centro } = fogDe(d, cam);
  const paso = zoomEjes(d, cam.zoom).map((z) => z * L.uf);
  const ejes = [rot(cam, [1, 0, 0]), rot(cam, [0, 1, 0]), rot(cam, [0, 0, 1])];
  const R = R0({ ...cam, d }), D = distVista(cam), fuga = cam.focal ? 1 / D : 0;
  // Cada borde de la pantalla es un plano: adentro, a·p + b ≥ 0.
  const borde = (eje: 0 | 2, lado: 1 | -1, b: number) => ({ a: ejes.map((e) => b * e[1] * fuga - lado * R * e[eje]), b });
  const w = cam.W / 2 + DOT, h = cam.H / 2 + DOT;
  const bordes = [borde(0, 1, w - cam.panX), borde(0, -1, w + cam.panX), borde(2, 1, h + cam.panY), borde(2, -1, h - cam.panY)];
  if (cam.focal) bordes.push({ a: ejes.map((e) => e[1]), b: D - nearVista(cam) });
  const rango = (n: 1 | 2) => dim <= (n === 1 ? 2 : 1) ? [0, 0]
    : [Math.ceil((centro[n] - far) / paso[n]), Math.floor((centro[n] + far) / paso[n])];
  const [j0, j1] = rango(1), [k0, k1] = rango(2), tope = Math.floor(salida.length / 3);
  let n = 0;
  for (let k = k0; k <= k1; k++) for (let j = j0; j <= j1; j++) {
    const y = j * paso[1], z = k * paso[2];
    const mitad = Math.sqrt(far ** 2 - (y - centro[1]) ** 2 - (z - centro[2]) ** 2);
    if (!(mitad >= 0)) continue;
    let desde = centro[0] - mitad, hasta = centro[0] + mitad;
    for (const { a, b } of bordes) {
      const resto = b + a[1] * y + a[2] * z;
      if (Math.abs(a[0]) < 1e-12) { if (resto < 0) hasta = -Infinity; }
      else if (a[0] > 0) desde = Math.max(desde, -resto / a[0]);
      else hasta = Math.min(hasta, -resto / a[0]);
    }
    for (let i = Math.ceil(desde / paso[0]); i <= hasta / paso[0] && n < tope; i++) {
      salida[3 * n] = i; salida[3 * n + 1] = j; salida[3 * n + 2] = k;
      n++;
    }
  }
  return n;
}
