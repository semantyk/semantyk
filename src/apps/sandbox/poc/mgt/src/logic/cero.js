import {
  METAFORMAS as METAFORMAS_DATA,
  SIN as SIN_DATA,
  TENSORES,
  PRUEBA as PRUEBA_DATA,
  PIEZA as PIEZA_DATA,
  SERIE,
  CHICAS as CHICAS_DATA,
} from "../data/metaformas.js";

export function instalarCero(HS) {
 HS.qgiro=(t,n)=>[Math.cos(t/2),...HS.mul(n,Math.sin(t/2))],HS.qrot=(q,v)=>HS.qm(HS.qm(q,[0,...v]),HS.cj(q)).slice(1),
 HS.qpot=(q,s)=>{if(q[0]<0)q=HS.mul(q,-1);const n=Math.hypot(q[1],q[2],q[3]);if(n<1e-12)return[1,0,0,0];const t=2*Math.atan2(n,q[0])*s;return[Math.cos(t/2),...HS.mul(q.slice(1),Math.sin(t/2)/n)]},
 HS.METAFORMAS=METAFORMAS_DATA,
 HS.SIN=SIN_DATA,HS.sinForma=D=>!!D&&!!D.def&&HS.SIN.has(D.k),HS.esTensor=D=>TENSORES.has(D.k),
 // Todavía no: los tensores, las de N dimensiones y las que no tienen dimensión.
 HS.seDibuja=D=>Number.isInteger(D.m)&&!HS.esTensor(D),
 HS.PRUEBA=Object.fromEntries(Object.entries(PRUEBA_DATA).map(([k,v])=>[k,{...v}])),
 HS.PIEZA=PIEZA_DATA,HS.serie=A=>!!A&&SERIE.has(A.m),HS.CHICAS=CHICAS_DATA,
 HS.meta=(m,ya=new Set)=>{const D=HS.DC.find(F=>!F.gone&&F.tri.k===m)?.tri;if(!D)return null;const N=[],V=[],sub=new Set(ya).add(m);
  for(const B of HS.letrasDe(D)){if(B.m==null||sub.has(B.m))continue;if(HS.PIEZA.has(B.m))(HS.PIEZA.has(m)?V:N).push(HS.valor(B));else N.push(...HS.meta(B.m,sub)?.[3]||[])}
  const vs=V.filter(v=>v);return[m,D.t,D.m,N.length?N:null,HS.CHICAS[m]||[],vs.length?vs.map(v=>[v,HS.signif(v)]):null]},
 HS.nombres=m=>m?HS.meta(m)?.[3]??null:null,
 HS.padreDe=D=>D.he&&HS.DC.find(F=>!F.gone&&F.tri.k===D.he)?.tri||null,
 HS.chicas=m=>HS.meta(m)?.[4]||[],HS.valores=m=>m?HS.meta(m)?.[5]??null:null,
 HS.escribe=m=>m==='punto',
 HS.deMeta=A=>{for(;A;A=A.up)if(A.def)return true;return false},
 HS.llevaLetra=A=>A.m==='punto'&&(HS.deMeta(A)||!!A.up?.r&&A.up.m===2&&A.up.up?.m==='signo'),
 HS.nodo=(()=>{let id=0;return(up,r=false,m=null)=>({id:++id,r,m,t:'',p:0,h:[],ab:false,uq:0,u:0,en:true,pq:1,q:0,e:0,dm:null,dt:'',dp:0,up})})(),
 HS.vivos=A=>A.h.filter(B=>B.en),
 HS.papel=(A,j)=>A.h.find(R=>R.m===j),
 HS.ultimo=A=>HS.vivos(A).filter(R=>R.m!=null).sort((a,b)=>b.m-a.m)[0],
 HS.letrasDe=A=>HS.vivos(A).sort((a,b)=>a.p-b.p),
 HS.falta=A=>A.def?A.m!=null:A.r?A.m!=null&&!HS.vivos(A).length:HS.escribe(A.m)?!HS.vivos(A).some(B=>B.m==='foco'):HS.serie(A)||HS.vivos(A).length<(HS.nombres(A.m)||[]).length,
 HS.valor=A=>A.def?'':A.r?(A.h[0]&&A.h[0].en?HS.valor(A.h[0]):''):HS.escribe(A.m)?(HS.llevaLetra(A)?A.t:'')||(()=>{const F=HS.vivos(A).find(B=>B.m!=='foco');return F?HS.valor(F):''})():HS.serie(A)?HS.letrasDe(A).map(HS.valor).join(''):A.m==='esfera'?'Esfera':HS.ultimo(A)?HS.valor(HS.ultimo(A)):'',
 HS.dibuja=A=>A.def||A.m==='foco'?false:A.r?A.m===0||A.m!=null&&HS.vivos(A).some(HS.dibuja):HS.escribe(A.m)?HS.letraDe(A)!==''||!HS.vivos(A).some(B=>B.m!=='foco'):HS.serie(A)?HS.vivos(A).some(HS.dibuja):A.m!=null,
 /** El primer papel libre de una forma; -1 si no tiene. */
 HS.hueco=A=>(!A.r&&HS.nombres(A.m)||[]).findIndex((_,j)=>!HS.vivos(A).some(R=>R.m===j&&HS.vivos(R).length)),
 HS.letraDe=A=>HS.escribe(A.m)?HS.valor(A).trim():'',HS.visto=A=>A.dm===A.m&&A.dt===HS.letraDe(A),HS.enLugar=A=>A.r||A.dp===A.p,
 HS.lugares=(A,esta)=>HS.nombres(A.dm).map((_,j)=>{const R=A.h.find(R=>R.dm===j);if(!R||!esta(R))return null;const B=R.h[0];return B&&B.dm&&esta(B)?B:j?null:R}),
 HS.nodos=A=>[A,...A.h.flatMap(HS.nodos)],
 HS.clave = (A, esta, abre, nodos = HS.nodos(A)) =>
   JSON.stringify(nodos.map(B => [B.r, B.dm, B.dt, B.dp, esta(B), abre(B), B.h.length])),
 HS.tri=(F,T)=>{Object.defineProperty(F,'v',{get:()=>HS.valor(T)});F.tri=T;return F},
 HS.ya=A=>{for(const B of HS.nodos(A))Object.assign(B,{q:1,e:1,uq:+B.ab,u:+B.ab,dm:B.m,dt:HS.letraDe(B),dp:B.p});return A},
 HS.focoDe=A=>{if(A.m==='punto'&&!A.h.some(B=>B.en&&B.m==='foco'))HS.hace(A,'foco')},
 HS.hace=(up,m,r=false)=>{const A=HS.nodo(up,r,m);if(up)up.h.push(A);if(m==='punto')HS.focoDe(A);return A},
 HS.letra=(up,t,p=0)=>Object.assign(HS.hace(up,'punto'),{t,p}),HS.papeles=A=>[0,1,2].map(j=>HS.hace(A,j,true)),
 HS.signoLetra=(up,t)=>{const Z=HS.hace(up,'signo');HS.letra(HS.papeles(Z)[2],t);return Z},
 HS.signo=()=>{const T=HS.hace(null,'signo'),[,S,Y]=HS.papeles(T),X=HS.hace(S,'curva');
  [...'Cero'].forEach((c,p)=>HS.signoLetra(Object.assign(HS.hace(X,'punto'),{p}),c));HS.signoLetra(Y,'0');return HS.ya(T)};
 for (const P of Object.values(HS.PRUEBA)) {
   if (P.F === "signo") P.F = () => [HS.signo()];
   else if (typeof P.F !== "function") delete P.F;
 }
 HS.metaformas=I=>I.map(([k,t,m,N,he=null])=>{const D=Object.assign(HS.nodo(null,false,m??(he&&I.find(J=>J[0]===he)[2])),{def:true,k,t,he});
  (N||[]).forEach((n,j)=>{const X=Object.assign(HS.hace(D,'curva'),{p:j});[...n].forEach((c,p)=>HS.letra(X,c,p))});
  return D});
 const { PIEZA, nombres, lugares, chicas } = HS;
 HS.ctxGEO = { PIEZA, nombres, lugares, chicas };
 HS.GEO = HS.crearGEO(HS.ctxGEO);
 HS.CHICO=1e-9,HS.NADA=[0,1,2].map(()=>({E:[],C:[]})),
 HS.capa=(F,k)=>{const T=F.tri;if(!(T.e>HS.CHICO))return HS.NADA;
  const unidad = HS.ctxGEO.UNIDAD?.();
  if (!F.lay || F.lay.unidad !== unidad) F.lay = { unidad };
  const nodos = HS.nodos(T), cambios = new Set();
  for (const B of nodos) if (B !== T && B.e > HS.CHICO && B.e < 1) cambios.add(B.e);
  for (const B of nodos) if (B.u > 0 && B.u < 1) cambios.add(B.u);
  const G = [...cambios], orientacion = HS.GEO.ORIENTA[k][1], P = [];
  const anterior = F.lay[k], actual = new Map();
  for (let b = 0; b < 1 << G.length; b++) {
    const activo = i => (b >> i & 1) === 1;
    const esta = B => B === T || (B.e > HS.CHICO && (B.e >= 1 || activo(G.indexOf(B.e))));
    const abre = B => B.u === 1 || (B.u > 0 && B.u < 1 && activo(G.indexOf(B.u)));
    const clave = HS.clave(T, esta, abre, nodos);
    const capa = anterior?.get(clave) ?? HS.GEO.forma3(T, orientacion, esta, abre);
    actual.set(clave, capa);
    P.push([G.reduce((peso, g, i) => peso * (activo(i) ? g : 1-g), 1), capa]);
  }
  F.lay[k] = actual;
  const L=P.at(-1)[1],t=T.e,v=k=>{const base=new Map(),pe=new Map(),pc=new Map(),suma=(m,n,q,o)=>{const u=m.get(n)||m.set(n,{w:0}).get(n);u.w+=q;for(const g in o)u[g]=(u[g]||0)+q*o[g]};
   for(const[q,l]of P){for(const e of l[k].E){base.set(e.A,e);suma(pe,e.A,q,{x:e.x,y:e.y,z:e.z,lx:e.lx,ly:e.ly,s:e.s,a:e.al})}for(const[x,y,r,a,n,z]of l[k].C)suma(pc,n,q,{x,y,z,r,a})}
   return{box:L[k].box,E:[...base.values()].map(e=>{const u=pe.get(e.A);return{...e,x:t*u.x/u.w,y:t*u.y/u.w,z:t*u.z/u.w,lx:t*u.lx/u.w,ly:t*u.ly/u.w,s:t*u.s,al:t*u.a}}),
    C:[...pc].map(([n,u])=>[t*u.x/u.w,t*u.y/u.w,t*u.r/u.w,t*u.a,n,t*u.z/u.w])}};
  return P.length===1&&t===1?L:[v(0),v(1),v(2)]};
/** Cuántas unidades mide a lo ancho. Si aún no se dibuja, null. */
HS.ancho=F=>{const{box}=HS.capa(F,HS.VT.ro)[HS.VT.rp];
 return box?2*Math.max(-box[0],box[2])/HS.U_GEO:null};
HS.vistaC=function vistaC(V){const w=V.rw.map(HS.ease),k=w[0]+w[1]+w[2],wn=w.map(x=>x/k),
  q=HS.qpot(HS.qm(HS.qgiro(-HS.yaw,[0,0,1]),HS.qgiro(-HS.pitch,[1,0,0])),wn[2]),U=HS.qrot(q,[1,0,0]),Z=HS.qrot(q,[0,0,1]),N=HS.qrot(q,[0,-1,0]),T=[],S=[],D=[];
  HS.wo=V.ow.map(HS.ease),HS.ko=HS.wo.reduce((a,x)=>a+x,0),HS.R=HS.wo.flatMap((x,j)=>x>0?[[j,x/HS.ko]]:[]);
 for(const o of HS.focos(V.L)){const F=o.F,Lo=HS.R.map(([j,u])=>[HS.capa(F,j),u]),L=Lo[0][0],
   kf=HS.UNIDAD()/HS.U_GEO,k=o.k*kf,
   lugar=(x,y,z)=>HS.add(HS.add(o.c,HS.mul(N,k*z)),HS.add(HS.mul(U,k*x),Z,k*y));
  const proyecta = p => HS.proyecta(p) ?? HS.rot(HS.sombra(p));
  L[0].E.forEach((e,i)=>{const m=g=>Lo.reduce((a,[l,u])=>a+u*l.reduce((b,v,j)=>b+wn[j]*v.E[i][g],0),0),x=m('x'),y=m('y'),z=m('z'),sz=m('s'),al=m('al');
   const mundo=lugar(x,y,z),C=proyecta(mundo);
   if(e.k==='bola')S.push({C,mundo,r:k*sz,a:o.op*al,A:e.A});else if(e.k==='punto')D.push({C,mundo,a:o.opl*al,A:e.A});else T.push({o,t:e.t,C,P:proyecta(lugar(x+m('lx'),y+m('ly'),z)),sc:k*sz/HS.GEO.UPM,al,A:e.A})});
  for(let j=0;j<3;j++)if(wn[j]>0)L[j].C.forEach((_,i)=>{const m=g=>Lo.reduce((a,[l,u])=>a+u*l[j].C[i][g],0),mundo=lugar(m(0),m(1),m(5));S.push({C:proyecta(mundo),mundo,r:k*m(2),a:o.op*m(3)*wn[j],A:L[j].C[i][4]})})}
 const Vc={T,S:S.filter(x=>x.a>0),D:D.filter(x=>x.a>0),A:[]};Vc.P=HS.placas(Vc);return Vc}
 HS.placas=({T})=>{const R=HS.R0(),Wd=HS.cv.width,Hd=HS.cv.height;
 return T.flatMap(({o,t,C,sc,al,A})=>{const a=o.opl*al,L=HS.GEO.letras(t);if(!(a>0)||!L.box)return[];const p=HS.scr(C),k=R*sc*HS.DPR,[cx,cy]=HS.GEO.centro(t),
  m=[k,0,0,-k,p.x*HS.DPR-k*cx,p.y*HS.DPR+k*cy],[x0,y0,x1,y1]=L.box,bx=Math.max(0,Math.floor(k*x0+m[4]-3)),by=Math.max(0,Math.floor(m[5]-k*y1-3)),
  ex=Math.min(Wd,Math.ceil(k*x1+m[4]+3)),ey=Math.min(Hd,Math.ceil(m[5]-k*y0+3));
  return ex>bx&&ey>by?[{t,col:HS.TXT,a,m,b:[bx,by,ex-bx,ey-by],z:.5+.5*C[1]/(1+Math.abs(C[1])),A}]:[]})};
}
