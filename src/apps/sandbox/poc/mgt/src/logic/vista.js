import { instalaFundido } from "./fundido.js";
import { instalarGeometria } from "./geometria.js";
import { limitaZoom, R_BASE, VIS_DEF } from "./camara.ts";
import { PASO } from "./reticula.ts";
import { HS as montaje } from "./vivo.js";
import { instalarCamara } from "../ux/organisms/camara.js";
import { deslizador } from "../ux/molecules/select.js";

export function instalar(HS = montaje) {
if (HS.signal.aborted) return;
instalaFundido(HS);
HS.paso=function paso(dt){
 HS.VE.md=HS.hacia(HS.VE.md,HS.VE.cuatro,dt);
 for(const V of[HS.VE,HS.VT])V.rw=V.rw.map((x,k)=>HS.hacia(x,V.rp===k,dt));
 HS.VT.ow=HS.VT.ow.map((x,k)=>HS.hacia(x,HS.VT.ro===k,dt));
 HS.VT.bw=HS.hacia(HS.VT.bw,!!HS.VT.bl,dt);
 HS.ESP.eq=HS.hacia(HS.ESP.eq,HS.ESP.en,dt);
 HS.SB.p+=Math.max(-dt/HS.DIS,Math.min(dt/HS.DIS,HS.SB.to-HS.SB.p));
 HS.SB.sep=HS.hacia(HS.SB.sep,HS.SB.f[0].b!==HS.SB.f[1].b,dt);
 for(const L of[HS.I1,HS.FC,HS.TC,HS.DC])for(let i=L.length;i--;){const F=L[i];
 F.d=HS.hacia(F.d,!F.gone&&!(F.tri&&!F.tri.def&&F.tri.m==null),dt);if(F.mv){F.mv.p=Math.min(1,F.mv.p+dt/HS.DIS);if(F.mv.p===1)F.mv=null}F.o=HS.hacia(F.o,F.show,dt);if(F.mp<1){F.mp=Math.min(1,F.mp+dt/HS.DIS);F.m=F.m0+(F.r-F.m0)*HS.ease(F.mp)}F.va=HS.hacia(F.va,F.r>0,dt);HS.rota(F,dt);
 if(F.tp<1){F.tp=Math.min(1,F.tp+dt/HS.DIS);F.ta=F.t0+(((F.th-F.t0)%360+540)%360-180)*HS.ease(F.tp)}
 if(F.tri){for(const A of HS.nodos(F.tri)){A.pq=HS.hacia(A.pq,A.en,dt);
   const C=A.h.filter(B=>B.r?B.dm!==B.m:B.dp!==B.p);if(C.length&&C.every(B=>!B.q))for(const B of C)if(B.r)B.dm=B.m;else B.dp=B.p;
   if(!A.r&&!A.q&&!HS.visto(A))Object.assign(A,{dm:A.m,dt:HS.letraDe(A)});
   A.q=HS.hacia(A.q,A.en&&HS.dibuja(A)&&HS.visto(A)&&HS.enLugar(A),dt);A.e=HS.ease(A.q);A.uq=HS.hacia(A.uq,A.ab,dt);A.u=HS.ease(A.uq);if(!A.en&&!A.q&&!A.pq&&A.up){A.up.h.splice(A.up.h.indexOf(A),1);F.fila?.quita(A)}}}
 if(F.gone&&F.d===0){F.fila?.caja.remove();L.splice(i,1)}}}
 HS.PT = 5;
 /** Lo que se dibuja, en círculos de pantalla; de cada letra, sus cuatro esquinas. */
 function piezas(V, solo) {
   const va = ({ A }) => !solo || solo.has(A), R = HS.R0(), aire = 3 / HS.DPR;
   const formas = [...(HS.gw > 0 ? V.S : []), ...V.D].filter(va).map(HS.redondo);
   const letras = V.T.filter(e => va(e) && e.o.opl * e.al > 0).flatMap(({ t, C, sc }) => {
     const { box } = HS.GEO.letras(t) ?? {};
     if (!box) return [];
     const p = HS.scr(C), k = R * sc, [cx, cy] = HS.GEO.centro(t), [x0, y0, x1, y1] = box;
     return [x0, x1].flatMap(x => [y0, y1].map(y =>
       ({ x: p.x + k * (x - cx) + (x === x0 ? -aire : aire), y: p.y - k * (y - cy) + (y === y0 ? aire : -aire), r: 0 })));
   });
   return [...formas, ...letras];
 }
 /** Qué tan lejos de (x, y) llegan. */
 const alcance = (P, x, y) => Math.max(0, ...P.map(q => Math.hypot(q.x - x, q.y - y) + q.r));
 /** El círculo que encierra a unas formas. */
 HS.abraza = (V, solo) => {
   const P = piezas(V, solo);
   if (!P.length) return null;
   const medio = k => (Math.min(...P.map(q => q[k] - q.r)) + Math.max(...P.map(q => q[k] + q.r))) / 2;
   const x = medio("x"), y = medio("y");
   return [x, y, alcance(P, x, y)];
 };
 /** El radio libre alrededor del centro, con 10 unidades de aire hasta la interfaz. */
 function libre() {
   const aire = 5 * parseFloat(getComputedStyle(document.documentElement).fontSize), x = HS.W / 2, y = HS.H / 2;
   const lejos = [...document.querySelectorAll("#top > *, #esp, #lista3, .bajo, #inicio, .ajustes")].map(e => {
     const c = e.getBoundingClientRect();
     return Math.hypot(Math.max(c.left - x, 0, x - c.right), Math.max(c.top - y, 0, y - c.bottom));
   });
   return Math.max(aire, Math.min(x, y, ...lejos) - aire);
 }
 /** El zoom con el que todo cabe, con el origen en medio. */
 HS.encuadre = () => {
   const { yaw, pitch, zoom, panX, panY } = HS, L = HS.VT.L.filter(F => !F.gone);
   const mide = z => {
     HS.zoom = z;
     return alcance(piezas(HS.vistaC({ ...HS.VT, L })), HS.W / 2, HS.H / 2);
   };
   [HS.yaw, HS.pitch] = HS.CAMARAS[HS.VT.cam][1];
   HS.panX = HS.panY = 0;
   let z = 1, r = mide(z);
   // Un punto en el origen mide lo mismo con cualquier zoom.
   if (r > HS.PT) for (let i = 0; i < 6; i++) r = mide(z = limitaZoom(z * libre() / r));
   Object.assign(HS, { yaw, pitch, zoom, panX, panY });
   return z;
 };
 instalarCamara(HS);
 HS.ponEspYa=(d,en)=>{HS.ponEsp(d,en);HS.ESP.d0=HS.ESP.d;HS.ESP.dp=1;HS.ESP.eq=+!!en},
 HS.asienta=()=>{HS.ponEspYa(HS.ESP.d,HS.ESP.en);HS.gw=+(HS.GEOV&&HS.enCero());
  HS.VT.rw=HS.VT.rw.map((_,k)=>+(k===HS.VT.rp));HS.VT.ow=HS.VT.ow.map((_,k)=>+(k===HS.VT.ro));
  for(const F of[...HS.TC,...HS.DC])if(F.gone)F.d=F.o=0;else{F.d=+(!(F.tri&&!F.tri.def&&F.tri.m==null));F.o=1;F.show=true;if(F.tri)HS.ya(F.tri)}
  HS.run=false;HS.camara();HS.play();HS.giro4();HS.centra();HS.centrar(1)};
 const clave = "hiperesfera", sitios = {}, { signal } = HS;
 const definicion = A => A.def ? { def: true, k: A.k, he: A.he ?? null } : {};
 function nodo(A) {
   const { r, m, t, p, ab, en, h } = A;
   return { r, m, t: A.m === "punto" && !A.def && !HS.llevaLetra(A) ? "" : t, p, ab, en, ...definicion(A), h: h.filter(B => B.en).map(nodo) };
 }
 const formas = L => L.filter(F => !F.gone && F.tri).map(F => nodo(F.tri));
 function captura() {
   const { en, d } = HS.ESP, { rp, ro, cam, fov } = HS.VT;
   const { yaw, pitch, zoom, panX, panY, run, run4, a4, giro, centro, vis } = HS;
   return { esp: { en, d }, tc: formas(HS.TC), dc: formas(HS.DC), rp, ro, cam, fov,
     geo: HS.GEOV, vis, run, run4, a4, giro, ...centro
       ? { yaw: centro.y0 + centro.dy, pitch: centro.p1, zoom: centro.z1, panX: 0, panY: 0 }
       : { yaw, pitch, zoom, panX, panY } };
 }
 HS.vacia = L => {
   for (const F of L) F.fila?.caja.remove();
   L.length = 0;
 };
 function alza(S, up = null) {
   if (!S || typeof S !== "object" || Array.isArray(S) || typeof (S.t ?? "") !== "string")
     throw new TypeError("Nodo de Canvas inválido");
   const A = Object.assign(HS.nodo(up, !!S.r, S.m === "superficie" ? "circulo" : S.m), definicion(S),
     { t: S.t ?? "", p: S.p ?? 0, ab: !!S.ab, en: S.en !== false });
   if (A.m === "punto" && !A.def && !HS.llevaLetra(A)) A.t = "";
   A.h = (S.h ?? []).map(B => alza(B, A));
   return A;
 }
 const fila = A => HS.tri(HS.foco("", 1), A);
 const indice = (n, lista, base = 0) => Number.isInteger(n) && n >= 0 && n < lista.length ? n : base;
 function aplica(S = {}) {
   HS.vacia(HS.TC);
   HS.vacia(HS.DC);
   HS.PONES.clear();
   const d = S.esp?.d, rp = indice(S.rp, HS.VT.rw);
   HS.ponEsp(Number.isSafeInteger(d) && d >= 0 ? d : 4, S.esp?.en !== false);
   HS.a4 = Number.isFinite(S.a4) ? S.a4 : 0;
   HS.run4 = S.run4 === true;
   HS.giro = indice(S.giro, HS.GIROS, HS.GIRO_DEF);
   Object.assign(HS.VT, { rp, ro: indice(S.ro, HS.VT.ow, HS.VISTA.ro), cam: indice(S.cam, HS.CAMARAS),
     fov: Number.isFinite(S.fov) ? S.fov : HS.VISTA.fov });
   HS.ponRp();
   HS.vis = Number.isFinite(S.vis) ? S.vis : VIS_DEF;
   reticula(S.geo !== false);
   HS.ponOr();
   HS.ponCam();
   HS.ponFov();
   // Las de siempre, al día, y las propias que se hayan guardado.
   const base = HS.metaformas(HS.METAFORMAS), suyas = new Set([...base.map(A => A.k), "superficie"]);
   const dc = [...base, ...(S.dc ?? []).filter(A => !suyas.has(A.k)).map(A => alza(A))];
   HS.DC.push(...dc.map(fila));
   HS.L3.nuevo((S.tc ?? []).map(A => fila(alza(A))), false);
   HS.L3.mas();
   HS.asienta();
   for (const k of ["yaw", "pitch", "panX", "panY"]) if (Number.isFinite(S[k])) HS[k] = S[k];
   if (Number.isFinite(S.zoom) && S.zoom > 0) HS.zoom = limitaZoom(S.zoom);
   HS.run = S.run === true;
   HS.camara();
   HS.play();
 }
 const cambios = new Set();
 let firma, tab, pendiente, timer, escritura = true;
 const arbol = A => A && typeof A === "object" && !Array.isArray(A) &&
   typeof (A.t ?? "") === "string" && (A.h == null || Array.isArray(A.h) && A.h.every(arbol));
 function lee() {
   const texto = localStorage.getItem(clave);
   if (texto === null) return {};
   let S = JSON.parse(texto);
   if (!S || typeof S !== "object" || Array.isArray(S) || ![undefined, 1, 2].includes(S.v))
     throw new Error("Formato de MGT desconocido");
   if (S.tab === 4 && S.canvas == null && (S.tc || S.dc)) {
     const { v, tab, tema, canvas, ...plano } = S;
     S = { tab, canvas: plano };
   }
   const C = S.canvas;
   if (C != null && (C.tc == null && C.dc == null ||
       [C.tc, C.dc].some(L => L != null && (!Array.isArray(L) || !L.every(arbol)))))
     throw new Error("Canvas inválido");
   return S;
 }
 function memoriza(n, alEntrar = false) {
   const sitio = sitios[n] = captura();
   if (n === 3) {
     const { e, d, sg, to, f, m } = HS.SB;
     Object.assign(sitio, { e, d, sg, to, f, m });
   }
   const nueva = JSON.stringify({ ...sitio, yaw: sitio.run ? null : sitio.yaw, a4: sitio.run4 ? null : sitio.a4 });
   if (!alEntrar && nueva !== firma) cambios.add(n);
   firma = nueva;
 }
 HS.cambiaSitio = (n, anterior) => {
   if (n === anterior) return;
   memoriza(anterior);
   try {
     if (n === 4 && !cambios.has(4)) sitios[4] = lee().canvas ?? undefined;
     aplica(sitios[n]);
     if (n === 4 && HS.TC.some(F => F.gone || HS.nodos(F.tri).some(A => !A.en))) escritura = false;
   } catch (error) {
     if (n !== 4) throw error;
     escritura = false;
     console.warn("No se pudo recuperar Canvas; se conserva el original", error);
     aplica();
   }
   memoriza(n, true);
 };
 function guarda() {
   clearTimeout(timer);
   if (!pendiente || !escritura || !HS.ESCENA) return;
   try {
     memoriza(HS.tab);
     if (cambios.size || tab !== HS.tab) {
       const S = lee();
       if (cambios.has(3) || S.e == null && !S.tc && !S.dc) Object.assign(S, sitios[3]);
       if (cambios.has(4)) S.canvas = sitios[4];
       if (tab !== HS.tab || S.tab == null) S.tab = HS.tab;
       if (S.tab === 4) S.canvas ??= { tc: [], dc: [] };
       S.v = 2;
       localStorage.setItem(clave, JSON.stringify(S));
       cambios.clear();
       tab = HS.tab;
     }
     pendiente = false;
   } catch (error) { console.warn("No se pudo guardar MGT; se conserva el original", error); }
 }
 function cambio() {
   pendiente = true;
   clearTimeout(timer);
   timer = setTimeout(guarda, 400);
 }
 HS.restaura = () => {
   HS.carga(8);
   HS.setTab(3);
   HS.iniciaFundido();
   memoriza(3, true);
   try {
     if (lee().tab === 4) HS.setTab(4);
   } catch (error) { console.warn("No se pudo leer el estado de MGT", error); return; }
   tab = HS.tab;
   for (const tipo of ["click", "input", "change", "keydown", "pointerup", "pointercancel", "wheel", "focusout"])
     addEventListener(tipo, cambio, { signal, capture: true, passive: true });
   addEventListener("pagehide", guarda, { signal });
   signal.addEventListener("abort", guarda, { once: true });
 };

 instalarGeometria(HS);
 HS.UNIDAD=()=>PASO/R_BASE(HS);
 HS.ctxGEO.UNIDAD=HS.UNIDAD;
 const visibilidad = deslizador(HS, "vis", "Visibilidad", v => { HS.vis = v; });
 function reticula(visible) {
   HS.GEOV = visible;
   HS.$("geo").setAttribute("aria-pressed", String(visible));
   HS.fundeIcono(HS.$("geo"), "ti ti-cube-3d-sphere" + (visible ? "-off" : ""));
   visibilidad(HS.vis, visible);
 }
 HS.tg("geo", () => HS.GEOV, reticula, "Retícula", "Retícula");
 reticula(!!HS.GEOV);
}
