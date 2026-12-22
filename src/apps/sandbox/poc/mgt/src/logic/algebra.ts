export type Vec = number[];

export const TAU = 2 * Math.PI;
export const RAD = Math.PI / 180;
export const AX: Vec[] = [
  [1, 0, 0, 0],
  [0, 1, 0, 0],
  [0, 0, 1, 0],
  [0, 0, 0, 1],
];

export const dot = (a: Vec, b: Vec) => a.reduce((s, x, i) => s + x * b[i], 0);
export const add = (a: Vec, b: Vec, k = 1) => a.map((x, i) => x + k * b[i]);
export const mul = (a: Vec, k: number) => a.map((x) => x * k);
export const unit = (a: Vec) => mul(a, 1 / Math.hypot(...a));
export const orth = (v: Vec, base: Vec[]) =>
  base.reduce((u, e) => add(u, e, -dot(u, e)), v);
export const cross = (x: Vec, y: Vec): Vec => [
  x[1] * y[2] - x[2] * y[1],
  x[2] * y[0] - x[0] * y[2],
  x[0] * y[1] - x[1] * y[0],
];

export const qm = (a: Vec, b: Vec): Vec => [
  a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3],
  a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2],
  a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1],
  a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0],
];
export const cj = (a: Vec): Vec => [a[0], -a[1], -a[2], -a[3]];

export const ease = (x: number) => x * x * (3 - 2 * x);
