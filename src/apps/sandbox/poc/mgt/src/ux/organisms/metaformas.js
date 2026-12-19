import { selector as armaSelect } from "../molecules/select.js";

export function instalarMetaformas(HS) {
const $ = HS.$;
const selector = (...a) => armaSelect(HS, ...a);
const { arrastra, desplaza } = HS;
 HS.ordenM=()=>{let k=0;const G=HS.$('lista4').querySelectorAll(':scope>.grupo'),pon=(D,n)=>{const c=HS.DC.find(F=>F.tri===D).fila.caja;c.style.order=k++;c.style.setProperty('--n',n)};
 HS.DIM.forEach((_,d)=>{const T=HS.arbol(d);G[d].style.order=k++;G[d].hidden=!T.length;for(const[D,h]of T)pon(D,h+1)});
 for(const F of HS.DC)if(!F.gone&&F.tri.m==null)pon(F.tri,0)};
 HS.ICO_DIM=['point','line','shape','cube','hexagon-3d'],
 HS.ICO_M={foco:'point',flujo:'line',faz:'shape',volumen:'cube',hipervolumen:'hexagon-3d',hiperesfera:'sphere',esfera:'circles',
  signo:'triangle',cuaternion:'number-0',punto:'point',curva:'line',superficie:'shape',cubo:'cube',hipercubo:'hexagon-3d'},
 HS.icoM=D=>HS.ICO_M[D.k]||(D.m!=null?HS.ICO_DIM[D.m]:'circle-dotted'),
 HS.renglonM=(D,n='')=>`<button data-meta="${D.k}" role="menuitem"${n}><i class="ti ti-${HS.icoM(D)}"></i>${HS.nombreDe(D)}</button>`,
HS.opsM=()=>{let h='';HS.DIM.forEach((_,d)=>{const T=HS.arbol(d);if(!T.length)return;h+=`${HS.seccion(d)}<div class="sec">`;
  for(const[D,n]of T)h+=HS.renglonM(D,` style="--n:${n}"`);h+='</div>'});
 const U=HS.DC.filter(F=>!F.gone&&F.tri.m==null);if(U.length){h+='<span class="grupo" role="presentation">Otras</span><div class="sec">';for(const F of U)h+=HS.renglonM(F.tri);h+='</div>'}
 return h};
const mf=$('mfP');
selector($('pM'),mf,null,()=>{mf.innerHTML=HS.opsM();mf.scrollTop=0});
mf.onpointerdown=e=>{
 const btn=e.target.closest('[data-meta]'),D=btn&&HS.padreDe({he:btn.dataset.meta});
 if(D)arrastra(e,()=>desplaza(btn,null,{meta:D}),()=>btn.click(),e.pointerType==='touch'?mf:null);
};
mf.onclick=e=>{
 const btn=e.target.closest('[data-meta]'),D=btn&&HS.padreDe({he:btn.dataset.meta});
 if(!D)return;
 HS.abre(null);
 HS.T3.suelta(D,{x:HS.W/2,y:HS.H/2});
};

}
