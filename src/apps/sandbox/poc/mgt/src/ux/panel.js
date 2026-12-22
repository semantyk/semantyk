import { HS as montaje } from "../logic/vivo.js";
import { boton, campo, flota, bloque } from "./atoms/boton.js";
import { unaForma } from "./molecules/forma.js";
import { selector as armaSelect, marca } from "./molecules/select.js";
import { instalarGestos } from "./organisms/gestos.js";
import { instalarListas } from "./organisms/listas.js";
import { instalarEspacio } from "./organisms/espacio.js";
import { instalarMetaformas } from "./organisms/metaformas.js";
import { instalarDemos } from "./organisms/demos.js";

export function instalar(HS = montaje) {
const { $ } = HS;
HS.hacia = (x, t, dt) => t ? Math.min(1, x + dt / HS.DIS) : Math.max(0, x - dt / HS.DIS);
HS.num = x => String(Math.round(x * 100) / 100);
HS.grados = th => HS.num(((th % 360) + 360) % 360) % 360 + "°";
const selector = (...a) => armaSelect(HS, ...a);
HS.bot = boton;
HS.campo = campo;
HS.bloque = bloque;
HS.flota = flota;
HS.unaForma = unaForma;
HS.DIM = ["Foco", "Flujo", "Faz", "Volumen", "Hipervolumen"];
HS.nomEsp = d => HS.DIM[d] ?? d + "D";
HS.seccion = n => `<span class="grupo" role="presentation">${n}D</span>`;
HS.opsD = () => HS.DIM.map((d, n) => `${HS.seccion(n)}<div class="sec"><button data-d="${n}" role="menuitem">${d}</button></div>`).join("");
HS.opsH = A => HS.DIM.map((_, n) => `<div class="sec"><button data-d="${n}" role="menuitem">${n}D</button>` + HS.arbol(n).filter(([D]) => !HS.desciende(D, A) && !HS.sinForma(D))
  .map(([D, h]) => `<button data-he="${D.k}" role="menuitem" style="--n:${h + 1}">${HS.nombreDe(D)}</button>`).join("") + "</div>").join("");
HS.heredaDe = A => HS.padreDe(A) ? HS.nombreDe(HS.padreDe(A)) : A.m != null ? A.m + "D" : "Metaforma";
HS.opsF = (lim, txt, no) => HS.DC.filter(F => !F.gone && !HS.sinForma(F.tri) && F.tri.m != null && lim != null && F.tri.m <= lim && (!txt || HS.escribe(F.tri.k)) && F.tri.k !== no).map(F => F.tri)
  .sort((a, b) => a.m - b.m || HS.nombreDe(a).localeCompare(HS.nombreDe(b), "es"))
  .map((D, i, L) => (!i || D.m !== L[i - 1].m ? (i ? "</div>" : "") + `${HS.seccion(D.m)}<div class="sec">` : "") + HS.renglonM(D) + (i === L.length - 1 ? "</div>" : "")).join("");
HS.opsR = m => (HS.nombres(m) || []).map((n, j) => `<button data-papel="${j}" role="menuitem">${n}</button>`).join("");
HS.valsDe = m => { const V = HS.valores(m); if (V) return V; if (!HS.escribe(m)) return null; const S = new Set; for (const F of HS.TC) if (!F.gone) for (const A of HS.nodos(F.tri)) if (HS.llevaLetra(A)) { const v = HS.valor(A); if (v) S.add(v); } return S.size ? [...S].map(v => [v, HS.signif(v)]) : null; };
HS.opsV = m => (HS.valsDe(m) || []).map(([v, g]) => `<button data-v="${HS.esc(v).replace(/"/g, "&quot;")}" role="menuitem"><b>${HS.esc(v)}</b>${HS.esc(g)}</button>`).join("");
HS.nombreDe = A => (A.def ? A.t : A.m == null ? "" : A.r ? HS.nombres(A.up.m)?.[A.m] : HS.meta(A.m)?.[1]) || "Metaforma";
HS.raiz = A => A.up ? HS.raiz(A.up) : A;
HS.limDe = A => HS.enCanvas() || HS.raiz(A).def ? Infinity : HS.ESP.d;
HS.pliega = (el, v) => { el.classList.toggle("fuera", !v); el.inert = !v; };
HS.deforma = (fc, ab) => { fc.classList.toggle("deforma", !ab); fc.setAttribute("aria-expanded", ab); for (const f of fc.querySelectorAll(":scope>.der,:scope>.izq>.flanco")) f.inert = !ab; };
HS.fondo = (fc, t) => { if (t.closest(".forma") !== fc) return false; const c = t.closest("button,label,.sel");
  return !c || fc.classList.contains("deforma") && !c.matches(".pide") && !!c.closest(".meta"); };
HS.PONES = new Map();

instalarGestos(HS);
const { lista, rotulo } = instalarListas(HS);

HS.MAG = { "0": 0, "1": 1, "∞": 2 }; HS.NOM = ["0", "1", "∞"]; HS.OPN = { "≠": "Distinguir", "=": "Igualar", "/": "Dividir" };
HS.lado = fs => { let k, th = 0, n = 0, m = 1; for (const [j, F] of fs.entries()) { if (!(F.v in HS.MAG)) return { t: `${F.v || "Un significante vacío"} no entra en la expresión` };
   if (!(F.r > 0)) return { t: `${F.v} sin magnitud no tiene dirección` }; const y = HS.MAG[F.v], s = j ? -1 : 1; th += s * F.th; n += s * F.n; m = j ? m / F.r : F.r;
   if (!j) k = y; else { if (k === y && y !== 1) return { t: `${HS.NOM[k]} / ${HS.NOM[k]} es indeterminado` }; k = Math.max(0, Math.min(2, k - y + 1)); } }
  return { k, th, n, m, solo: fs.length === 1 ? fs[0] : null }; };
HS.iguala = L => { const vis = L.filter(G => !G.gone), S = []; vis.forEach((F, j) => { if (!j || F.op !== "/") S.push([F]); else S[S.length - 1].push(F); });
  for (const F of vis) F.eq = null;
  for (let j = 1; j < S.length; j++) { const a = HS.lado(S[j - 1]), b = HS.lado(S[j]), F = S[j][0];
   if (a.t || b.t) { F.eq = { s: null, t: [a.t || b.t] }; continue; }
   const ig = F.op === "="; if (ig && a.k === b.k && b.solo && !b.solo.h) { const G = b.solo; HS.medir(G, a.m); HS.dirigir(G, a.th); G.n = a.n; G.h = true; G.fila.sigue(); b.m = a.m; b.th = a.th; b.n = a.n; }
   const misma = a.k === b.k, mg = Math.abs(a.m - b.m) <= 1e-9 * Math.max(1, a.m, b.m),
    v4 = HS.cerca(a.th + 180 * a.n - b.th - 180 * b.n, 720), sen = HS.cerca(a.n - b.n, 2), dir = HS.cerca(a.th - b.th, 360),
    sig = a.solo && b.solo ? (a.solo.sig.trim() === b.solo.sig.trim() ? "el mismo" : "distinto") : "no se compara: un lado es una división",
    t = [["Significante", misma ? "el mismo" : `${HS.NOM[a.k]} y ${HS.NOM[b.k]}`], ["Significado", sig], ["Magnitud", mg ? "la misma" : "distinta"],
     ["Sentido", sen ? "el mismo" : "distinto"], ["Dirección", dir ? "la misma" : "distinta"], ...sen && dir ? [["Vuelta en 4D", v4 ? "la misma" : "distinta"]] : []];
   F.eq = { s: !misma ? (ig ? "no" : "si") : mg && v4 ? (ig ? "si" : "no") : "medio", t }; } };

instalarMetaformas(HS);
instalarEspacio(HS);
instalarDemos(HS);

const focos = { 1: lista(1, HS.I1), 2: lista(2, HS.FC) };
HS.L3 = lista(3, HS.TC);
HS.L4 = lista(4, HS.DC, () => { const D = HS.nodo(null); return Object.assign(D, { def: true, k: "m" + D.id, he: null }); });
const prueba = e => e >= 3 && e <= 8 && HS.PRUEBA[e] ? +e : 8;
HS.carga = e => {
 HS.SB.e = prueba(e);
 const { d, F = () => [] } = HS.PRUEBA[HS.SB.e], fila = T => HS.tri(HS.foco("", 1), T);
 for (const G of HS.TC) if (!G.gone) HS.T3.fuera(G);
 HS.vacia(HS.DC); HS.L4.nuevo(HS.metaformas(HS.METAFORMAS).map(fila), false);
 HS.ponEsp(d ?? HS.ESP.d, d != null);
 HS.run4 = false; HS.a4 = 0;
 HS.L3.nuevo(F().map(fila), false); HS.L4.mas(); HS.L3.mas();
 Object.assign(HS.VT, HS.VISTA, { fovEle: false, camEle: false });
 HS.ponOr(); HS.ponFov(); HS.asienta(); $("lista3").scrollTo(0, 0);
 HS.pintaRepresentacion(HS.VT.rp);
};
const or = $("or").querySelector("button"), opciones = $("or").querySelector(".menu"), ic = k => "ti ti-" + HS.GEO.ORIENTA[k][2];
opciones.innerHTML = HS.GEO.ORIENTA.map(([n], k) => `<button data-or="${k}" role="menuitem"><i class="${ic(k)}"></i>${n}</button>`).join("");
HS.ponOr = () => { rotulo(or, "Disposición", ic(HS.VT.ro)); marca(opciones, "or", HS.VT.ro); };
selector(or, opciones, d => { HS.VT.ro = +d.or; HS.ponOr(); });
const ex = $("ex").querySelector("button"), pruebas = $("exP");
selector(ex, pruebas, ({ e }) => { if (prueba(e) !== HS.SB.e) HS.conFunde(() => { HS.carga(e); HS.sbPinta(); }); });
HS.enCero = () => HS.enCanvas() || HS.tab === 3 && HS.SB.e > 0;
HS.enFondo = () => !HS.enCanvas() && HS.SB.e === 8 && !HS.ESP.en;
HS.sbPinta = () => {
 const cero = HS.enCero();
 if (focos[HS.tab]) focos[HS.tab].mas();
 else if (!HS.enCanvas()) {
  if (!cero) HS.pintaDemo();
  else {
   const e = prueba(HS.SB.e), it = pruebas.querySelector(`[data-e="${e}"]`);
   rotulo(ex, it.textContent.trim(), it.querySelector("i").className); marca(pruebas, "e", e);
  }
 }
 document.documentElement.dataset.cero = cero ? "1" : "0"; $("ctl3").classList.toggle("cero", cero);
 if (cero && HS.enC === false) HS.asienta();
 HS.enC = cero;
};
}
