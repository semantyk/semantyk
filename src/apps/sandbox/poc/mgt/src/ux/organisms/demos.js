import { montaRegula } from "../molecules/regula.js";

export function instalarDemos(HS) {
const $ = HS.$;
function montaDemos(){
 HS.MR=[[0,'a','Tamaño',0,180,1,'El radio angular del lazo, desde su centro'],[0,'i','Inclinación',0,180,1,'El centro del lazo: su ángulo desde ∞'],
 [0,'g','Giro',0,360,1,'El centro del lazo: su giro alrededor del eje de 0 e ∞'],[1,'c','Posición',-1.5,1.5,.01,'Dónde corta el anillo el eje de las cargas'],
 [1,'u','Tamaño',0,1,.001,'El radio del anillo, de 0,02 a 20']];
HS.$('mq').innerHTML=[-2,-1,1,2].map(n=>`<button data-n="${n}" data-tip="Carga ${n<0?'−'+-n:n}">${n<0?'−'+-n:n}</button>`).join('');
if(!HS.$('sm').querySelector('[data-dp]'))HS.$('lm').insertAdjacentHTML('beforebegin',HS.MR.map(([d,k,t,a,b,st,tip])=>`<div class="fila" data-dp="${d}"><span class="lec">${t}</span><div class="regula" data-orientation="horizontal" data-m="${k}" data-min="${a}" data-max="${b}" data-step="${st}" data-tip="${tip}" aria-label="${t}"></div><span class="lec" data-mv="${k}"></span></div>`).join(''));
if(!HS.$('sb').querySelector('[data-f]'))HS.$('sb').insertAdjacentHTML('afterbegin',HS.SB.f.map((F,k)=>`<div class="fila"><span class="lec">${'AB'[k]}</span><span class="seg" data-slot="toggle-group">${HS.B.map((b,j)=>`<button data-f="${k}" data-b="${j}" data-tip="${b.g}" data-slot="toggle-group-item">${b.n}</button>`).join('')}</span><div class="regula" data-orientation="horizontal" data-f="${k}" data-min="0" data-max="720" data-step="1" data-tip="Dirección en 4D: la dirección más 180° por cada rotación" aria-label="Dirección en 4D de ${'AB'[k]}"></div><span class="lec" data-v="${k}"></span></div>`).join(''));
 HS.VEREDICTO={si:'iguales',medio:'iguales a medias: el mismo significante, otra dirección en 4D',no:'distintos: otro significante'};
 const cambia=(obj,k,v)=>()=>{obj[k]=v;pintaDemo()};
 for(const j of[0,1,2,3])$('d'+j).onclick=cambia(HS.SB,'d',j);
 for(const j of[0,1])$('mo'+j).onclick=cambia(HS.SB.m,'dp',j);
 for(const j of[0,1])$('s'+j).onclick=cambia(HS.SB,'sg',j);
 $('sx').onclick=()=>HS.SB.to=1-HS.SB.to;
 for(const x of $('mq').children)x.onclick=cambia(HS.SB.m,'n',+x.dataset.n);
 for(const x of $('sb').querySelectorAll('button'))x.onclick=cambia(HS.SB.f[x.dataset.f],'b',+x.dataset.b);
 for(const x of $('dm').querySelectorAll('.regula')){
  const {m,f}=x.dataset,obj=m?HS.SB.m:HS.SB.f[f],k=m||'ph';
  montaRegula(x);x.value=obj[k];x.oninput=()=>{obj[k]=+x.value;pintaDemo()};
 }
}
function pintaDemo(){
  if(!$('mq').childElementCount)montaDemos();
  for(const j of[0,1,2,3])HS.$('d'+j).classList.toggle('on',HS.SB.d===j);HS.$('sa').style.display=HS.SB.d?'none':'';HS.$('sb').style.display=HS.SB.d===1||HS.SB.d===2?'':'none';HS.$('sm').style.display=HS.SB.d===3?'':'none';
  if(!HS.SB.d){
   HS.$('s0').classList.toggle('on',!HS.SB.sg);HS.$('s1').classList.toggle('on',!!HS.SB.sg);HS.$('la').textContent=HS.SB.sg?'ij = k y ji = −k: media vuelta de su fibra':'ab = ba: el cruce no cambia nada';return}
  if(HS.SB.d!==3){
  for(const x of HS.$('sb').querySelectorAll('button'))x.classList.toggle('on',HS.SB.f[x.dataset.f].b===+x.dataset.b);
  for(const x of HS.$('sb').querySelectorAll('[data-v]'))x.textContent=HS.SB.f[x.dataset.v].ph+'°';
  const c=HS.sbCompara();HS.$('lb').textContent=`Arco en S³: ${HS.num(c.ang/HS.RAD)}°, ${HS.VEREDICTO[c.v]}`;return}
  const M=HS.SB.m,m=HS.monopolo(),pc=x=>HS.num(100*x)+' %',gr=a=>HS.grados(a/HS.RAD);HS.$('mo0').classList.toggle('on',!M.dp);HS.$('mo1').classList.toggle('on',!!M.dp);HS.$('mq').style.display=M.dp?'none':'';
  for(const x of HS.$('mq').children)x.classList.toggle('on',+x.dataset.n===M.n);for(const x of HS.$('sm').querySelectorAll('[data-dp]'))x.style.display=+x.dataset.dp===M.dp?'':'none';
  for(const x of HS.$('sm').querySelectorAll('[data-mv]'))x.textContent=x.dataset.mv==='c'?HS.num(M.c):x.dataset.mv==='u'?HS.num(m.r):M[x.dataset.mv]+'°';
  HS.$('lm').textContent=M.dp?`Visto desde +1, el anillo encierra ${pc(m.fm)} de la esfera; desde −1, ${pc(m.fn)}. Corrimiento de la dirección: calculado (Ω₊ − Ω₋)/2 = ${gr(m.cal)}, medido ${gr(m.med)}.`
   :`El lazo encierra ${pc(m.fr)} de la esfera. Corrimiento de la dirección sobre la fibra: calculado n·Ω/2 = ${gr(m.cal)}, medido ${gr(m.med)}.`+(Math.abs(M.n)===1?` En dirección en 4D: ${HS.num(((2*m.med/HS.RAD)%720+720)%720%720)}°.`:'');
}

HS.pintaDemo = pintaDemo;
}
