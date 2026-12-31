import { FORMAS } from "../data/formas";
import { KI, LF, LIM, RA, RM, SP, lugaresReticula } from "../data/visual";
import { RAD, add, ease, mul, type Vec } from "./algebra";
import { proyeccion, type Camara } from "./camara";
import { circle } from "./circulos";
import { colorDe, foco, type Foco, vueltas } from "./foco";
import { formaDe, fp, normal, sphere, st } from "./hopf";

export type EsferaVista = { col: string; C: Vec; r: number; a: number };
export type FlechaVista = ReturnType<typeof arrow>;

export function arrow(c: Vec, a: Vec, L: number, col: string, op: number) {
  const rh = 0.06 * L;
  return { c, a, L, hl: Math.sqrt(3) * rh, rh, rs: 0.016 * L, col, op };
}

export function focosHiperesfera(): Foco[] {
  return FORMAS.map((b) => foco(b.n, 1));
}

export function focosEsferas(): Foco[] {
  return [foco("0", 1)];
}

export function vistaHiperesfera(I1: Foco[], cam: Camara) {
  const S: EsferaVista[] = [];
  const A: FlechaVista[] = [];
  const C: {
    F: Foco;
    b: NonNullable<ReturnType<typeof formaDe>>;
    a: number;
    K: NonNullable<ReturnType<typeof circle>>;
    t0: number;
  }[] = [];
  for (const F of I1) {
    const b = formaDe(F.v);
    const a = ease(F.d) * ease(F.o);
    if (!b || !(a > 0)) continue;
    const Q = sphere(normal(b, F.phi), cam.a4);
    if (Q) S.push({ col: b.c, C: Q.c, r: Q.r, a });
    const K = circle(b.u, b.v, cam.a4, cam);
    if (!K || K.rx > LIM) continue;
    const t0 = (F.ta * RAD) / 2;
    const pt = st(fp(b, ((F.ta + 180 * vueltas(F)) * RAD) / 2), cam.a4);
    const v = add(pt, K.c, -1);
    const L = Math.hypot(...v);
    A.push(arrow(K.c, mul(v, 1 / L), L, b.c, a));
    C.push({ F, b, a, K, t0 });
  }
  return { S, A, C };
}

export const eje = (th: number): Vec => [-Math.sin(th), 0, Math.cos(th)];

export function focosVista(L: Foco[], paso = 0, tenue?: string) {
  const e = L.map((F) => ease(F.d));
  const xs = paso ? lugaresReticula(e, paso, L.map((F) => F.ancho ?? 1)) : null;
  const sp = L.map((F, i) => e[i] * (paso || Math.max(SP, 2 * RM * F.m + SP - 2 * RM)));
  const T = sp.reduce((s, x) => s + x, 0);
  const z = paso ? 1 : Math.min(1, LF / Math.max(0, T - SP));
  let w = 0;
  return L.map((F, i) => {
    const R = z * RM * F.m * e[i];
    const Q = vueltas(F);
    const k = Math.floor(Q);
    const sg = (k % 2 ? -1 : 1) * (1 - 2 * (Q - k));
    const op = ease(F.o);
    const n = eje(F.ta * RAD);
    const tq = ((F.ta + 180 * Q) * RAD) / 2;
    const x = xs ? xs[i] : z * (w + sp[i] / 2 - T / 2);
    const o = {
      F,
      c: [F.mv ? F.mv.x0 + (x - F.mv.x0) * ease(F.mv.p) : x, 0, 0],
      R,
      n,
      a4: eje(tq),
      tq,
      L: R * Math.abs(sg),
      a: sg < 0 ? mul(n, -1) : n,
      t0: (F.ta * RAD) / 2,
      k: z * e[i],
      ra: z * RA * e[i],
      lab: F.v,
      col: colorDe(F, tenue),
      op,
      opl: op * e[i],
    };
    w += sp[i];
    return o;
  });
}

export function glifos(
  o: ReturnType<typeof focosVista>[number],
  w1: number,
  w2: number,
) {
  const g: { k: string; c: Vec; r: number; a: number }[] = [];
  if (w1 > 0) {
    const ri = o.R * KI;
    const d = o.R - ri;
    for (const [k, an] of [
      ["mag", 90],
      ["sen", 210],
      ["dir", 330],
    ] as const) {
      g.push({
        k,
        c: add(o.c, [d * Math.cos(an * RAD), 0, d * Math.sin(an * RAD)]),
        r: ri,
        a: o.op * w1,
      });
    }
  }
  if (w2 > 0) {
    const r = o.ra * ease(o.F.va);
    for (const [k, u] of [
      ["sen", 1],
      ["dir", -1],
    ] as const) {
      g.push({ k, c: add(o.c, [0, 0, u * (o.R + r)]), r, a: o.op * w2 });
    }
  }
  return g.filter((x) => x.r > 0 && x.a > 0);
}

export function vistaDeFocos(fo: ReturnType<typeof focosVista>, rw: number[], md: number) {
  const M = ease(md);
  const [w0, w1, w2] = rw.map(ease);
  return {
    fo,
    M,
    w0,
    w1,
    w2,
    S: [
      ...fo
        .filter((o) => o.R > 0 && o.op > 0)
        .map(({ col, c, R, op }) => ({ col, C: c, r: R, a: op })),
      ...fo.flatMap((o) => glifos(o, w1, w2).map(({ c, r, a }) => ({ col: o.col, C: c, r, a }))),
    ],
    A: [
      ...fo.map((o) => arrow(o.c, o.a4, o.R, o.col, o.op * M * w0)),
      ...fo.map((o) => arrow(o.c, o.a, o.L, o.col, o.op * (1 - M) * w0)),
    ].filter((x) => x.L > 0 && x.op > 0),
  };
}

export function esferasEnCamara(S: EsferaVista[], cam: Camara): EsferaVista[] {
  const { rot } = proyeccion(cam);
  return S.map((s) => ({ ...s, C: rot(s.C) }));
}
