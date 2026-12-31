import { TAU, add, cross, dot, mul, orth, unit, type Vec } from "./algebra";
import { distVista, nearVista, proyeccion, scr, type Camara } from "./camara";
import { st } from "./hopf";

type Circulo = {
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

/** El borde con el que se ve una esfera: donde la mirada la toca. Si la cámara está dentro, no hay. */
export function silueta(C: Vec, r: number, cam: Camara) {
  const mirada: Vec = cam.focal ? add(C, [0, distVista(cam), 0]) : [0, 1, 0];
  const seno = cam.focal ? r / Math.hypot(...mirada) : 0;
  if (seno >= 1) return null;
  const n = unit(mirada), U = unit(orth([1, 0, 0], [n])), V = cross(n, U);
  const c = add(C, n, -r * seno), radio = r * Math.sqrt(1 - seno * seno);
  return { cam: (th: number) => add(c, add(mul(U, radio * Math.cos(th)), V, radio * Math.sin(th))) };
}

/** Un contorno en pantalla, sin lo que queda detrás de la cámara. */
export function enPantalla(pts: Vec[], cam: Camara) {
  const fin = cam.focal ? nearVista(cam) - distVista(cam) : -Infinity;
  return pts.flatMap((p, i) => {
    const q = pts[(i + 1) % pts.length], dentro = p[1] >= fin;
    const corte = dentro === q[1] >= fin ? [] : [add(p, add(q, p, -1), (fin - p[1]) / (q[1] - p[1]))];
    return [...(dentro ? [p] : []), ...corte];
  }).map((p) => scr(cam, p));
}

/** El polígono convexo que encierra a unos puntos. */
export function envuelve(puntos: Vec[]) {
  const P = [...puntos].sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const lado = (L: Vec[]) => {
    const H: Vec[] = [];
    for (const q of L) {
      for (let a = H.at(-2), b = H.at(-1); a && b && (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) <= 0; a = H.at(-2), b = H.at(-1)) H.pop();
      H.push(q);
    }
    return H.slice(0, -1);
  };
  return [...lado(P), ...lado(P.reverse())];
}

export function circle(u: Vec, v: Vec, a4: number, cam: Camara) {
  const punto = (t: number) => st(add(mul(u, Math.cos(t)), v, Math.sin(t)), a4);
  return por3(st(u, a4), punto(TAU / 3), punto((2 * TAU) / 3), cam);
}
