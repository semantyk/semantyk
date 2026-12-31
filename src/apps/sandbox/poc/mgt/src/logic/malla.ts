import { add, mul, TAU, type Vec } from "./algebra";
import { distVista, fuga, nearVista, R0, scr, type Camara } from "./camara";
import { nivelLod, zoomEjes, type Lod } from "./reticula";

/** Los puntos de un wireframe: los del nivel de abajo y los que se disuelven al alejarse. */
type Malla = { firmes: Vec[]; finos: Vec[] };

/** Radio en px con el que una esfera tiene 6 meridianos de 72 puntos. Al doble, el doble. */
const RADIO = 128;
const PARTES = 6;
/** De la mitad a ocho veces. */
const NIVELES = [-3, 1] as const;

/** El nivel de una forma, según lo que mide en pantalla lo más cercano de ella. */
export function lodForma(C: Vec, r: number, cam: Camara): Lod {
  const px = r * R0(cam) * Math.max(...zoomEjes(cam.d ?? 3, cam.zoom)) * fuga(cam, C[1] - r);
  const nivel = -Math.log2(px / RADIO);
  return nivelLod(1, Math.max(NIVELES[0], Math.min(NIVELES[1], nivel)));
}

/** Cuántos puntos lleva un círculo. */
export const vuelta = ({ uf }: Lod) => (12 * PARTES) / uf;

const reparte = (pts: Vec[]): Malla => ({
  firmes: pts.filter((_, i) => i % 2 === 0), finos: pts.filter((_, i) => i % 2 === 1),
});

/** Una curva cerrada, punteada. */
export function mallaAro(K: { cam: (t: number) => Vec }, lod: Lod): Malla {
  const n = vuelta(lod);
  return reparte(Array.from({ length: n }, (_, i) => K.cam((TAU * i) / n)));
}

/** Si un punto ya girado cae en la pantalla. */
function enCuadro(cam: Camara, p: Vec, aire = 4) {
  if (cam.focal && p[1] <= nearVista(cam) - distVista(cam)) return false;
  const { x, y } = scr(cam, p);
  return x > -aire && y > -aire && x < cam.W + aire && y < cam.H + aire;
}

/** Los paralelos y meridianos de una esfera que caen en la pantalla. */
export function mallaEsfera(C: Vec, [X, Y, Z]: Vec[], r: number, lod: Lod, cam: Camara): Malla {
  const partes = PARTES / lod.uf, n = vuelta(lod), malla: Malla = { firmes: [], finos: [] };
  const giros = Array.from({ length: n }, (_, j) => [Math.cos((TAU * j) / n), Math.sin((TAU * j) / n)]);
  const circulo = (k: number, c: Vec, u: Vec, v: Vec) => giros.forEach(([cos, sen], j) => {
    const p = c.map((x, e) => x + cos * u[e] + sen * v[e]);
    if (enCuadro(cam, p)) malla[k % 2 || j % 2 ? "finos" : "firmes"].push(p);
  });
  for (let k = 0; k < partes; k++) {
    const a = (k * Math.PI) / partes, cos = r * Math.cos(a), sen = r * Math.sin(a);
    circulo(k, C, add(mul(X, cos), Y, sen), mul(Z, r));
    if (k >= partes / 2) continue;
    for (const lado of k ? [1, -1] : [1]) circulo(k, add(C, Z, lado * sen), mul(X, cos), mul(Y, cos));
  }
  return malla;
}

const siembra: Vec[] = [];
/** Puntos parejos en la esfera: los primeros `n` siempre lo son, así que un nivel contiene al anterior. */
function semilla(i: number) {
  return (siembra[i] ??= (() => {
    const z = 1 - 2 * ((0.5 + i * 0.7548776662466927) % 1), t = TAU * ((0.5 + i * 0.5698402909980532) % 1);
    const r = Math.sqrt(1 - z * z);
    return [r * Math.cos(t), r * Math.sin(t), z];
  })());
}

/** Una hiperesfera de radio 1, en rebanadas. `lugar` la lleva a la cámara. */
export function mallaHiperesfera(lugar: (v: Vec) => Vec | null, { uf }: Lod, cam: Camara): Malla {
  const malla: Malla = { firmes: [], finos: [] };
  for (let k = 1; k < PARTES; k++) {
    const a = (k * Math.PI) / PARTES, radio = Math.sin(a), alto = Math.cos(a);
    const cuantos = (paso: number) => Math.round(60 * (radio / paso) ** 2);
    for (let i = 0; i < cuantos(uf); i++) {
      const p = lugar([...mul(semilla(i), radio), alto]);
      if (p && enCuadro(cam, p)) malla[i < cuantos(2 * uf) ? "firmes" : "finos"].push(p);
    }
  }
  return malla;
}

/** Unas aristas punteadas, rectas o curvas. */
export function mallaAristas(lados: Vec[][], lod: Lod, cam: Camara): Malla {
  const n = vuelta(lod) / 3, malla: Malla = { firmes: [], finos: [] };
  for (const L of lados) for (let j = 0; j <= n; j++) {
    const t = (j / n) * (L.length - 1), i = Math.min(Math.floor(t), L.length - 2);
    const p = add(L[i], add(L[i + 1], L[i], -1), t - i);
    if (enCuadro(cam, p)) malla[j % 2 ? "finos" : "firmes"].push(p);
  }
  return malla;
}
