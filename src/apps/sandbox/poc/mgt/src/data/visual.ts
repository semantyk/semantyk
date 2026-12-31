export const BACK = 0.4;
export const WN = 3;
export const WF = 1.5;
export const RD = 6.5;
export const FT = 22;
export const FD = 17;
export const LA = 0.42;
export const LB = 0.58;
export const EPS = 1e-6;
export const RF = 3;
export const RM = 0.45;
export const SP = 1.1;
export const U_GEO = 0.2;
export const LF = 1.6;
export const RP = 10;
export const KI = 2 * Math.sqrt(3) - 3;
export const RA = 0.5 * RM;
export const FG = 15;
/** La misma duración que `--dis` en tokens.css. */
export const DIS = 0.35;
export const YAW = -0.5;
export const PITCH = 0.3;
export const SC = 0.25;
export const LIM = 4e4;
export const MUTED = "#969db0";

/** Centros de unas piezas en fila, según lo que mide cada una: pegadas, y la fila entera centrada en el origen. */
export function enFila(anchos: number[]) {
  let x = -anchos.reduce((suma, a) => suma + a, 0) / 2;
  return anchos.map((a) => (x += a) - a / 2);
}

/** Lo mismo mientras algunas entran o salen: `e` es cuánto está cada una. */
export function lugaresReticula(e: number[], paso: number, anchos = e.map(() => 1)): number[] {
  const g = e.find((v) => v > 1e-9 && v < 1 - 1e-9);
  if (g !== undefined) {
    const [sin, con] = [0, 1].map((fin) => lugaresReticula(e.map((v) => (v === g ? fin : v)), paso, anchos));
    return sin.map((x, i) => x + (con[i] - x) * g);
  }
  const vivas = e.flatMap((v, i) => (v > 1e-9 ? [i] : [])), out = e.map(() => 0);
  enFila(vivas.map((i) => anchos[i])).forEach((x, j) => { out[vivas[j]] = x * paso; });
  return out;
}
