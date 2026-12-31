
import { enPantalla, silueta } from "./circulos.ts";
import { POLITOPOS } from "../data/politopos.ts";
import { TAU } from "./algebra.ts";
import { lodForma, mallaAristas, mallaAro, mallaEsfera, mallaHiperesfera, vuelta } from "./malla.ts";

/** Qué tanto se nota una sombra en una línea o en un punto. */
const LUZ_SOMBRA = 0.48;
const EJES = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]];

export function instalarGeometria(HS) {
  HS.GEOV = true;
  HS.gw = 1;
  const gira4 = p => HS.ESP.en && HS.ESP.d === 4 ? HS.rot4(p) : p;
  /** De 4D a 3D; null si queda detrás de la cámara. */
  const baja4 = ([x, y, z, h]) => {
    const DW = HS.distancia4();
    return h < DW ? HS.mul([x, y, z], DW / (DW - h)) : null;
  };
  /** La esfera que proyecta una hiperesfera; null si la cámara está dentro. */
  function sombra4(centro, r) {
    const DW = HS.distancia4(), [x, y, z, h] = gira4([...centro, 0]), L = DW - h, k = L * L - r * r;
    return L > r ? [HS.rot(HS.sombra(HS.mul([x, y, z], DW * L / k))), DW * r / Math.sqrt(k)] : null;
  }
  /** Las dimensiones que se ven en este espacio: x, luego z y luego y. En las demás solo cae la sombra. */
  const VISTA = [1, 3, 2];
  const espacio = () => HS.ESP.en ? HS.ESP.d : 4;
  const seVe = k => k > 2 || espacio() >= VISTA[k];
  /** La sombra de un punto en este espacio. */
  HS.sombra = p => p.map((x, k) => seVe(k) ? x : 0);
  /** De 4D a la cámara; null si queda detrás. */
  HS.proyecta = (p, h = 0) => { const q = baja4(gira4([...p, h])); return q && HS.rot(HS.sombra(q)); };
  const ejeVisto = e => HS.rot(HS.sombra(e.slice(0, 3)));
  HS.dimDe = A => A.r ? 0 : HS.meta(A.dm)?.[2] ?? null;
  HS.abiertas = A => A.up ? A.up.u * HS.abiertas(A.up) : 1;
  HS.ve = A => HS.abiertas(A.up?.r ? A.up : A);

  /** Sus vértices y aristas, si tiene. */
  const cuerpo = s => POLITOPOS[s.A?.dm];
  /** De 4D a 3D, lo que se mide desde el centro de una forma y con su radio. */
  const lugar4 = ({ mundo, r }) => {
    const c = gira4([...mundo, 0]), ejes = EJES.map(gira4);
    return v => baja4(c.map((x, i) => x + r * ejes.reduce((s, e, k) => s + v[k] * e[i], 0)));
  };
  /** Lo mismo, hasta la cámara. */
  function lugarEn(s, d) {
    if (d === 4) { const baja = lugar4(s); return v => { const q = baja(v); return q && HS.rot(HS.sombra(q)); }; }
    const ejes = EJES.slice(0, 3).map(ejeVisto);
    return v => s.C.map((x, i) => x + s.r * ejes.reduce((t, e, k) => t + v[k] * e[i], 0));
  }
  /** Las aristas de una forma, ya en la cámara. En una sombra, las que caen en el mismo lugar cuentan una vez. */
  function ladosDe(s) {
    const lugar = lugarEn(s, HS.dimDe(s.A)), lados = new Map();
    const clave = p => p.map((x, i) => Math.round((x - s.C[i]) / s.r * 1e4)).join();
    for (const L of cuerpo(s).aristas) {
      const pts = L.map(lugar);
      if (!pts.every(Boolean)) continue;
      const pasos = pts.map(clave), [ida] = [pasos.join(" "), pasos.toReversed().join(" ")].sort();
      if (new Set(pasos).size > 1) lados.set(ida, pts);
    }
    return [...lados.values()];
  }
  /** Lo que cada forma se aparta de la recta que une dos puntos, de t = 0 a 1: a lo alto, a lo hondo y en la cuarta dimensión.
      La curva alterna de lado: varias seguidas se unen sin picos. La hélice da una vuelta de diámetro 1;
      la hiperhélice, además, va y viene dos veces en la cuarta dimensión: su sombra es una hélice. */
  const DESVIO = {
    curva: (t, i) => [(i % 2 ? 1 : -1) * t * (1 - t)],
    helice: t => [Math.sin(TAU * t) / 2, (1 - Math.cos(TAU * t)) / 2],
    hiperhelice: t => [...DESVIO.helice(t), Math.sin(2 * TAU * t) / 2],
  };
  /** El tramo `i` de una forma que une puntos. */
  function une(forma, a, b, i) {
    const desvio = DESVIO[forma];
    if (!desvio) return [a.P, b.P];
    const largo = HS.add(b.mundo, a.mundo, -1), escala = Math.hypot(...largo);
    return Array.from({ length: 65 }, (_, k) => {
      const t = k / 64, [alto, hondo = 0, h = 0] = desvio(t, i);
      return HS.proyecta(HS.add(HS.add(a.mundo, largo, t), [0, hondo, alto], escala), h * escala);
    }).filter(Boolean);
  }

  /** La curva que rodea a una forma: la siguen su wireframe y su selección. */
  HS.contorno = ({ A, C, r, mundo }) => {
    const d = HS.dimDe(A);
    const [centro, radio] = (d === 4 && sombra4(mundo, r)) || [C, r];
    if (Math.min(d, espacio()) === 2) return HS.circ3(HS.unrot(centro), [1, 0, 0], [0, 0, 1], radio);
    return silueta(centro, radio, HS.camaraVista());
  };
  /** La sombra en una línea: de su extremo izquierdo al derecho. En un punto, los dos coinciden. */
  const tramo = s => {
    const pts = espacio() && cuerpo(s) ? ladosDe(s).flat() : [-s.r, s.r].map(x => HS.add(s.C, ejeVisto(EJES[0]), x));
    pts.sort((a, b) => a[0] - b[0]);
    return [pts[0], pts.at(-1)];
  };
  const orilla = s => {
    const K = HS.contorno(s);
    return K && HS.muestras(K, 0, HS.TAU, 2 * vuelta(lodForma(s.C, s.r, HS.camaraVista())));
  };
  const bordes = s => espacio() < 2 ? [tramo(s)] : cuerpo(s) ? ladosDe(s) : [orilla(s) ?? []];
  /** El círculo en pantalla de una forma o un punto. */
  HS.redondo = s => {
    if (!(s.r > 0)) return { ...HS.scr(s.C), r: HS.PT };
    const pts = bordes(s).flatMap(L => enPantalla(L, HS.camaraVista()));
    // Desde dentro, toda la pantalla.
    const Q = pts.length ? pts : [{ x: 0, y: 0 }, { x: HS.W, y: HS.H }], X = Q.map(q => q.x), Y = Q.map(q => q.y);
    const [x0, x1, y0, y1] = [Math.min(...X), Math.max(...X), Math.min(...Y), Math.max(...Y)];
    return { x: (x0 + x1) / 2, y: (y0 + y1) / 2, r: Math.max(x1 - x0, y1 - y0, 2 * HS.PT) / 2 };
  };

  /** Cómo se llena. En una línea o en un punto, una sombra no tiene con qué. */
  function relleno(s, op) {
    const d = HS.dimDe(s.A), ejes = EJES.slice(0, 3).map(ejeVisto), de = (C, r) => ({ C, ejes: ejes.map(e => HS.mul(e, r)), op });
    if (d === 4 && cuerpo(s)) return { forma: s.A.dm, puntos: cuerpo(s).vertices.map(lugar4(s)).filter(Boolean), ...de([0, 0, 0], 1) };
    const [centro, radio] = (d === 4 && sombra4(s.mundo, s.r)) || [s.C, s.r];
    return { forma: cuerpo(s) || d === 2 ? s.A.dm : "esfera", ...de(centro, radio) };
  }

  let glifos;
  HS.geometria = V => {
    const al = HS.ease(HS.gw);
    if (al && HS.ESP.eq > 0) HS.RETIC = { d: HS.ESP.d, al: al * HS.ease(HS.ESP.eq) };
    if (!V.S.length && !V.T.length && !V.D.length) return "";
    const estilo = getComputedStyle(document.documentElement);
    const borde = estilo.getPropertyValue("--borde").trim();
    const punteo = (pts, op) => HS.TRAZOS.push({ pts, col: borde, op, dotted: true });
    function mota(C, op) {
      if (op < .005) return;
      const { x, y } = HS.scr(C);
      HS.MARCAS.push({ x, y, r: 2.5, col: borde, op, fill: true });
    }
    const punteado = ({ firmes, finos }, op, lod) => {
      for (const [pts, luz] of [[firmes, op], [finos, op * lod.fade]]) if (pts.length) punteo(pts, luz);
    };
    function porDim(s, op) {
      const { C, r } = s, d = HS.dimDe(s.A);
      if (d == null || !(op > 0)) return;
      if (d === 0) return mota(C, op);
      if (espacio() === 0) return marca({ C, a: op * LUZ_SOMBRA }, HS.PT, true);
      if (d === 1 || espacio() === 1) return HS.TRAZOS.push({ pts: tramo(s), col, op: op * LUZ_SOMBRA });
      const cam = HS.camaraVista(), lod = lodForma(C, r, cam);
      if (cuerpo(s)) return punteado(mallaAristas(ladosDe(s), lod, cam), op, lod);
      const K = d < 4 && HS.contorno(s);
      if (K) punteado(mallaAro(K, lod), op, lod);
      if (d === 3) punteado(mallaEsfera(C, EJES.slice(0, 3).map(ejeVisto), r, lod, cam), op, lod);
      if (d === 4) punteado(mallaHiperesfera(lugarEn(s, d), lod, cam), op, lod);
    }
    const col = estilo.getPropertyValue("--text").trim(), { hv, bt, bw } = HS.VT;
    const seleccion = hv && new Set(HS.nodos(hv)), curvas = new Map();
    function punto(A, P, op, mundo) {
      if (al) mota(P, al * op * HS.ve(A));
      const curva = A.up;
      if (!curva || curva.r || !HS.serie(curva)) return;
      if (!curvas.has(curva)) curvas.set(curva, []);
      curvas.get(curva).push({ P, op, orden: A.dp, mundo });
    }
    if (al) for (const s of V.S) if (s.A) porDim(s, al * s.a * HS.ve(s.A));
    if (al) for (const t of V.T) punto(t.A, t.P, t.o.opl * t.al);
    for (const d of V.D) punto(d.A, d.C, d.a, d.mundo);
    for (const [curva, puntos] of curvas) {
      if (puntos.length < 2) continue;
      puntos.sort((a, b) => a.orden - b.orden);
      if (al) punteo([puntos[0].P, puntos.at(-1).P], al * Math.min(...puntos.map(p => p.op)) * HS.ve(curva));
      const visibles = puntos.filter(p => p.mundo);
      for (let i = 1; i < visibles.length; i++) {
        const a = visibles[i - 1], b = visibles[i];
        const pts = une(curva.dm, a, b, i);
        const trazo = { pts, col, op: Math.min(a.op, b.op) };
        for (let j = 1; j < pts.length; j++) (V.tramos ??= []).push([curva, pts[j - 1], pts[j]]);
        HS.TRAZOS.push(trazo);
        if (seleccion?.has(curva)) HS.TRAZOS.push(trazo);
      }
    }
    function marca({ C, a }, r, fill) {
      const { x, y } = HS.scr(C);
      HS.MARCAS.push({ x, y, r, col, op: a, fill });
    }
    for (const d of V.D) marca(d, HS.PT, true);
    if (seleccion) {
      for (const d of espacio() ? V.D : [...V.D, ...V.S]) if (seleccion.has(d.A)) marca(d, HS.PT + 3, false);
      if (al) for (const s of V.S) if (seleccion.has(s.A))
        for (const pts of bordes(s)) HS.TRAZOS.push({ pts, col, op: s.a });
    }
    const aro = bw > 0 && bt && HS.abraza(V, new Set(HS.nodos(bt)));
    if (aro) HS.MARCAS.push({ x: aro[0], y: aro[1], r: aro[2] + 12, col: borde, op: HS.ease(bw), fill: false, w: 2 });
    // Translúcidos: cada forma anidada suma un nivel.
    if (al && espacio() > 1) HS.RELLENOS = V.S.filter(s => s.A && s.a > 0).map(s => relleno(s, al * s.a * HS.ve(s.A)));
    if (!V.P.length) return "";
    const muted = estilo.getPropertyValue("--muted").trim();
    if (glifos?.dpr !== HS.DPR || muted !== glifos.muted || glifos.placas.length !== V.P.length ||
        V.P.some(({ t, col: c, a, m }, i) => {
          const p = glifos.placas[i];
          return p.t !== t || p.col !== c || p.a !== a || m.some((x, j) => x !== p.m[j]);
        })) glifos = { dpr: HS.DPR, muted, placas: V.P, svg: HS.letrasSvg(V, muted) };
    return glifos.svg;
  };
  HS.letrasSvg = (V, muted) => {
    const k = 1 / HS.DPR;
    return (V.P || []).map(P => {
      const a = P.a ?? 0;
      if (!(a > 0) || !P.t) return "";
      const L = HS.GEO.letras(P.t);
      if (!L?.d) return "";
      const tr = `matrix(${P.m.map(x => x * k).join(" ")})`;
      return `<g opacity="${HS.f(a)}"><path d="${L.d}" transform="${tr}" fill="none" stroke="${muted || P.col}" stroke-width="2" filter="url(#ol)"/><path d="${L.d}" transform="${tr}" fill="${P.col}"/></g>`;
    }).join("");
  };
}
