import { marca } from "./select.js";
import { montaRegula } from "./regula.js";

export function crearFilaFoco(HS, { rotulo, selector, columnas }) {
 const { arrastra, desplaza } = HS;
return function filaFoco(caja,lista,F,t,mas,mueve){
 const fsim=HS.flota('forma','Significante'),fsig=HS.flota('sig','Significado'),gp=t!==2?'':`<span class="grip" data-tip="Arrastrar para reordenar" aria-label="Reordenar"><i class="ti ti-grip-vertical"></i></span>`;
 caja.innerHTML=(t!==2?'':`<div class="opr"><div class="sel morph" data-tit="Operador"><button data-k="op" data-tip="" aria-haspopup="menu"><span></span><i class="ti ti-chevron-down"></i></button><div class="menu" role="menu">${['≠','=','/'].map(o=>`<button data-o="${o}" role="menuitem"><b>${o}</b>${HS.OPN[o]}</button>`).join('')}</div></div></div>`)+`<div class="item">${gp}<div class="cols"><div class="r">${fsim+HS.bot('ojo','Ocultar')+HS.bot('x','Desenfocar','circle-x')}</div>`
  +`<div class="r at">${(t===1?'':HS.bloque(HS.bot('magm','Magnitud: 1 menos','chevron-left'),HS.bot('mag','Magnitud: quitar o devolver','resize'),HS.campo('magv','Magnitud','decimal'),HS.bot('magp','Magnitud: 1 más','chevron-right')))
   +HS.bloque(HS.bot('izq','Sentido: rotar a la izquierda (una rotación más)','rotate-2'),HS.bot('sen','Sentido: rotar a la izquierda (Mayús: a la derecha)','view-360-arrow'),HS.campo('senv','Sentido (rotaciones)'),HS.bot('der','Sentido: rotar a la derecha (una rotación menos)','rotate-clockwise-2'))
   +HS.bloque(HS.bot('dirm','Dirección: 90° menos','chevron-left'),`<span class="ico" data-k="dico" data-tip="Dirección"><i class="ti ti-angle"></i></span>`,HS.campo('dir','Dirección (grados)','numeric'),HS.bot('dirp','Dirección: 90° más','chevron-right'))}`
  +(t===1?`<div class="regula" data-k="phi" data-orientation="horizontal" data-min="0" data-max="1" data-step="0.001" data-tip="Giro de Forma" aria-label="Giro de Forma"></div>`:'')+`</div>`
  +`<div class="r">${fsig}</div></div></div>`;
 const {ojo,forma:fm,mag,sen,der,izq,op,magm,magp,magv,senv,dirm,dirp,dico,dir,phi,sig}=Object.fromEntries([...caja.querySelectorAll('[data-k]')].map(x=>[x.dataset.k,x]));
 if (phi) montaRegula(phi);
 const row=caja.querySelector('.item'),menu=caja.querySelector('.menu');
 const pinta=()=>{const vale=t===1?!!HS.forma(F.v):F.r>0,ya=x=>document.activeElement===x;
  rotulo(ojo,F.show?'Ocultar':'Mostrar',F.show?'ti ti-eye':'ti ti-eye-off');row.classList.toggle('oculta',!F.show);
  row.style.setProperty('--c',HS.color(F));fm.classList.toggle('ajena',F.v!==''&&!HS.forma(F.v)&&!fm.classList.contains('rep'));
  if(mag){mag.classList.toggle('on',F.r>0);magm.disabled=!(F.r>0);if(!ya(magv))magv.value=HS.num(F.r)}
  if(!ya(senv))senv.value=F.n;for(const x of[der,sen,izq,senv,dirm,dirp,dir])x.disabled=!vale;dico.classList.toggle('off',!vale);
  if(op){const e=F.op!=='/'&&F.eq;op.firstChild.textContent=F.op;for(const c of['si','no','medio'])op.classList.toggle(c,!!e&&e.s===c);
   op.lineas=()=>e?e.t:[HS.OPN[F.op]];if(HS.tipDeGet()===op)HS.muestra(op);marca(menu,'o',F.op)}
  if(phi)phi.disabled=!vale};
 ojo.onclick=()=>{F.show=!F.show;pinta()};
 fm.value=F.v;fm.oninput=()=>{
  const v=fm.value.trim(),ok=v!==''&&(t!==1||!lista.some(G=>G!==F&&!G.gone&&G.v===v));
  if(ok&&v!==F.v){if(F.sig===HS.signif(F.v))sig.value=F.sig=HS.signif(v);F.v=v}
  fm.classList.toggle('rep',!ok);mas()};
 fm.onblur=()=>{fm.value=F.v;fm.classList.remove('rep');pinta()};
 const lee=(x,re,pon,ver)=>{x.oninput=()=>{const t=x.value.replace('°','').replace(',','.').trim(),ok=re.test(t);if(ok){pon(+t);F.h=true;mas()}x.classList.toggle('rep',!ok)};
  x.onblur=()=>{x.value=ver();x.classList.remove('rep')}};
 if(mag){const mide=r=>{HS.medir(F,Math.max(0,Math.round(r*100)/100));F.h=true;mas()};
  mag.onclick=()=>mide(F.r>0?0:F.mk);magm.onclick=()=>mide(F.r-1);magp.onclick=()=>mide(F.r+1);lee(magv,/^(\d+\.?\d*|\.\d+)$/,r=>HS.medir(F,r),()=>HS.num(F.r))}
 const gira=d=>{F.n+=d;F.h=true;mas()};izq.onclick=()=>gira(1);der.onclick=()=>gira(-1);sen.onclick=e=>gira(e.shiftKey?-1:1);lee(senv,/^-?\d+$/,n=>F.n=n,()=>String(F.n));
  const gradua=d=>{HS.dirigir(F,F.th+d);F.h=true;dir.value=HS.grados(F.th);mas()};dirm.onclick=()=>gradua(-90);dirp.onclick=()=>gradua(90);
 lee(dir,/^-?(\d+\.?\d*|\.\d+)$/,th=>HS.dirigir(F,th),()=>HS.grados(F.th));
 if(phi)phi.oninput=()=>F.phi=+phi.value*HS.TAU;
 sig.value=F.sig;sig.oninput=()=>F.sig=sig.value;
 caja.querySelector('[data-k=x]').onclick=()=>{HS.T3.fuera(F);mas()};
 if(op){
  selector(op,menu,({o})=>{F.op=o;mas()});
  row.querySelector('.grip').onpointerdown=e=>arrastra(e,()=>desplaza(row,caja,{col:columnas(lista),hace:(_,j)=>mueve(F,j)}));
 }
 const sigue=()=>{if(document.activeElement!==dir)dir.value=HS.grados(F.th);if(phi)phi.value=((F.phi/HS.TAU)%1+1)%1};
 sigue();return {caja,sigue,fm,pinta};
}
}
