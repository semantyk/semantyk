export type Forma = {
  n: string;
  g: string;
  w: [number, number] | null;
  o: [number, number] | null;
  c: string;
  u?: number[];
  v?: number[];
};

export function fib(w: Forma["w"], t: number) {
  if (!w) return [Math.cos(t), Math.sin(t), 0, 0];
  const k = 1 / Math.sqrt(1 + w[0] ** 2 + w[1] ** 2);
  const c = Math.cos(t) * k;
  const d = Math.sin(t) * k;
  return [w[0] * c - w[1] * d, w[0] * d + w[1] * c, c, d];
}

const datos: Forma[] = [
  { n: "0", g: "Cero", w: [0, 0], o: null, c: "#4fc3f7" },
  { n: "∞", g: "Infinito", w: null, o: [0, 0], c: "#ffb74d" },
  { n: "1", g: "Unidad", w: [1, 0], o: [-1, 0], c: "#81c784" },
  { n: "i", g: "Imaginario", w: [0, 1], o: [0, -1], c: "#ba68c8" },
];

export const FORMAS = datos.map((b) => ({ ...b, u: fib(b.w, 0), v: fib(b.w, Math.PI / 2) }));
