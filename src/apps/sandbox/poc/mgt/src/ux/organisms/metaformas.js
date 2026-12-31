import { FILOSOFICAS } from "../../data/metaformas.js";
import { opcion } from "../atoms/boton.js";
import { selector as armaSelect } from "../molecules/select.js";

export function instalarMetaformas(HS) {
const $ = HS.$;
const selector = (...a) => armaSelect(HS, ...a);
const { arrastra, desplaza } = HS;
 HS.ICO_DIM=['point','line','shape','cube','hexagon-3d'],
 // Las que no llevan el de su dimensión.
 HS.ICO_M={curva:'vector-spline',circulo:'circle',poligono:'polygon',triangulo:'triangle',cuadrado:'square',pentagono:'pentagon',hexagono:'hexagon',
  helice:'wave-sine',sector:'angle',cono:'cone',hipercono:'diabolo',esfera:'sphere',poliedro:'prism',tetraedro:'pyramid',octaedro:'octahedron',dodecaedro:'irregular-polyhedron',icosaedro:'icosahedron',signo:'triangle',
  hiperhelice:'infinity',hiperesfera:'sphere-2',cuaternion:'number-0',
  escalar:'decimal',vector:'arrow-up-right',matriz:'matrix',tensor3:'3d-cube-sphere',tensor4:'stack-3',
  esferaN:'circle-letter-n',cuboN:'square-letter-n'},
 HS.icoM=D=>HS.ICO_M[D.k]||HS.ICO_DIM[D.m]||(D.m==='N'?'hexagon-letter-n':'circle-dotted');
 HS.ficha=(D,apagada)=>opcion(`data-meta="${D.k}"${apagada?' disabled':''}`,HS.nombreDe(D),HS.icoM(D));
 const etiqueta=texto=>`<span class="grupo" role="presentation">${texto}</span>`;
 /** Las filas del menú. Lo que no es de otra, es geométrico. */
 const FILAS=['Espaciales','Geométricas','Tensoriales','Filosóficas'],
  filaDe=D=>HS.sinForma(D)?0:HS.esTensor(D)?2:FILOSOFICAS.has(D.k)?3:1;
 /** Una columna por dimensión, con una galería por fila. */
 const columna=(titulo,d,{va=()=>true,apagada=()=>false})=>{
  const D=HS.DC.filter(F=>!F.gone&&F.tri.m===d).map(F=>F.tri).filter(va);
  const galerias=FILAS.map((_,i)=>`<div class="galeria">${D.filter(D=>filaDe(D)===i).map(D=>HS.ficha(D,apagada(D))).join('')}</div>`);
  return D.length?`<div class="columna">${titulo}${galerias.join('')}</div>`:'';
 };
 HS.galerias=cuales=>[...HS.DIM.keys(),'N'].map(d=>columna(HS.seccion(d),d,cuales)).join('');
 HS.opsM=()=>{
  const cuales={apagada:D=>!HS.T3.cabe(D)};
  return `<div class="columna filas"><span></span>${FILAS.map(etiqueta).join('')}</div>`+HS.galerias(cuales)+columna(etiqueta('Otras'),null,cuales);
 };
const mf=$('mfP');
selector($('mf').firstElementChild,mf,null,()=>{mf.innerHTML=HS.opsM();mf.scrollLeft=0});
/** La ficha que se toca y su definición; las apagadas no cuentan. */
const tocada=e=>{const btn=e.target.closest('[data-meta]:enabled');return{btn,D:btn&&HS.padreDe({he:btn.dataset.meta})}};
mf.onpointerdown=e=>{
 // Si las columnas no caben, el dedo las recorre.
 if(e.pointerType==='touch'&&mf.scrollWidth>mf.clientWidth)return;
 const{btn,D}=tocada(e);
 if(D)arrastra(e,()=>desplaza(btn,null,{meta:D}),()=>btn.click());
};
mf.onclick=e=>{
 const{D}=tocada(e);
 if(!D)return;
 HS.abre(null);
 HS.T3.suelta(D,{x:HS.W/2,y:HS.H/2});
};

}
