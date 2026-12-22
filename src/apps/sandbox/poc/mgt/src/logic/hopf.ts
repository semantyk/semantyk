import { FORMAS, fib, type Forma } from "../data/formas";
import { SC } from "../data/visual";
import { AX, add, dot, mul, orth, unit, type Vec } from "./algebra";

export { fib };

const P = fib([-0.4, 0.4], 0.4);
const E: Vec[] = [];
for (const e of AX) {
  const r = orth(e, [P, ...E]);
  if (Math.hypot(...r) > 0.3 && E.length < 3) E.push(unit(r));
}

export function rot4(x: Vec, a4: number): Vec {
  const c = Math.cos(a4);
  const s = Math.sin(a4);
  const c2 = Math.cos(0.6 * a4);
  const s2 = Math.sin(0.6 * a4);
  return [
    c * x[0] - s * x[3],
    c2 * x[1] - s2 * x[2],
    s2 * x[1] + c2 * x[2],
    s * x[0] + c * x[3],
  ];
}

export function st(x: Vec, a4: number): Vec {
  x = rot4(x, a4);
  const d = Math.max(1e-9, 1 - dot(x, P));
  return E.map((e) => (dot(x, e) / d) * SC);
}

export function sphere(n: Vec, a4: number) {
  n = rot4(n, a4);
  const n0 = dot(n, P);
  if (Math.abs(n0) < 1e-4) return null;
  return { c: E.map((e) => (-dot(n, e) / n0) * SC), r: SC / Math.abs(n0) };
}

export function normal(b: Forma, phi: number) {
  const q = fib(b.o, phi);
  let best: Vec | null = null;
  for (const e of AX) {
    const r = orth(e, [b.u!, b.v!, q]);
    if (!best || Math.hypot(...r) > Math.hypot(...best)) best = r;
  }
  return unit(best!);
}

export const fp = (b: Forma, t: number) =>
  add(mul(b.u!, Math.cos(t)), b.v!, Math.sin(t));

export function formaDe(v: string) {
  return FORMAS.find((b) => b.n === v);
}
