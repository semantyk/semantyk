import { HS as montaje } from "../logic/vivo.js";
import { boton, campo, flota, bloque, opcion } from "./atoms/boton.js";
import { unaForma } from "./molecules/forma.js";
import { eleccion, marca, selector as armaSelect } from "./molecules/select.js";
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
HS.opsD = () => HS.DIM.map((d, n) => `${HS.seccion(n)}<div class="sec">${opcion(`data-d="${n}"`, d, HS.ICO_DIM[n])}</div>`).join("");
HS.opsF = (txt, no) => HS.galerias({ va: D => !HS.sinForma(D) && HS.seDibuja(D) && D.k !== no && (!txt || HS.escribe(D.k)) });
HS.opsR = m => (HS.nombres(m) || []).map((n, j) => opcion(`data-papel="${j}"`, n)).join("");
HS.valsDe = m => { const V = HS.valores(m); if (V) return V; if (!HS.escribe(m)) return null; const S = new Set; for (const F of HS.TC) if (!F.gone) for (const A of HS.nodos(F.tri)) if (HS.llevaLetra(A)) { const v = HS.valor(A); if (v) S.add(v); } return S.size ? [...S].map(v => [v, HS.signif(v)]) : null; };
HS.opsV = m => (HS.valsDe(m) || []).map(([v, g]) => opcion(`data-v="${HS.esc(v).replace(/"/g, "&quot;")}"`, `<b>${HS.esc(v)}</b>${HS.esc(g)}`)).join("");
HS.nombreDe = A => (A.def ? A.t : A.m == null ? "" : A.r ? HS.nombres(A.up.m)?.[A.m] : HS.meta(A.m)?.[1]) || "Forma";
HS.raiz = A => A.up ? HS.raiz(A.up) : A;
HS.pliega = (el, v) => { el.classList.toggle("fuera", !v); el.inert = !v; };
/** Cambia algo sin animarse: queda en su lugar final de una vez. */
HS.deGolpe = (el, cambia) => {
  el.classList.add("ya");
  try { cambia(); void el.offsetWidth; } finally { el.classList.remove("ya"); }
};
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
const prueba = e => e >= 3 && e <= 8 && HS.PRUEBA[e] ? +e : 8;
HS.carga = e => {
 HS.SB.e = prueba(e);
 const { d, F = () => [] } = HS.PRUEBA[HS.SB.e], fila = T => HS.tri(HS.foco("", 1), T);
 for (const G of HS.TC) if (!G.gone) HS.T3.fuera(G);
 HS.vacia(HS.DC); HS.DC.push(...HS.metaformas(HS.METAFORMAS).map(fila));
 HS.ponEsp(d ?? HS.ESP.d, d != null);
 HS.run4 = false; HS.a4 = 0;
 HS.L3.nuevo(F().map(fila), false); HS.L3.mas();
 Object.assign(HS.VT, HS.VISTA);
 HS.ponOr(); HS.ponFov(); HS.asienta(); $("lista3").scrollTo(0, 0);
 HS.ponRp();
};
const orientacion = eleccion(HS, "or", "or", "Disposición", HS.GEO.ORIENTA.map(([n, , i]) => [n, i]), k => { HS.VT.ro = k; HS.ponOr(); });
HS.ponOr = () => orientacion(HS.VT.ro);
const representacion = eleccion(HS, "rp", "rp", "Representación",
 [["Desagregada", "circles"], ["Agregada", "playstation-circle"], ["Unificada", "circle"]], k => { HS.VT.rp = k; HS.ponRp(); });
HS.ponRp = () => { representacion(HS.VT.rp); HS.T3.indenta(HS.VT.rp === 0); };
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
