import { TAU } from "../logic/algebra";

type Punto = number[];
/** Una forma con vértices y aristas. Se mide contra la mitad de su lado o de su diámetro, que siempre es 1. */
export type Politopo = {
  vertices: Punto[];
  /** Los puntos por los que pasa cada una: dos si es recta. */
  aristas: Punto[][];
  /** Hasta dónde llegan sus esquinas. */
  radio: number;
  /** Lo que ocupa de frente: x0, z0, x1, z1. */
  caja: [number, number, number, number];
};

const PHI = (1 + Math.sqrt(5)) / 2;
const lejos = (a: Punto, b: Punto) => Math.hypot(...a.map((x, i) => x - b[i]));

const forma = (vertices: Punto[], aristas: Punto[][]): Politopo => {
  const X = vertices.map((v) => v[0]), Z = vertices.map((v) => v[2]);
  return {
    vertices, aristas,
    radio: Math.max(...vertices.map((v) => Math.hypot(...v))),
    caja: [Math.min(...X), Math.min(...Z), Math.max(...X), Math.max(...Z)],
  };
};

/** En un politopo regular, dos vértices son vecinos si nada queda más cerca. */
function regular(puntos: Punto[]): Politopo {
  const pares = puntos.flatMap((a, i) => puntos.slice(i + 1).map((b): [Punto, Punto] => [a, b]));
  const lado = Math.min(...pares.map(([a, b]) => lejos(a, b))), k = 2 / lado;
  const escala = (p: Punto) => p.map((x) => x * k);
  return forma(puntos.map(escala), pares.filter(([a, b]) => lejos(a, b) < lado * 1.001).map((L) => L.map(escala)));
}

/** Todas las combinaciones de signo de un punto. */
const signos = (p: Punto): Punto[] => p.reduce<Punto[]>(
  (L, x) => L.flatMap((q) => (x ? [[...q, x], [...q, -x]] : [[...q, 0]])), [[]]);
const vueltas = ([x, y, z]: Punto) => [[x, y, z], [y, z, x], [z, x, y]];
const ejes = (d: number) => Array.from({ length: d }, (_, i) => Array.from({ length: d }, (_, j) => +(i === j)));

/** Apoyado en un lado. */
const poligono = (n: number) => regular(Array.from({ length: n }, (_, i) => {
  const a = TAU * ((i + 0.5) / n - 0.25);
  return [Math.cos(a), 0, Math.sin(a)];
}));
/** Cada símplice es el anterior con un vértice más, a la misma distancia de todos. */
const simplice = (base: Punto[], sube: (p: Punto, h: number) => Punto) => {
  const n = base.length, r = Math.hypot(...base[0]), h = Math.sqrt(lejos(base[0], base[1]) ** 2 - r * r);
  return [...base.map((p) => sube(p, -h / (n + 1))), sube(base[0].map(() => 0), (h * n) / (n + 1))];
};
const TRIANGULO = [90, 210, 330].map((a) => [Math.cos((a * TAU) / 360), Math.sin((a * TAU) / 360)]);
const TETRAEDRO = simplice(TRIANGULO, (p, h) => [...p, h]);

/** El arco de un círculo de radio `r`, de `a` a `b` vueltas. `lugar` pone cada punto. */
const arco = (r: number, a: number, b: number, lugar: (u: number, v: number) => Punto) =>
  Array.from({ length: 25 }, (_, i) => {
    const t = TAU * (a + ((b - a) * i) / 24);
    return lugar(r * Math.cos(t), r * Math.sin(t));
  });
/** Una punta sobre una base redonda, a la que baja con rectas. */
const cono = (punta: Punto, base: Punto[], aros: Punto[][], apoyos: Punto[]) =>
  forma([punta, ...base], [...aros, ...apoyos.map((p) => [punta, p])]);
const CUARTOS = [0, 1, 2, 3].map((k) => k / 4);
const aro = (lugar: (u: number, v: number) => Punto) => CUARTOS.map((a) => arco(1, a, a + 1 / 4, lugar));
/** El sector mide un radio de alto y lo mismo de ancho: un sexto de vuelta. */
const REBANADA = arco(2, 4 / 6, 5 / 6, (x, z) => [x, 0, z + 1]);
const BASE = aro((x, y) => [x, y, -1]);
/** La base de un hipercono es una esfera, que se abre hacia la cuarta dimensión. */
const BASES = [aro((x, y) => [x, y, -1, 0]), aro((x, w) => [x, 0, -1, w]), aro((y, w) => [0, y, -1, w])].flat();
const ESFERA = Array.from({ length: 6 }, (_, k) => aro((u, w) => [u * Math.cos((k * TAU) / 12), u * Math.sin((k * TAU) / 12), -1, w])).flat(2);
const mitades = (aros: Punto[][]) => aros.flatMap((L) => [L[0], L[12]]);

const triangulo = poligono(3), tetraedro = regular(TETRAEDRO);
const pentacoron = regular(simplice(TETRAEDRO, (p, h) => [...p, h]));

/** La genérica se dibuja como la más simple de las suyas. */
export const POLITOPOS: Record<string, Politopo> = {
  poligono: triangulo, triangulo, cuadrado: poligono(4), pentagono: poligono(5), hexagono: poligono(6),
  sector: cono([0, 0, 1], REBANADA, [REBANADA], [REBANADA[0], REBANADA[24]]),
  cono: cono([0, 0, 1], BASE.flat(), BASE, mitades(BASE)),
  hipercono: cono([0, 0, 1, 0], ESFERA, BASES, mitades(BASES)),
  poliedro: tetraedro, tetraedro,
  cubo: regular(signos([1, 1, 1])),
  octaedro: regular(ejes(3).flatMap(signos)),
  dodecaedro: regular([...signos([1, 1, 1]), ...vueltas([0, 1 / PHI, PHI]).flatMap(signos)]),
  icosaedro: regular(vueltas([0, 1, PHI]).flatMap(signos)),
  policoro: pentacoron, pentacoron,
  hipercubo: regular(signos([1, 1, 1, 1])),
  hexadecacoron: regular(ejes(4).flatMap(signos)),
  icositetracoron: regular([[1, 1, 0, 0], [1, 0, 1, 0], [1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 0, 1], [0, 0, 1, 1]].flatMap(signos)),
};
