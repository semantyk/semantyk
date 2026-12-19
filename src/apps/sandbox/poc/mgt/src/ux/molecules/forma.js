import { boton, flota } from "../atoms/boton.js";
import { marca } from "./select.js";

export function unaForma(k, sin = false, fija = false) {
  const luz = sin ? '<span class="luz" aria-hidden="true"></span>' : "";
  const def = fija ? "" : boton(k + "D", "Deformar", "square-dashed-x");
  return `<div class="forma${sin ? " espacio" : ""}" data-f="${k}"${fija ? "" : ' tabindex="0"'}>${luz}`
    + `<div class="izq"><div class="flanco"><div><div>${boton(k + "X", "Desenfocar", "circle-x")}${def}</div></div></div>`
    + `<div class="plega dos"><div><span class="sel meta morph" data-tit="Metaforma"><button data-k="${k}S" data-tip="Metaforma" aria-label="Metaforma" aria-haspopup="menu"><i class="ti" hidden></i><span></span></button><div class="menu" data-k="${k}SM" role="menu"></div></span></div></div></div>`
    + `<div class="plega dos campo" data-c="${k}"><div><div class="cc"><div class="plega dos"><div><span class="cv">${flota(k)}<span class="sel vals morph" data-tit="Valor"><button data-k="${k}V" data-tip="Elegir su valor" aria-label="Elegir su valor" aria-haspopup="menu"><i class="ti ti-chevron-down"></i></button><div class="menu" data-k="${k}VM" role="menu"></div></span></span></div></div><div class="plega dos"><div><span class="uni"></span></div></div></div></div></div>`
    + `<div class="flanco der"><div><div><span class="lat"><span>${boton(k + "A", "Enfocar", "circle-dot")}</span></span></div></div></div>`
    + `<div class="plega dos hijos fuera" data-h="${k}" inert><div><div class="col"></div></div></div></div>`;
}

export function crearFilaForma(HS, { selector, columnas, enfoca }) {
 const { arrastra, desplaza, reordena, $ } = HS;
return function filaForma(caja,lista,F,mas,mueve){
 const forma=A=>HS.PONES.get(A)?.[0],envoltura=A=>forma(A)?.parentNode.parentNode;
 function agrega(A,m=null){
  const serie=A.def||A.m==='curva',punto=HS.escribe(A.m);
  const foco=punto&&A.h.find(B=>B.m==='foco'),tipo=punto?'foco':A.def?null:serie?'punto':m;
  const B=foco||HS.hace(A,tipo,!serie&&!A.r&&!punto);
  if(serie)B.p=Math.max(-1,...A.h.map(C=>C.p))+1;
  HS.puntosDe(B);
  if(foco)B.en=true;else liga(B);
  mas();enfoca(B.m==null?forma(B).querySelector('.meta>button'):forma(B),B);
 }
 function liga(A){
  const k='n'+A.id,padre=A.up&&forma(A.up),foco=A.m==='foco';
  const w=padre?document.createElement('div'):caja;
  if(padre){w.className='plega dos hija fuera';w.dataset.w=k;padre.querySelector('.col').append(w)}
  w.innerHTML=`<div>${HS.unaForma(k,foco||HS.sinForma(A),foco)}</div>`;
  const fc=w.firstChild.firstChild,q=s=>fc.querySelector(`[data-k="${k}${s}"]`);
  const x=q(''),sb=q('S'),sm=q('SM'),sel=sb.closest('.plega'),cc=fc.querySelector('.campo'),h=fc.querySelector('.hijos'),
     cv=x.closest('.plega'),un=cc.querySelector('.uni'),etiqueta=un.closest('.plega'),ag=q('A'),lat=ag.closest('.lat'),vb=q('V'),vm=q('VM'),
    pon=()=>{
     if(padre){HS.pliega(w,A.en);w.style.order=A.r?A.m??99:A.p}
     if(foco)return;
     const ab=A.ab,letra=HS.llevaLetra(A),ec=A.def||letra,cf=ab&&ec,rn=A.def?'Nombre':HS.nombreDe(A),st=A.def?HS.heredaDe(A):rn;
     const et=A.def?HS.nombreDe(A):!A.r&&HS.PIEZA.has(A.m)&&HS.valor(A)||rn,pide=A.m==null&&!(A.def&&A.t),es=pide||!ec&&et===st;
     HS.deforma(fc,ab);
     const D=!A.r&&!A.def&&HS.padreDe({he:A.m});
     HS.ponCara(sb,st,D?HS.icoM(D):!A.r&&A.m==null&&!A.def?'circle-dotted':null);
     sb.classList.toggle('sin',A.m==null);sb.classList.toggle('pide',!ab&&pide);sb.tabIndex=ab||pide?0:-1;un.textContent=et;
     if(document.activeElement!==x)x.value=A.def||letra?A.t||HS.valor(A):'';x.placeholder=rn;x.setAttribute('aria-label',rn);x.dataset.tip=A.def?'Nombre':'Letra';
     const campoOn=cf||!ab&&!es;vb.parentNode.hidden=!(cf&&letra&&HS.valsDe(A.m));
     HS.pliega(sel,ab||es);HS.pliega(cc,campoOn);HS.pliega(cv,cf);HS.pliega(etiqueta,!ab&&!es);
     HS.pliega(h,ab&&HS.vivos(A).length>0);HS.pliega(lat,ab&&HS.falta(A));
    };
  HS.PONES.set(A,[fc,pon,F]);
  q('X').onclick=()=>{
   if(padre)A.en=false;else HS.T3.fuera(F);
   mas();
   (padre||$('mas3')).focus();
  };
  const conforma=()=>{if(!A.ab&&!foco){A.ab=true;mas()}};
  fc.onpointerdown=e=>{
   const t=e.target,campo=t===x&&t!==document.activeElement;
   if(!campo&&!HS.fondo(fc,t))return;
   arrastra(e,()=>{
    if(A.def)return desplaza(fc,w,{meta:A});
    if(!padre)return desplaza(fc,w,{col:columnas(lista),hace:(_,j)=>mueve(F,j)});
    const col=HS.vivos(A.up).map(B=>[B,envoltura(B)]),prop=A.r?'m':'p';
    return desplaza(fc,w,{col,cambia:true,hace:B=>{[A[prop],B[prop]]=[B[prop],A[prop]];mas()}});
   },campo?()=>x.focus():conforma);
  };
  if(foco){HS.ponCara(sb,'Foco');sb.tabIndex=-1;HS.pliega(cc,false);HS.pliega(lat,false);vb.parentNode.hidden=true;return}
  fc.onclick=e=>{if(!e.detail&&HS.fondo(fc,e.target))conforma()};
  fc.onkeydown=e=>{if((e.key==='Enter'||e.key===' ')&&e.target===fc){e.preventDefault();conforma()}};
  q('D').onclick=()=>{A.ab=false;mas();enfoca(fc)};
  ag.onclick=()=>agrega(A);
  if(!A.def)x.maxLength=1;
  x.oninput=()=>{if(A.def||HS.llevaLetra(A))A.t=x.value;mas()};
  selector(vb,vm,({v})=>{x.value=v;x.oninput()},()=>{vm.innerHTML=HS.opsV(A.m);marca(vm,'v',A.t||HS.valor(A))});
  selector(sb,sm,({he,d,papel,meta})=>{
   if(A.def){
    const P=HS.padreDe({he}),dim=P?P.m:+d;
    if(P!==HS.padreDe(A)||dim!==A.m)reordena($('lista4'),()=>{
     A.he=P&&P.k;for(const G of HS.DC)if(HS.desciende(G.tri,A))G.tri.m=dim;mas()});
   }else if(A.r){
    if(!HS.papel(A.up,+papel))reordena(w.parentNode,()=>{A.m=+papel;mas()});
   }else if(meta!==A.m){
    const N=HS.nombres(meta);
    for(const B of A.h)if(meta==='curva'?B.r||B.m==='foco':!N||!B.r||B.m>=N.length)B.en=false;
    A.m=meta;if(!HS.llevaLetra(A))A.t='';
    HS.focoDe(A);HS.puntosDe(A);
    for(const B of A.h)if(!forma(B))liga(B);
    mas();
   }
  },()=>{
   sm.innerHTML=A.def?HS.opsH(A):A.r?HS.opsR(A.up.m):HS.opsF(HS.limDe(A),A.up?.m==='curva',F.tri.k);
   const P=A.def&&HS.padreDe(A);
   marca(sm,P?'he':A.def?'d':A.r?'papel':'meta',P?P.k:A.m);
   if(A.r)for(const o of sm.querySelectorAll('button'))o.disabled=+o.dataset.papel!==A.m&&!!HS.papel(A.up,+o.dataset.papel);
  });
  A.h.forEach(liga);
 }
 liga(F.tri);
 return {caja,fm:forma(F.tri).querySelector('.meta>button'),
  quita(A){envoltura(A)?.remove();HS.T3.todo()},
  recibe(A,D){for(let B=A;B;B=B.up)B.ab=true;agrega(A,D.k)}};
}
}
