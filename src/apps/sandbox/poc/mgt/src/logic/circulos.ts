import { TAU, add, cross, dot, mul, orth, unit, type Vec } from "./algebra";
import { proyeccion, type Camara } from "./camara";
import { st } from "./hopf";

export type Circulo = {
  c: Vec;
  C: Vec;
  r: number;
  U: Vec;
  V: Vec;
  p0: { x: number; y: number; d: number };
  rx: number;
  at: (th: number) => { x: number; y: number };
  cam: (th: number) => Vec;
};

export function por3(X0: Vec, X1: Vec, X2: Vec, cam: Camara): Circulo | null {
  const a = X0;
  const bb = add(X1, a, -1);
  const cc = add(X2, a, -1);
  const w = cross(bb, cc);
  const ww = dot(w, w);
  if (ww < 1e-18) return null;
  const c = add(
    a,
    add(mul(cross(w, bb), dot(cc, cc)), mul(cross(cc, w), dot(bb, bb))),
    1 / (2 * ww),
  );
  const radio = add(X0, c, -1);
  const r = Math.hypot(...radio);
  const e1 = mul(radio, 1 / r);
  return circ3(c, e1, unit(orth(add(X1, c, -1), [e1])), r, cam);
}

export function circ3(
  c: Vec,
  e1: Vec,
  e2: Vec,
  r: number,
  cam: Camara,
): Circulo {
  const { rot, scr, R0 } = proyeccion(cam);
  const C = rot(c);
  const U = rot(e1);
  const V = rot(e2);
  const p0 = scr(C);
  const k = R0() * r;
  const Us = [k * U[0], -k * U[2]];
  const Vs = [k * V[0], -k * V[2]];
  const A = Us[0] ** 2 + Vs[0] ** 2;
  const Bm = Us[0] * Us[1] + Vs[0] * Vs[1];
  const Cm = Us[1] ** 2 + Vs[1] ** 2;
  const h = Math.hypot((A - Cm) / 2, Bm);
  return {
    c,
    C,
    r,
    U,
    V,
    p0,
    rx: Math.sqrt(Math.max(0, (A + Cm) / 2 + h)),
    at: (th) => ({
      x: p0.x + Math.cos(th) * Us[0] + Math.sin(th) * Vs[0],
      y: p0.y + Math.cos(th) * Us[1] + Math.sin(th) * Vs[1],
    }),
    cam: (th) => add(C, add(mul(U, r * Math.cos(th)), V, r * Math.sin(th))),
  };
}

export function circle(u: Vec, v: Vec, a4: number, cam: Camara) {
  const punto = (t: number) => st(add(mul(u, Math.cos(t)), v, Math.sin(t)), a4);
  return por3(st(u, a4), punto(TAU / 3), punto((2 * TAU) / 3), cam);
}
