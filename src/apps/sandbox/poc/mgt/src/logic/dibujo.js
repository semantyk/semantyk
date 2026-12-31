import * as visual from "../data/visual.ts";
import { camaraDe, f, FOV_DEF, R0, R_BASE, rot, scr, unrot, VISTA_INICIAL } from "./camara.ts";
import { zoomEjes } from "./reticula.ts";
import { circ3, circle, por3 } from "./circulos.ts";
import { arrow, eje, esferasEnCamara, focosEsferas, focosHiperesfera, focosVista,
  glifos, vistaDeFocos, vistaHiperesfera } from "./escena.ts";
import { colorDe, foco, signif } from "./foco.ts";
import { formaDe, fp, rot4, sphere, st } from "./hopf.ts";
import { HS as montaje } from "./vivo.js";

import { instalarCapas } from "./capas.js";
import { instalarCero } from "./cero.js";
import { instalarDemosDibujo } from "./demosDibujo.js";

export function instalar(HS = montaje) {
 const { signal } = HS;
 if (signal?.aborted) return;
 Object.assign(HS, visual, {
   f, fp, arrow, eje, glifos, foco, signif, forma: formaDe,
   color: F => colorDe(F, HS.SINF),
   I1: focosHiperesfera(), FC: focosEsferas(), TC: [], DC: [],
   ...VISTA_INICIAL,
   run: true, run4: true, flow: true, sweep: true, tab: 3,
   rot4: x => rot4(x, HS.a4), st: x => st(x, HS.a4), sphere: n => sphere(n, HS.a4),
   circle: (u, v) => circle(u, v, HS.a4, HS),
   por3: (a, b, c) => por3(a, b, c, HS),
   circ3: (c, u, v, r) => circ3(c, u, v, r, HS),
 });
 // Del tema en pantalla: se leen al dibujar.
 const tinte = nombre => getComputedStyle(document.documentElement).getPropertyValue(nombre);
 Object.defineProperties(HS, { TXT: { get: () => tinte('--text') }, SINF: { get: () => tinte('--muted') } });
 HS.cerca=(x,m)=>{const r=(x%m+m)%m;return Math.min(r,m-r)<1e-9};

 HS.s=document.getElementById('s'),HS.cv=document.getElementById('cv');
 HS.ESCENA=null,HS.TRAZOS=[],HS.MARCAS=[],HS.RELLENOS=[],HS.RETIC=null;
 HS.enCanvas=()=>HS.tab===4;
 HS.zoomEjes=()=>zoomEjes(HS.enCero?.()?HS.ESP.d:3, HS.zoom);
 HS.camaraVista=()=>camaraDe(HS);
 HS.rot = v => rot(HS.camaraVista(), HS.zoomEjes().map((z, i) => v[i]*z));
 HS.unrot = v => HS.zoomEjes().map((z, i) => unrot(HS.camaraVista(), v)[i]/z);
 HS.R0=()=>R0(HS.camaraVista());
 HS.distancia4=()=>Math.max(HS.W,HS.H)/R_BASE(HS);
 HS.scr=r=>scr(HS.camaraVista(), r);
 HS.size = () => {
   if (signal?.aborted) return;
   HS.W = HS.cv.clientWidth || innerWidth;
   HS.H = HS.cv.clientHeight || innerHeight;
   HS.DPR = devicePixelRatio || 1;
   HS.s.setAttribute('viewBox', `0 0 ${HS.W} ${HS.H}`);
   HS.cv.style.width = HS.cv.style.height = '';
   if (!HS.ESCENA) return;
   HS.ESCENA.resize(HS.camaraVista());
 };
 HS.size();
 addEventListener('resize', HS.size, { signal });
 const observer = new ResizeObserver(HS.size);
 observer.observe(HS.cv);
 signal?.addEventListener('abort', () => observer.disconnect(), { once: true });
 instalarCapas(HS);
 HS.VISTA={ro:4,cam:0,fov:FOV_DEF},HS.VE={L:HS.FC,cuatro:true,md:1,rp:0,rw:[1,0,0]},HS.VT={L:HS.TC,rp:0,rw:[1,0,0],...HS.VISTA,ow:[0,0,0,0,1,0],bl:false,bt:null,bw:0,hv:null},
 HS.ESP={en:false,d:4,d0:4,dp:1,eq:0},
 HS.ponEsp=(d,en)=>{if(en&&HS.ESP.en&&d!==HS.ESP.d){HS.ESP.d0=HS.ESP.d;HS.ESP.dp=0}else{HS.ESP.d0=d;HS.ESP.dp=1}HS.ESP.d=d;HS.ESP.en=!!en};
 HS.dirigir=(F,th)=>{F.t0=F.ta;F.th=th;F.tp=0},HS.medir=(F,r)=>{F.m0=F.m;F.r=r;F.mp=0;if(r>0)F.mk=r};
 HS.foco0=(C,col,a,occ)=>{const q=HS.scr(C),oc=occ(C),k=oc*a;if(k>0)HS.MARCAS.push({x:q.x,y:q.y,r:HS.RF,col,op:k,fill:true});return{pb:'',pf:''}};

 HS.TMAX=2,HS.RV=1-HS.DIS/HS.TMAX;
HS.rota=function rota(F,dt){if(F.n!==F.nt){F.nt=F.n;F.q0=F.q;F.tq=0}if(F.q===F.n)return;
 const s=Math.sign(F.n-F.q0),D=Math.abs(F.n-F.q0),c=s>0?Math.ceil(F.q0)-F.q0:F.q0-Math.floor(F.q0),f=Math.min(D,c||1),x=(F.tq+=dt)/HS.DIS;
 let u=x;if(x>f){const y=(x-f)*(1-HS.RV)/HS.RV,k=y<1?Math.floor(Math.log(1-y)/Math.log(HS.RV)):Infinity;
  u=k===Infinity?D:f+k+Math.min(1,Math.max(0,(y-1+HS.RV**k)/((1-HS.RV)*HS.RV**k)))}
 F.q=u>=D?F.n:F.q0+s*u}
 const enCamara = vista => ({ ...vista, S: esferasEnCamara(vista.S, HS) });
 HS.vista1 = () => enCamara(vistaHiperesfera(HS.I1, HS));
HS.drawSpheres=function drawSpheres({S,A,C}){
 const occ = HS.oclusion(S, A);
 const L=[],P=[];let T='';
 for(const{F,b,a,K,t0}of C){L.push({z:K.C[1],c:b.c,w:HS.WN,a,...HS.pieces(K,occ)});P.push(HS.marks(b,t0,occ,a),HS.foco0(HS.rot(K.c),b.c,a,occ));
  const qc=HS.rot(HS.st(HS.fib(b.o,F.phi))),qs=HS.scr(qc),oc=occ(qc),k=oc*a;if(k>0)HS.MARCAS.push({x:qs.x,y:qs.y,r:HS.RD,col:b.c,op:k,fill:false,w:HS.WF});
  T+=HS.label(K.p0.x,K.p0.y,b.n,b.c,a)}
 return HS.layers(L,P,T)}

 const enVista = L => focosVista(L, L.some(F => F.tri) ? HS.UNIDAD() : 0, HS.SINF);
 /** Cambia los lugares de unas piezas; van del de antes al nuevo. */
 HS.recoloca = (L, cambia) => {
   const antes = new Map(enVista(L).map(o => [o.F, o.c[0]]));
   cambia();
   for (const F of L) F.mv = { x0: antes.get(F), p: 0 };
 };
 HS.focos = L => {
   const cambian = L.filter(F => F.tri).flatMap(F => {
     const n = HS.ancho(F) ?? F.ancho;
     F.ancho ??= n;
     return F.ancho === n ? [] : [[F, n]];
   });
   if (cambian.length) HS.recoloca(L, () => { for (const [F, n] of cambian) F.ancho = n; });
   return enVista(L);
 };
 HS.vista2 = ({ L, rw, md }) => enCamara(vistaDeFocos(HS.focos(L), rw, md));
HS.circulo4=function circulo4(o,a,occ,L,P){const K=HS.direcciones(o);L.push({z:K.C[1],c:o.col,w:HS.WN,a,...HS.pieces(K,occ)});
 if(o.t0!=null)P.push(HS.dots({c:o.col},[0,.25,.5,.75].map((g,j)=>({cam:K.cam(o.t0+HS.TAU*g),main:j<2,lab:j%2?HS.MENOS:HS.MAS})),occ,a));
 for(const[t,al]of[[o.tq,1],[o.tq+Math.PI,HS.BACK]])P.push(HS.anillo(K.cam(t),o.col,al*a,occ))}
HS.flecha=function flecha(o,a,M,occ,L,P){if(M>0)HS.circulo4(o,a*M,occ,L,P);
 if(M<1)P.push(HS.dots({c:o.col},[{cam:HS.rot(HS.add(o.c,o.n,o.R)),main:true,lab:HS.MAS},{cam:HS.rot(HS.add(o.c,o.n,-o.R)),main:true,lab:HS.MENOS}],occ,a*(1-M)))}
 HS.nombre=(o,a)=>{const p=HS.scr(HS.rot(o.c)),g=o.F.sig.trim();return HS.txt(p.x,p.y,o.lab,HS.FT,o.col,a)+(g?HS.txt(p.x,p.y+HS.FT,g,HS.FG,o.col,a):'')};
HS.drawSize=function drawSize({fo,M,w0,w1,w2,S,A}){const occ=HS.oclusion(S,A),L=[],P=[];let lab='';
 for(const o of fo){const b={c:o.col};
  if(o.R>0&&o.op>0&&w0>0)HS.flecha(o,o.op*w0,M,occ,L,P);
  for(const g of HS.glifos(o,w1,w2)){const q=HS.scr(HS.rot(g.c)),F=o.F;
   if(g.k==='mag')lab+=HS.txt(q.x,q.y,HS.num(F.r),HS.FG,o.col,g.a);
   else if(g.k==='sen'){const im=F.n%2!==0;P.push(HS.dots(b,[{cam:HS.rot(HS.add(g.c,[0,0,g.r])),main:!im,lab:HS.MAS},{cam:HS.rot(HS.add(g.c,[0,0,-g.r])),main:im,lab:HS.MENOS}],occ,g.a));
    lab+=HS.txt(q.x,q.y,String(F.n),HS.FG,o.col,g.a)}
   else{const K=HS.circ3(g.c,[0,0,1],[-1,0,0],g.r);L.push({z:K.C[1],c:o.col,w:HS.WN,a:g.a,...HS.pieces(K,occ)});P.push(HS.anillo(K.cam(F.ta*HS.RAD),o.col,g.a,occ));
    lab+=HS.txt(q.x,q.y,HS.grados(F.th),HS.FG,o.col,g.a)}}
  if(o.opl>0){P.push(HS.foco0(HS.rot(o.c),o.col,o.opl,occ));lab+=HS.nombre(o,o.opl)}}
 return HS.layers(L,P,lab)}
 instalarCero(HS);
 instalarDemosDibujo(HS);
}
