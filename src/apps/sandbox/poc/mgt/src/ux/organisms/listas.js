import { selector as armaSelect } from "../molecules/select.js";
import { crearFilaFoco } from "../molecules/filaFoco.js";
import { crearFilaForma } from "../molecules/forma.js";

export function instalarListas(HS) {
const $ = HS.$;
const selector = (...a) => armaSelect(HS, ...a);
function rotulo(b, t, icono) {
 HS.fundeIcono(b, icono);
 HS.rotula(b, t);
 if (HS.tipDeGet() === b) HS.muestra(b);
}
HS.puntosDe=A=>{if(A.m==='curva'&&!A.h.some(B=>B.en&&B.m==='punto'))
 for(let p=0;p<2;p++)HS.hace(A,'punto').p=p};
const columnas=L=>L.filter(F=>!F.gone).map(F=>[F,F.fila.caja]);
function enfoca(btn,A) {
 btn.focus();
 if(A?.m==null&&A?.en)btn.click();
}
const filaFoco = crearFilaFoco(HS, { rotulo, selector, columnas });
const filaForma = crearFilaForma(HS, { selector, columnas, enfoca });
function lista(id,L,nace=()=>HS.nodo()){
 const el=$('lista'+id),plus=$('mas'+id),formas=id>=3;
 const mas=()=>{
  if(id===4&&($('hM').hidden||$('hM').inert))return;
  const vis=L.filter(F=>!F.gone);
  for(const F of vis)if(!F.fila){
   const c=document.createElement('div');c.className=formas?'plega dos':'caja';
   F.fila=formas?filaForma(c,L,F,mas,mueve):filaFoco(c,L,F,id,mas,mueve);el.append(c);
  }
  if(id===4)HS.ordenM();else vis.forEach((F,i)=>F.fila.caja.style.order=i);
  if(id===2)HS.iguala(L);
  if(formas)HS.T3.todo();
  else for(const F of vis){F.fila.caja.classList.toggle('primera',F===vis[0]);F.fila.pinta()}
  plus.disabled=vis.some(F=>!F.gone&&(formas?F.tri.def?!F.tri.t:F.tri.m==null:F.v===''));
 },
 mueve=(F,i)=>{const vis=L.filter(G=>!G.gone),k=vis.indexOf(F);if(k<0||i===k)return false;const ops=vis.map(G=>G.op),pos=L.map((G,j)=>G.gone?-1:j).filter(j=>j>=0),
  xs=new Map(HS.focos(L).map((o,j)=>[L[j],o.c[0]]));vis.splice(k,1);vis.splice(i,0,F);vis.forEach((G,j)=>{L[pos[j]]=G;G.op=ops[j]});
  for(const G of L)G.mv={x0:xs.get(G),p:0};mas()},
 nuevo=(N,ve=true)=>{
  L.push(...N);if(!ve)return;
  mas();N.at(-1)?.fila?.caja.scrollIntoView({block:'nearest',inline:'nearest'});
 };
 plus.onclick=()=>{
  const F=HS.foco('',0), esp=$('esp');
  if(formas)HS.tri(F,nace());
  if(id===3)esp.classList.add('ya');
  try { nuevo([F]);if(F.fila)enfoca(F.fila.fm,F.tri) }
  finally { if(id===3)esp.classList.remove('ya') }
 };
 return {nuevo,mas,enfoca:plus.onclick};
}

return { lista, rotulo };
}
