import { expect, test } from "bun:test";
import { distVista, FOV_DEF, FOV_MAX, nearVista, R_BASE, rot, scr, VIS_DEF, VISTA_INICIAL, type Camara } from "../mgt/src/logic/camara";
import { enPantalla, silueta } from "../mgt/src/logic/circulos";
import { enFila, lugaresReticula } from "../mgt/src/data/visual";
import { POLITOPOS } from "../mgt/src/data/politopos";
import { lodForma, mallaEsfera, mallaHiperesfera } from "../mgt/src/logic/malla";
import {
  fogDe,
  lodEfectivo,
  luzDe,
  puntosReticula,
  TOPE,
  zoomEjes,
} from "../mgt/src/logic/reticula";

const inicio = { W: 800, H: 600, DPR: 1, fov: FOV_DEF, ...VISTA_INICIAL };
const lugares = new Float32Array(3 * TOPE);
const puntos = (d: number, cam: Camara) => puntosReticula(d, cam, lugares);

test.each([
  [1, [0]],
  [2, [-0.5, 0.5]],
  [3, [-1, 0, 1]],
  [4, [-1.5, -0.5, 0.5, 1.5]],
])("n=%i formas unitarias quedan pegadas y centradas", (n, lugares) => {
  expect(enFila(lugares.map(() => 1))).toEqual(lugares);
  expect(lugaresReticula(Array.from({ length: n }, () => 1), 1)).toEqual(lugares);
});

test.each([0, 1, 2, 3, 4])("retícula %iD: paso, LOD y visibilidad de la ventana", d => {
  const cam = { ...inicio, d, focal: true, pitch: 0, yaw: 0 };
  const detalle = lodEfectivo(d, cam);
  expect(luzDe(d).grueso).toBeGreaterThan(luzDe(d).medio);
  expect(luzDe(d).medio).toBeGreaterThan(luzDe(d).fino);
  if (d > 0) {
    if (d < 3) expect(detalle.uf * R_BASE(cam)).toBeCloseTo(32);
    const cerca = lodEfectivo(d, { ...cam, zoom: 2 });
    expect(cerca.uf).toBeCloseTo(detalle.uf / 2);
    const lejos = lodEfectivo(d, { ...cam, zoom: 0.5 });
    expect(lejos.uf).toBeCloseTo(detalle.uf * 2);
    for (const zoom of [0.25, 0.5, 1, 2, 4]) {
      const vista = { ...cam, zoom, yaw: 0, pitch: 0 };
      const L = lodEfectivo(d, vista);
      expect(puntos(d, vista)).toBeGreaterThan(0);
      expect(L.uf).toBeGreaterThan(0);
    }
  } else {
    expect(puntos(0, cam)).toBe(1);
  }
  const fog = fogDe(d, cam);
  if (d > 0) expect(fog.far).toBeGreaterThan(0);
});

test.each([1, 2, 3])("los puntos %iD son justo los que caen en la pantalla y en el alcance", d => {
  for (const fov of [0, 1, FOV_MAX]) for (const zoom of [0.7, 1.3]) {
    const cam = { ...inicio, d, fov, zoom, focal: d === 3 && fov > 0, yaw: 0.6, pitch: 0.4, panX: 90, panY: -40 };
    const { uf } = lodEfectivo(d, cam), { far, centro } = fogDe(d, cam), eje = zoomEjes(d, zoom);
    const vistos = new Set(Array.from({ length: puntos(d, cam) }, (_, n) => lugares.slice(3 * n, 3 * n + 3).join()));
    const N = Math.ceil(far / uf / Math.min(...eje)) + 4, L = (n: number) => (n < d ? N : 0), [nx, nz, ny] = [L(0), L(1), L(2)];
    let faltan = 0, sobran = 0;
    for (let i = -nx; i <= nx; i++) for (let j = -ny; j <= ny; j++) for (let k = -nz; k <= nz; k++) {
      const p = [i, j, k].map((n, e) => n * uf * eje[e]) as [number, number, number], q = rot(cam, p), { x, y } = scr(cam, q);
      const entra = Math.hypot(...p.map((v, e) => v - centro[e])) <= far && (!cam.focal || q[1] >= nearVista(cam) - distVista(cam));
      const holgura = (m: number) => entra && x >= -m && x <= cam.W + m && y >= -m && y <= cam.H + m;
      const visto = vistos.has([i, j, k].join());
      if (holgura(1) && !visto) faltan++;
      if (visto && !holgura(3)) sobran++;
    }
    expect([faltan, sobran]).toEqual([0, 0]);
  }
});

test("visibilidad: de la cuarta parte a cuatro veces, con la misma separación y sin pasarse de puntos", () => {
  const cam = { ...inicio, d: 3, focal: true };
  const lejos = (vis: number, d = 3) => fogDe(d, { ...cam, d, vis }).far;
  expect(lejos(0) / lejos(VIS_DEF)).toBeCloseTo(0.25);
  expect(lejos(1) / lejos(VIS_DEF)).toBeCloseTo(4);
  expect(lejos(1, 2)).toBe(lejos(VIS_DEF, 2));
  let mas = 0;
  for (const [W, H] of [[1440, 900], [390, 844], [2560, 1440]]) for (const fov of [0, 0.3, 1, FOV_MAX]) for (const zoom of [1, 1.2, 1.4, 1.6, 1.8]) for (const yaw of [0, 0.8]) {
    const vista = { ...cam, W, H, fov, focal: fov > 0, zoom, yaw, pitch: yaw / 2 }, n = [0, 0.5, 1].map(vis => puntos(3, { ...vista, vis }));
    expect(n).toEqual([...n].sort((a, b) => a - b));
    expect(lodEfectivo(3, { ...vista, vis: 1 })).toEqual(lodEfectivo(3, vista));
    mas = Math.max(mas, n[2]);
  }
  expect(mas).toBeLessThan(TOPE);
});

test("paneo mueve los puntos y sigue llenando la pantalla", () => {
  const base = { ...inicio, d: 2, yaw: 0, pitch: 0 };
  const a = puntos(2, base), primero = lugares[0];
  const b = puntos(2, { ...base, panX: 400, panY: -120 });
  expect(Math.abs(b / a - 1)).toBeLessThan(0.1);
  expect(lugares[0]).toBeLessThan(primero);
});

test.each([1, 2, 3])("zoom infinito %iD: LOD afina al acercar y no satura al alejar", d => {
  const cam = { ...inicio, d, focal: d >= 3, yaw: 0, pitch: 0 };
  const n = (zoom: number) => puntos(d, { ...cam, zoom });
  const uf = (zoom: number) => lodEfectivo(d, { ...cam, zoom }).uf;
  const base = n(1), cerca = n(16), lejos = n(1 / 16);
  expect(uf(16)).toBeLessThan(uf(1));
  expect(uf(1 / 16)).toBeGreaterThan(uf(1));
  expect(cerca).toBeGreaterThan(0);
  expect(lejos).toBeGreaterThan(0);
  expect(lejos).toBeLessThan(base * 3);
  expect(cerca).toBeLessThan(base * 3);
  for (const zoom of [1e-12, 1e12]) {
    const vista = { ...cam, zoom, panX: 120, panY: -80 };
    expect(puntos(d, vista)).toBeGreaterThan(0);
    const fog = fogDe(d, vista);
    expect(fog.far).toBeGreaterThan(fog.near);
    const [cx, , cz] = fog.centro;
    expect(Number.isFinite(cx) && Number.isFinite(cz)).toBe(true);
  }
  expect(uf(1e-12)).toBeGreaterThan(uf(1e-6));
  expect(uf(1e12)).toBeLessThan(uf(1e6));
});

test("FOV continuo: el centro mide lo mismo y de 0 a poco no hay salto", () => {
  const cam = { ...inicio, d: 3 };
  const en = (fov: number, y = 0) => scr({ ...cam, fov, focal: fov > 0 }, [1, y, 0]).x;
  for (const fov of [0, 0.01, 0.5, 1, 1.5, FOV_MAX]) expect(en(fov)).toBeCloseTo(en(0));
  expect(Math.abs(en(0.01, 3) - en(0, 3))).toBeLessThan(1.5);
  const lejos = [0, 0.5, 1, 1.5, FOV_MAX].map(fov => en(fov, 3));
  expect(lejos).toEqual([...lejos].sort((a, b) => b - a));
});

test.each([0, 1, FOV_MAX])("la silueta envuelve justo a la esfera con FOV %d", fov => {
  const cam = { ...inicio, d: 3, zoom: 3, fov, focal: fov > 0 };
  const C: [number, number, number] = [0.3, -0.2, 0.25], r = 0.4, giro = (n: number, i: number) => (2 * Math.PI * i) / n;
  const K = silueta(C, r, cam)!;
  const borde = enPantalla(Array.from({ length: 720 }, (_, i) => K.cam(giro(720, i))), cam);
  const esfera = Array.from({ length: 200 * 200 }, (_, i) => {
    const a = giro(400, i % 200), b = giro(200, Math.floor(i / 200));
    return scr(cam, [C[0] + r * Math.sin(a) * Math.cos(b), C[1] + r * Math.sin(a) * Math.sin(b), C[2] + r * Math.cos(a)]);
  });
  for (let i = 0; i < 12; i++) {
    const lado = (p: { x: number; y: number }) => p.x * Math.cos(giro(12, i)) + p.y * Math.sin(giro(12, i));
    const [a, b] = [borde, esfera].map(L => L.reduce((m, p) => Math.max(m, lado(p)), -Infinity));
    expect(Math.abs(a - b)).toBeLessThan(0.3);
  }
});

test("el wireframe de las esferas gana puntos al acercarse, sin saltos", () => {
  const ejes = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]];
  // Lo que se ve en total: cada punto según qué tan disuelto está.
  const tinta = (px: number, hiper: boolean) => {
    const cam: Camara = { ...inicio, W: 1e5, H: 1e5, d: hiper ? 4 : 3, focal: true };
    const r = px / R_BASE(cam), lod = lodForma([0, 0, 0], r, cam);
    const { firmes, finos } = hiper
      ? mallaHiperesfera(v => rot(cam, v.slice(0, 3).map(x => r * x)), lod, cam)
      : mallaEsfera([0, 0, 0], ejes.slice(0, 3).map((e) => rot(cam, e.slice(0, 3))), r, lod, cam);
    for (const p of [...firmes, ...finos]) expect(Math.hypot(...p)).toBeLessThan(r * (1 + 1e-9));
    return firmes.length + lod.fade * finos.length;
  };
  for (const hiper of [false, true]) {
    let antes = tinta(40, hiper);
    for (let px = 40; px < 5000; px *= 1.01) {
      const ahora = tinta(px, hiper);
      expect(ahora).toBeGreaterThan(antes * 0.999);
      expect(ahora).toBeLessThan(antes * 1.06);
      antes = ahora;
    }
  }
  // De tamaño mediano: 6 meridianos y 5 paralelos de 72 puntos.
  expect(tinta(128, false)).toBeGreaterThanOrEqual(11 * 72);
  expect(tinta(128, false)).toBeLessThan(13 * 72);
});

test("cada forma ocupa lo que mide, pegada a las demás y con la fila centrada", () => {
  for (const anchos of [[1], [1.25, 1.25], [1, 1.25, 1], [1.25, 1], [1, 0.25, 3, 1, 1.25]]) {
    const x = enFila(anchos);
    for (let i = 1; i < x.length; i++) expect(x[i] - x[i - 1]).toBeCloseTo((anchos[i] + anchos[i - 1]) / 2);
    expect(x[0] - anchos[0] / 2).toBeCloseTo(-(x.at(-1)! + anchos.at(-1)! / 2));
  }
  // Mientras una entra, las demás se recorren sin saltos.
  let antes = lugaresReticula([1, 0, 1], 1, [3, 3, 1]);
  for (let e = 0; e <= 1; e += 0.01) {
    const ahora = lugaresReticula([1, e, 1], 1, [3, 3, 1]);
    ahora.forEach((c, i) => expect(Math.abs(c - antes[i])).toBeLessThan(0.05));
    antes = ahora;
  }
});

test.each([
  ["triangulo", 3, 3], ["cuadrado", 4, 4], ["pentagono", 5, 5], ["hexagono", 6, 6],
  ["tetraedro", 4, 6], ["cubo", 8, 12], ["octaedro", 6, 12], ["dodecaedro", 20, 30], ["icosaedro", 12, 30],
  ["pentacoron", 5, 10], ["hipercubo", 16, 32], ["hexadecacoron", 8, 24], ["icositetracoron", 24, 96],
])("%s: %i vértices, %i aristas de lado 1 y centrada", (k, vertices, aristas) => {
  const P = POLITOPOS[k];
  expect(P.vertices).toHaveLength(vertices);
  expect(P.aristas).toHaveLength(aristas);
  for (const [a, b] of P.aristas) expect(Math.hypot(...a.map((x, i) => x - b[i])) / 2).toBeCloseTo(1);
  for (const v of P.vertices) expect(Math.hypot(...v)).toBeCloseTo(P.radio);
  P.vertices[0].forEach((_, i) => expect(P.vertices.reduce((s, v) => s + v[i], 0)).toBeCloseTo(0));
});

test.each(["sector", "cono", "hipercono"])("%s: una punta, tan alto como ancho y con sus aristas en la orilla", (k) => {
  const { vertices: [punta, ...base], aristas, caja } = POLITOPOS[k];
  caja.forEach((x, i) => expect(x).toBeCloseTo([-1, -1, 1, 1][i]));
  const largo = Math.hypot(...punta.map((x, i) => x - base[0][i]));
  for (const p of [...base, ...aristas.flat()]) {
    const d = Math.hypot(...punta.map((x, i) => x - p[i]));
    if (d) expect(d).toBeCloseTo(largo);
  }
});
