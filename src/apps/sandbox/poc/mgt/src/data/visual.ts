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
export const RO_FORMA = 0.1;
export const U_GEO = 2 * RO_FORMA;
export const LF = 1.6;
export const RP = 10;
export const KI = 2 * Math.sqrt(3) - 3;
export const RA = 0.5 * RM;
export const FG = 15;
export const DIS = 0.35;
export const YAW = -0.5;
export const PITCH = 0.3;
export const SC = 0.25;
export const LIM = 4e4;
export const MUTED = "#969db0";

export function lugarSimetrico(n: number, i: number) {
  if (!(n > 0) || i < 0 || i >= n) return 0;
  if (n % 2) return i - (n - 1) / 2;
  return i < n / 2 ? i - n / 2 : i - n / 2 + 1;
}

export function lugaresReticula(e: number[], paso: number) {
  const n = e.length;
  const out = Array.from({ length: n }, () => 0);
  if (!n || !(paso > 0)) return out;
  const vivos = e.map((v, i) => (v > 1e-9 ? i : -1)).filter((i) => i >= 0);
  const k = e.findIndex((v) => v > 1e-9 && v < 1 - 1e-9);
  if (k < 0) {
    vivos.forEach((i, j) => {
      out[i] = lugarSimetrico(vivos.length, j) * paso;
    });
    return out;
  }
  const fijos = vivos.filter((i) => i !== k);
  vivos.forEach((i) => {
    if (i === k) {
      out[i] = lugarSimetrico(vivos.length, vivos.indexOf(k)) * paso * e[k];
      return;
    }
    const a = fijos.length ? lugarSimetrico(fijos.length, fijos.indexOf(i)) : 0;
    const b = lugarSimetrico(vivos.length, vivos.indexOf(i));
    out[i] = (a + (b - a) * e[k]) * paso;
  });
  return out;
}
