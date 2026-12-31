import { MUTED } from "../data/visual";
import { ease } from "./algebra";
import { formaDe } from "./hopf";

export type Foco = ReturnType<typeof foco>;

export function signif(v: string) {
  return formaDe(v)?.g ?? "";
}

export function foco(v: string, d: number) {
  return {
    v,
    sig: signif(v),
    d,
    o: 1,
    show: true,
    gone: false,
    r: 1,
    m: 1,
    m0: 1,
    mp: 1,
    mk: 1,
    va: 1,
    n: 0,
    q: 0,
    nt: 0,
    q0: 0,
    tq: 0,
    th: 0,
    ta: 0,
    t0: 0,
    tp: 1,
    phi: 0,
    h: false,
    op: "≠",
    eq: null,
    /** Las que ocupa en la retícula. */
    ancho: null as number | null,
    mv: null as { x0: number; p: number } | null,
  };
}

export function colorDe(F: Foco, tenue = MUTED) {
  return formaDe(F.v)?.c ?? tenue;
}

export function vueltas(F: Foco, easeFn = ease) {
  const k = Math.floor(F.q);
  return k + easeFn(F.q - k);
}
