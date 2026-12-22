
export function instalarGeometria(HS) {
  HS.GEOV = true;
  HS.vis = 0.5;
  HS.gw = 1;
  HS.nivelDe = A => {
    let n = 0;
    for (let B = A; B; B = B.up) if (!B.r) n++;
    return Math.min(14, Math.max(1, n));
  };
  HS.luzDe = n => {
    const s = getComputedStyle(document.documentElement);
    const ink = s.getPropertyValue("--ink").trim();
    const a = s.getPropertyValue("--n" + n).trim();
    return `rgb(${ink} / ${a})`;
  };
  HS.FIB = new Map();
  HS.fibo = n => HS.FIB.get(n) ?? HS.FIB.set(n, [...Array(n)].map((_, i) => {
    const z = 1 - 2 * (i + .5) / n, r = Math.sqrt(1 - z * z), t = i * Math.PI * (3 - Math.sqrt(5));
    return [r * Math.cos(t), r * Math.sin(t), z];
  })).get(n);
  HS.REBANADAS = [1, 2, 3, 4, 5].map(k => {
    const a = k * Math.PI / 6;
    return [Math.sin(a), Math.cos(a), HS.fibo(Math.round(240 * Math.sin(a) ** 2))];
  });
  HS.proyecta4 = (p, w, DW) => {
    const [x, y, z, h] = HS.ESP.en && HS.ESP.d === 4 ? HS.rot4([...p, w]) : [...p, w];
    return h < DW ? HS.mul([x, y, z], DW / (DW - h)) : null;
  };
  HS.dimDe = A => A.r ? 0 : HS.meta(A.dm)?.[2] ?? null;
  HS.abiertas = A => A.up ? A.up.u * HS.abiertas(A.up) : 1;
  HS.ve = A => HS.abiertas(A.up?.r ? A.up : A);

  let glifos;
  HS.geometria = V => {
    const al = HS.ease(HS.gw);
    if (al && HS.ESP.eq > 0) HS.RETIC = { d: HS.ESP.d, al: al * HS.ease(HS.ESP.eq) };
    if (!V.S.length && !V.T.length && !V.D.length) return "";
    const estilo = getComputedStyle(document.documentElement);
    const borde = estilo.getPropertyValue("--borde").trim() || "#6b7280";
    const tinta = estilo.getPropertyValue("--wire").trim() || "#8b93a7";
    const punteo = (pts, op) => HS.TRAZOS.push({ pts, col: borde, op, dotted: true });
    function mota(C, op, r = 1.5) {
      if (op < .005) return;
      const { x, y } = HS.scr(C);
      HS.MARCAS.push({ x, y, r, col: tinta, op, fill: true });
    }
    function porDim(d, C, r, op, mundo) {
      if (d == null || !(op > 0)) return;
      if (d === 0) return mota(C, op, 2.5);
      const c = HS.unrot(C), X = [1, 0, 0], Y = [0, 1, 0], Z = [0, 0, 1];
      const ci = (...args) => punteo(HS.muestras(HS.circ3(...args), 0, HS.TAU), op);
      if (d === 1) return punteo([HS.rot(HS.add(c, X, -r)), HS.rot(HS.add(c, X, r))], op);
      if (d === 2) return ci(c, X, Z, r);
      if (d === 3) {
        ci(c, HS.unrot(X), HS.unrot(Z), r);
        for (const k of [-2, -1, 0, 1, 2]) {
          const a = k * Math.PI / 6;
          ci(HS.add(c, Z, r * Math.sin(a)), X, Y, r * Math.cos(a));
        }
        for (let k = 0; k < 6; k++) {
          const a = k * Math.PI / 6;
          ci(c, HS.add(HS.mul(X, Math.cos(a)), Y, Math.sin(a)), Z, r);
        }
      } else if (d === 4) {
        const DW = HS.distancia4();
        for (const [q, h, U] of HS.REBANADAS) for (const u of U) {
          const p = HS.proyecta4(HS.add(mundo ?? c, u, r * q), r * h, DW);
          if (p) mota(HS.rot(p), op);
        }
      }
    }
    const col = estilo.getPropertyValue("--text").trim(), { hv, bt, bw } = HS.VT;
    const seleccion = hv && new Set(HS.nodos(hv)), curvas = new Map();
    function punto(A, P, op, sinLetra) {
      if (al) mota(P, al * op * HS.ve(A), 2.5);
      const curva = A.up;
      if (!curva || curva.r || curva.dm !== "curva") return;
      if (!curvas.has(curva)) curvas.set(curva, []);
      curvas.get(curva).push({ P, op, orden: A.dp, sinLetra });
    }
    if (al) for (const s of V.S) if (s.A) porDim(HS.dimDe(s.A), s.C, s.r, al * s.a * HS.ve(s.A), s.mundo);
    if (al) for (const t of V.T) punto(t.A, t.P, t.o.opl * t.al, false);
    for (const d of V.D) punto(d.A, d.C, d.a, true);
    for (const [curva, puntos] of curvas) {
      if (puntos.length < 2) continue;
      puntos.sort((a, b) => a.orden - b.orden);
      if (al) punteo([puntos[0].P, puntos.at(-1).P], al * Math.min(...puntos.map(p => p.op)) * HS.ve(curva));
      const visibles = puntos.filter(p => p.sinLetra);
      for (let i = 1; i < visibles.length; i++) {
        const a = visibles[i - 1], b = visibles[i];
        const trazo = { pts: [a.P, b.P], col, op: Math.min(a.op, b.op) };
        (V.tramos ??= []).push([curva, a.P, b.P]);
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
      for (const d of V.D) if (seleccion.has(d.A)) marca(d, HS.PT + 3, false);
      if (al) for (const s of V.S) if (seleccion.has(s.A)) marca(s, HS.R0() * s.r, false);
    }
    const aro = bw > 0 && bt && HS.abraza(V, new Set(HS.nodos(bt)));
    if (aro) HS.MARCAS.push({ x: aro[0], y: aro[1], r: aro[2] + 12, col: borde, op: HS.ease(bw), fill: false, w: 2 });
    if (!V.P.length) return HS.relleno(V);
    const muted = estilo.getPropertyValue("--muted").trim();
    if (glifos?.dpr !== HS.DPR || muted !== glifos.muted || glifos.placas.length !== V.P.length ||
        V.P.some(({ t, col: c, a, m }, i) => {
          const p = glifos.placas[i];
          return p.t !== t || p.col !== c || p.a !== a || m.some((x, j) => x !== p.m[j]);
        })) glifos = { dpr: HS.DPR, muted, placas: V.P, svg: HS.letrasSvg(V, muted) };
    return HS.relleno(V) + glifos.svg;
  };
  HS.relleno = V => {
    if (!(HS.gw > 0)) return "";
    const al = HS.ease(HS.gw), R = HS.R0();
    return V.S.filter(s => s.A && s.a > 0).sort((a, b) => HS.nivelDe(a.A) - HS.nivelDe(b.A) || b.r - a.r).map(s => {
      const p = HS.scr(s.C), n = HS.nivelDe(s.A);
      return `<circle class="luz${n < 3 ? " fuera" : ""}" cx="${HS.f(p.x)}" cy="${HS.f(p.y)}" r="${HS.f(R * s.r)}" fill="${HS.luzDe(n)}" opacity="${HS.f(al * s.a * HS.ve(s.A))}"/>`;
    }).join("");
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
