import { selector as armaSelect, marca } from "../molecules/select.js";

export function instalarEspacio(HS) {
const selector = (...a) => armaSelect(HS, ...a);
 HS.T3=(()=>{const wE=HS.$('espW'),k='esp',esp=HS.$('esp'),lista=HS.$('lista3');
 wE.firstChild.innerHTML=HS.unaForma(k,true,true);
 const e=s=>wE.querySelector(`[data-k="${k}${s}"]`),cc=wE.querySelector(`[data-c="${k}"]`),h=wE.querySelector(`[data-h="${k}"]`),
  sb=e('S'),sm=e('SM'),ag=e('A'),
  vivas=()=>HS.TC.filter(F=>!F.gone),
  pon=()=>{HS.pliega(wE,HS.ESP.en);HS.ponCara(sb,HS.nomEsp(HS.ESP.d),HS.ICO_DIM[HS.ESP.d]);HS.pliega(h,false);lista.hidden=!HS.ESP.en||!vivas().length;HS.pliega(ag.closest('.lat'),HS.ESP.d>0)},
  fuera=F=>{F.gone=true;F.fila?.caja.classList.add('fuera')},
  existe=A=>{
   if(A.r)return A.m<(HS.nombres(A.up.m)?.length??0);
   const D=HS.padreDe({he:A.m});
   return D&&(!HS.sinForma(D)||A.m==='foco'&&HS.escribe(A.up?.m));
  },
  todo=()=>{
   for(const [A,[x,,F]] of HS.PONES){
    if(!x.isConnected||F.gone)HS.PONES.delete(A);
    else if(A.en&&A.m!=null&&!existe(A)){if(A.up)A.en=false;else fuera(F)}
   }
   for(const [,pinta] of HS.PONES.values())pinta();
   pon();
  };
 function dimension(d,en=true){
  if(d!==HS.ESP.d||en!==HS.ESP.en)HS.conFunde(()=>{HS.ponEspYa(d,en);HS.L3.mas();HS.sbPinta()});
 }
 ag.id='mas3';HS.pliega(cc,false);
 // La lista se cierra hacia su botón: tiene que estar ya en su lugar.
 selector(sb,sm,({d})=>HS.deGolpe(esp,()=>dimension(+d,HS.ESP.en)),()=>{sm.innerHTML=HS.opsD();marca(sm,'d',HS.ESP.d)});
 e('X').onclick=()=>{for(const F of vivas())fuera(F);HS.ESP.en=false;HS.L3.mas();HS.sbPinta()};
 const indenta=si=>{
  if(lista.classList.contains('indenta')===si)return;
  HS.deGolpe(lista,()=>{lista.classList.toggle('indenta',si);if(si)lista.scrollLeft=0});
 };
 const cabe=D=>HS.seDibuja(D)&&(HS.sinForma(D)||HS.ESP.en),
  recibe=(A,D)=>!HS.sinForma(D)&&A.en&&(HS.serie(A)?HS.escribe(D.k):A.r?HS.falta(A):HS.hueco(A)>=0),
  bajo=(D,pt)=>{for(const A of HS.piezasEn(pt))for(let B=A;B;B=B.up)if(recibe(B,D))return B;return null},
  en=({x,y})=>!!document.elementFromPoint(x,y)?.closest('#s'),
  apunta=(D,pt)=>{HS.VT.bl=!!pt&&cabe(D);if(HS.VT.bl)HS.VT.bt=bajo(D,pt)},
  suelta=(D,pt)=>{if(!cabe(D))return;if(HS.sinForma(D))return dimension(D.m);
   const B=bajo(D,pt);if(B)return HS.TC.find(F=>!F.gone&&F.tri===HS.raiz(B))?.fila.recibe(B,D);
  const A=HS.hace(null,D.k);HS.puntosDe(A);const F=HS.tri(HS.foco('',0),A);HS.L3.nuevo([F])};
 return{todo,fuera,cabe,en,suelta,apunta,dimension,indenta}})();

}
