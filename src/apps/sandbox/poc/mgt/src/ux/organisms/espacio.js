import { selector as armaSelect, marca } from "../molecules/select.js";

export function instalarEspacio(HS) {
const { $, signal } = HS;
const selector = (...a) => armaSelect(HS, ...a);
 HS.T3=(()=>{const wE=HS.$('espW'),k='esp',esp=HS.$('esp'),lista=HS.$('lista3');
 wE.firstChild.innerHTML=HS.unaForma(k,true,true);
 const e=s=>wE.querySelector(`[data-k="${k}${s}"]`),cc=wE.querySelector(`[data-c="${k}"]`),h=wE.querySelector(`[data-h="${k}"]`),
  sb=e('S'),sm=e('SM'),ag=e('A'),
  vivas=()=>HS.TC.filter(F=>!F.gone),
  pon=()=>{HS.pliega(wE,HS.ESP.en);HS.ponCara(sb,HS.nomEsp(HS.ESP.d),HS.ICO_DIM[HS.ESP.d]);HS.pliega(h,false);lista.hidden=!HS.ESP.en||!vivas().length;HS.pliega(ag.closest('.lat'),HS.ESP.d>0)},
  fuera=F=>{F.gone=true;F.fila?.caja.classList.add('fuera')},
  cabeEn=(A,l)=>{
   if(A.r)return A.m<(HS.nombres(A.up.m)?.length??0);
   const D=HS.padreDe({he:A.m});
   return D&&l!=null&&D.m<=l&&(!HS.sinForma(D)||A.m==='foco'&&HS.escribe(A.up?.m));
  },
  todo=()=>{
   for(const [A,[x,,F]] of HS.PONES){
    if(!x.isConnected||F.gone)HS.PONES.delete(A);
    else if(A.en&&!A.def&&A.m!=null&&!cabeEn(A,HS.limDe(F.tri))){if(A.up)A.en=false;else fuera(F)}
   }
   for(const [,pinta] of HS.PONES.values())pinta();
   pon();
  };
 function dimension(d,en=true){
  if(d!==HS.ESP.d||en!==HS.ESP.en)HS.conFunde(()=>{HS.ponEspYa(d,en);HS.L3.mas();HS.sbPinta()});
 }
 ag.id='mas3';HS.pliega(cc,false);
 selector(sb,sm,({d})=>dimension(+d,HS.ESP.en),()=>{sm.innerHTML=HS.opsD();marca(sm,'d',HS.ESP.d)});
 e('X').onclick=()=>{for(const F of vivas())fuera(F);HS.ESP.en=false;HS.L3.mas();HS.sbPinta()};
 HS.pintaRepresentacion=rp=>{
  if(lista.classList.contains('indenta')!==(rp===0)){
   lista.classList.add('ya');
   lista.classList.toggle('indenta',rp===0);
   if(rp===0)lista.scrollLeft=0;
   void lista.offsetWidth;
   lista.classList.remove('ya');
  }
  for(let i=0;i<3;i++){
   $('u'+i).classList.toggle('on',i===rp);
   $('u'+i).setAttribute('aria-pressed',String(i===rp));
  }
 };
 $('reps3').addEventListener('click',()=>HS.pintaRepresentacion(HS.VT.rp),{signal});
 const cabe=D=>D.m!=null&&(HS.sinForma(D)||HS.ESP.en&&(HS.enCanvas()||D.m<=HS.ESP.d)),
  recibe=(A,D)=>!HS.sinForma(D)&&A.en&&D.m<=HS.limDe(A)&&(A.r||HS.escribe(A.m)?HS.falta(A):A.m==='curva'&&HS.escribe(D.k)),
  bajo=(D,{x,y})=>{if(!HS.VC)return null;const R=HS.R0(),X=x*HS.DPR,Y=y*HS.DPR,H=[...[...HS.VC.S,...HS.VC.D].map(e=>{const c=HS.scr(e.C),r=e.r==null?HS.PT:R*e.r;return Math.hypot(x-c.x,y-c.y)<=r&&[e.A,r*r]}),
    ...HS.VC.P.map(({A,b:[bx,by,w,h]})=>X>=bx&&X<=bx+w&&Y>=by&&Y<=by+h&&[A,w*h])].filter(h=>h&&h[0]).sort((a,b)=>a[1]-b[1]);
   for(const[A]of H)for(let B=A;B;B=B.up)if(recibe(B,D))return B;return null},
  en=({x,y})=>!!document.elementFromPoint(x,y)?.closest('#s'),
  apunta=(D,pt)=>{HS.VT.bl=!!pt&&cabe(D);if(HS.VT.bl)HS.VT.bt=bajo(D,pt)},
  suelta=(D,pt)=>{if(!cabe(D))return;if(HS.sinForma(D))return dimension(D.m);
   const B=bajo(D,pt);if(B)return HS.TC.find(F=>!F.gone&&F.tri===HS.raiz(B))?.fila.recibe(B,D);
  const A=HS.hace(null,D.k);if(A.m==='curva')HS.puntosDe(A);const F=HS.tri(HS.foco('',0),A);HS.L3.nuevo([F])};
 return{todo,fuera,en,suelta,apunta,dimension}})();

}
