import { instalaFundido } from "./fundido.js";
import { instalarGeometria } from "./geometria.js";
import { limitaZoom } from "./camara.ts";
import { pasoDe, VIS_DEF } from "./reticula.ts";
import { HS as montaje } from "./vivo.js";
import { instalarCamara } from "../ux/organisms/camara.js";
import { montaRegula } from "../ux/molecules/regula.js";
import { selector } from "../ux/molecules/select.js";

export function instalar(HS = montaje) {
if (HS.signal.aborted) return;
instalaFundido(HS);
HS.paso=function paso(dt, ahora = performance.now()){
 HS.avanzaFundido(ahora);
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
 HS.PT=5,HS.abraza=(V,N)=>{const de=({A})=>!N||N.has(A),R=HS.R0(),
 Q=[...[...(HS.gw>0?V.S||[]:[]),...(V.D||[])].filter(de).map(e=>{const p=HS.scr(e.C),r=e.r>0?R*e.r:HS.PT;return{x:p.x,y:p.y,r,b:[p.x-r,p.y-r,p.x+r,p.y+r]}}),
  ...(V.T||[]).filter(e=>de(e)&&e.o.opl*e.al>0).flatMap(({t,C,sc})=>{const L=HS.GEO.letras(t);if(!L?.box)return[];const p=HS.scr(C),k=R*sc,[ux,uy]=HS.GEO.centro(t),[x0,y0,x1,y1]=L.box,g=3/HS.DPR,
   xa=p.x+k*(x0-ux)-g,xb=p.x+k*(x1-ux)+g,ya=p.y-k*(y1-uy)-g,yb=p.y-k*(y0-uy)+g;return[{b:[xa,ya,xb,yb]}]})];
 if(!Q.length)return null;const x0=Math.min(...Q.map(q=>q.b[0])),x1=Math.max(...Q.map(q=>q.b[2])),y0=Math.min(...Q.map(q=>q.b[1])),y1=Math.max(...Q.map(q=>q.b[3])),
  cx=(x0+x1)/2,cy=(y0+y1)/2;return[cx,cy,Math.max(...Q.map(q=>q.r!=null?Math.hypot(q.x-cx,q.y-cy)+q.r:Math.max(Math.hypot(q.b[0]-cx,q.b[1]-cy),Math.hypot(q.b[2]-cx,q.b[1]-cy),Math.hypot(q.b[0]-cx,q.b[3]-cy),Math.hypot(q.b[2]-cx,q.b[3]-cy))))]};
 HS.hueco=()=>{const g=HS.raizPx(),U=[...document.querySelectorAll('#ctl1,#ctl2,#ctl3,#lista3,#inicio,#mf,#tabs,#ex,#esp,.reps,#formas,#rail-der,#ajustes,#bar')]
  .flatMap(e=>{const r=e.getBoundingClientRect(),
   x0=Math.max(0,r.left),y0=Math.max(0,r.top),x1=Math.min(HS.W,r.right),y1=Math.min(HS.H,r.bottom);return x1>x0&&y1>y0?[[x0-g,y0-g,x1+g,y1+g]]:[]}),
 xA=g,yA=g,xB=HS.W-g,yB=HS.H-g,
 xs=[...new Set([xA,xB,...U.flatMap(([l,,r])=>[Math.max(xA,Math.min(xB,l)),Math.max(xA,Math.min(xB,r))])])].sort((a,b)=>a-b),
 ys=[...new Set([yA,yB,...U.flatMap(([,t,,b])=>[Math.max(yA,Math.min(yB,t)),Math.max(yA,Math.min(yB,b))])])].sort((a,b)=>a-b);
 let A=[xA,yA,xB,yB],s=0;for(let i=0;i<xs.length;i++)for(let j=i+1;j<xs.length;j++)for(let k=0;k<ys.length;k++)for(let m=k+1;m<ys.length;m++){
  const x0=xs[i],x1=xs[j],y0=ys[k],y1=ys[m],a=(x1-x0)*(y1-y0);if(!(a>s)||U.some(([l,t,r,b])=>x0<r&&x1>l&&y0<b&&y1>t))continue;s=a;A=[x0,y0,x1,y1]}
 const[x0,y0,x1,y1]=A;return{x:(x0+x1)/2,y:(y0+y1)/2,l:Math.max(g,Math.min(x1-x0,y1-y0))}},
 HS.encuadre=()=>{const v=[HS.yaw,HS.pitch,HS.zoom,HS.panX,HS.panY],mide=()=>HS.abraza(HS.vistaC({...HS.VT,L:HS.VT.L.filter(F=>!F.gone)}));[HS.yaw,HS.pitch,HS.panX,HS.panY]=[...HS.CAMARAS[HS.VT.cam][1],0,0];
  HS.zoom=1;let a=mide(),z=1;if(!(a?.[2]>0)){[HS.yaw,HS.pitch,HS.zoom,HS.panX,HS.panY]=v;return[1,0,0]}const L=HS.hueco();
  for(let i=0;i<3;i++){z=limitaZoom(z*L.l/2/a[2]);HS.zoom=z;HS.panX=HS.panY=0;a=mide()}
  [HS.yaw,HS.pitch,HS.zoom,HS.panX,HS.panY]=v;return[z,HS.W/2-a[0],HS.H/2-a[1]]};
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
   const { en, d } = HS.ESP, { rp, ro, cam, fov, fovEle, camEle } = HS.VT;
   const { yaw, pitch, zoom, panX, panY, run, run4, a4, giro, centro, vis } = HS;
   return { esp: { en, d }, tc: formas(HS.TC), dc: formas(HS.DC), rp, ro, cam, fov,
     fovEle, camEle, geo: HS.GEOV, vis, meta: false, run, run4, a4, giro, ...centro
       ? { yaw: centro.y0 + centro.dy, pitch: centro.p1, zoom: centro.z1, panX: centro.x1, panY: centro.y1 }
       : { yaw, pitch, zoom, panX, panY } };
 }
 HS.vacia = L => {
   for (const F of L) F.fila?.caja.remove();
   L.length = 0;
 };
 function alza(S, up = null) {
   if (!S || typeof S !== "object" || Array.isArray(S) || typeof (S.t ?? "") !== "string")
     throw new TypeError("Nodo de Canvas inválido");
   const A = Object.assign(HS.nodo(up, !!S.r, S.m), definicion(S),
     { t: S.t ?? "", p: S.p ?? 0, ab: !!S.ab, en: S.en !== false });
   if (A.m === "punto" && !A.def && !HS.llevaLetra(A)) A.t = "";
   if (A.def && A.k === "signo" && A.t === "Signo") A.t = "Semiótica";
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
     fov: indice(S.fov, HS.FOVS, HS.VISTA.fov), camEle: !!S.camEle, fovEle: !!S.fovEle });
   for (let j = 0; j < 3; j++) HS.$("u"+j).classList.toggle("on", j === rp);
   HS.pintaRepresentacion(rp);
   reticula(S.geo !== false);
   visibilidad(Number.isFinite(S.vis) ? S.vis : VIS_DEF);
   HS.ponOr();
   HS.ponCam?.();
   HS.ponFov();
   const dc = Array.isArray(S.dc) && S.dc.length ? S.dc.map(A => alza(A)) : HS.metaformas(HS.METAFORMAS);
   HS.L4.nuevo(dc.map(fila), false);
   HS.L3.nuevo((S.tc ?? []).map(A => fila(alza(A))), false);
   HS.L4.mas();
   HS.L3.mas();
   HS.asienta();
   for (const k of ["yaw", "pitch", "panX", "panY"]) if (Number.isFinite(S[k])) HS[k] = S[k];
   if (Number.isFinite(S.zoom) && S.zoom > 0) HS.zoom = limitaZoom(S.zoom);
   HS.run = S.run === true;
   HS.camara();
   HS.play();
 }
 const cambios = new Set();
 let firma, tab, tema, pendiente, timer, escritura = true;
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
     S = { tab, tema, canvas: plano };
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
     if (cambios.size || tab !== HS.tab || tema !== HS.TEMA) {
       const S = lee();
       if (cambios.has(3) || S.e == null && !S.tc && !S.dc) Object.assign(S, sitios[3]);
       if (cambios.has(4)) S.canvas = sitios[4];
       if (tab !== HS.tab || S.tab == null) S.tab = HS.tab;
       if (S.tab === 4) S.canvas ??= { tc: [], dc: [] };
       if (tema !== HS.TEMA || S.tema == null) S.tema = HS.TEMA;
       S.v = 2;
       localStorage.setItem(clave, JSON.stringify(S));
       cambios.clear();
       tab = HS.tab;
       tema = HS.TEMA;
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
   tema = HS.TEMA;
   for (const tipo of ["click", "input", "change", "keydown", "pointerup", "pointercancel", "wheel", "focusout"])
     addEventListener(tipo, cambio, { signal, capture: true, passive: true });
   addEventListener("pagehide", guarda, { signal });
   signal.addEventListener("abort", guarda, { once: true });
 };

 instalarGeometria(HS);
 HS.UNIDAD=()=>pasoDe(HS.enCero?.()?HS.ESP.d:1)/(Math.min(HS.W,HS.H)*.42);
HS.ctxGEO.UNIDAD=HS.UNIDAD;
 const cajaVis = HS.$("vis"), btnVis = cajaVis?.querySelector("button"), menuVis = cajaVis?.querySelector(".menu");
 const rangoVis = montaRegula(menuVis?.querySelector(".regula"));
 function reticula(visible) {
   HS.GEOV = visible;
   HS.$("geo").classList.toggle("on", visible);
   HS.fundeIcono(HS.$("geo"), "ti ti-cube-3d-sphere" + (visible ? "-off" : ""));
   if (btnVis) {
     HS.apaga(btnVis, menuVis, visible);
     if (visible) HS.rotula(btnVis, "Visibilidad");
   }
   if (rangoVis) rangoVis.disabled = !visible;
 }
 function visibilidad(v) {
   const t = Number.isFinite(v) ? Math.max(0, Math.min(1, v)) : VIS_DEF;
   HS.vis = t;
   if (rangoVis && +rangoVis.value !== t) rangoVis.value = String(t);
 }
 if (btnVis && menuVis) selector(HS, btnVis, menuVis, null);
 HS.tg("geo", () => HS.GEOV, reticula, "Retícula", "Retícula");
 reticula(!!HS.GEOV);
 visibilidad(HS.vis ?? VIS_DEF);
 if (rangoVis) rangoVis.addEventListener("input", () => visibilidad(+rangoVis.value), { signal });
}
