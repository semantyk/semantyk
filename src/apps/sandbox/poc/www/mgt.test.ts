import { expect, test } from "bun:test";
import { camaraInicial } from "../mgt/src/logic/camara";
import { lugarSimetrico, lugaresReticula } from "../mgt/src/data/visual";
import {
  cuentaVentana,
  escalaVis,
  fogDe,
  lod,
  lodEfectivo,
  LUZ_FINO,
  LUZ_MEDIO,
  muestraDe,
  pasoDe,
  ventanaReticula,
  VIS_DEF,
} from "../mgt/src/logic/reticula";

test.each([
  [1, [0]],
  [2, [-1, 1]],
  [3, [-1, 0, 1]],
  [4, [-2, -1, 1, 2]],
])("n=%i se reparte en enteros simétricos", (n, lugares) => {
  expect(lugares.map((_, i) => lugarSimetrico(n, i))).toEqual(lugares);
  expect(lugaresReticula(Array.from({ length: n }, () => 1), 1)).toEqual(lugares);
});

test.each([0, 1, 2, 3, 4])("retícula %iD: paso, LOD y visibilidad de la ventana", d => {
  const cam = { ...camaraInicial(), d, focal: true, faz: d === 2, pitch: 0, yaw: 0 };
  const detalle = lod(1, cam.W, cam.H, d);
  expect(pasoDe(d)).toBe(d >= 3 ? 256 : 128);
  expect(muestraDe(d)).toBe(d >= 3 ? 2 : d <= 0 ? 1 : 4);
  expect(LUZ_MEDIO).toBeCloseTo(5 / 8);
  expect(LUZ_FINO).toBeCloseTo(3 / 8);
  if (d > 0) {
    expect(detalle.uf * muestraDe(d) * Math.min(cam.W, cam.H) * 0.42).toBeCloseTo(pasoDe(d));
    if (d >= 3) expect(pasoDe(d)).toBe(2 * pasoDe(2));
    const cerca = lod(2, cam.W, cam.H, d);
    expect(cerca.uf).toBeCloseTo(detalle.uf / 2);
    const lejos = lod(0.5, cam.W, cam.H, d);
    expect(lejos.uf).toBeCloseTo(detalle.uf * 2);
    for (const zoom of [0.25, 0.5, 1, 2, 4]) {
      const vista = { ...cam, zoom, yaw: 0, pitch: 0 };
      const L = lodEfectivo(d, vista);
      const v = ventanaReticula(d, vista, L);
      expect(cuentaVentana(v)).toBeGreaterThan(0);
      expect(v.ni % 2).toBe(1);
      expect(L.uf).toBeGreaterThan(0);
    }
  } else {
    expect(cuentaVentana(ventanaReticula(0, cam))).toBe(1);
  }
  const fog = fogDe(d, cam);
  if (d > 0) expect(fog.far).toBeGreaterThan(fog.near);
});

test("fog: radio continuo y la ventana cubre el visor", () => {
  const cam = { ...camaraInicial(), d: 3, focal: true, yaw: 0, pitch: 0 };
  const fog = fogDe(3, cam);
  expect(fog.far).toBeGreaterThan(fog.near);
  expect(fog.near).toBeCloseTo(fog.far * 0.78);
  const v = ventanaReticula(3, cam);
  expect(v.ni % 2).toBe(1);
  expect(v.nj).toBe(v.ni);
  expect(v.nk).toBe(v.ni);
  expect((v.i0 + v.ni - 1) * v.u).toBeGreaterThan(v.i0 * v.u);
});

test("visibilidad: escala fog y radio de chunks", () => {
  expect(escalaVis(VIS_DEF)).toBe(1);
  expect(escalaVis(0)).toBeCloseTo(0.5);
  expect(escalaVis(1)).toBeCloseTo(2);
  const base = { ...camaraInicial(), d: 3, focal: true, yaw: 0, pitch: 0, vis: VIS_DEF };
  const baja = { ...base, vis: 0 };
  const alta = { ...base, vis: 1 };
  const fogBase = fogDe(3, base), fogBaja = fogDe(3, baja), fogAlta = fogDe(3, alta);
  expect(fogAlta.far).toBeGreaterThan(fogBase.far);
  expect(fogBaja.far).toBeLessThan(fogBase.far);
  expect(fogAlta.far / fogBase.far).toBeCloseTo(2);
  expect(fogBaja.far / fogBase.far).toBeCloseTo(0.5);
  const vBase = ventanaReticula(3, base), vBaja = ventanaReticula(3, baja), vAlta = ventanaReticula(3, alta);
  expect(vAlta.ni).toBeGreaterThanOrEqual(vBase.ni);
  expect(vBaja.ni).toBeLessThanOrEqual(vBase.ni);
});

test("paneo mueve el origen y no cambia el tamaño de la ventana", () => {
  const base = { ...camaraInicial(), d: 2, faz: true, yaw: 0, pitch: 0 };
  const a = ventanaReticula(2, base);
  const b = ventanaReticula(2, { ...base, panX: 400, panY: -120 });
  expect(b.ni).toBe(a.ni);
  expect(b.nk).toBe(a.nk);
  expect(b.i0).not.toBe(a.i0);
});

test.each([1, 2, 3])("zoom infinito %iD: LOD afina al acercar y no satura al alejar", d => {
  const cam = { ...camaraInicial(), d, focal: d >= 3, faz: d === 2, yaw: 0, pitch: 0 };
  const n = (zoom: number) => cuentaVentana(ventanaReticula(d, { ...cam, zoom }));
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
    expect(cuentaVentana(ventanaReticula(d, vista))).toBeGreaterThan(0);
    const fog = fogDe(d, vista);
    expect(fog.far).toBeGreaterThan(fog.near);
    const [cx, , cz] = fog.centro;
    expect(Number.isFinite(cx) && Number.isFinite(cz)).toBe(true);
  }
  expect(uf(1e-12)).toBeGreaterThan(uf(1e-6));
  expect(uf(1e12)).toBeLessThan(uf(1e6));
});
