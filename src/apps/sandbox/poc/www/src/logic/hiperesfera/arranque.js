import { crearGEO } from "../../../../mgt/src/data/letras.js";
import { FORMAS as B } from "../../../../mgt/src/data/formas.ts";
import { TAU, RAD, add, cj, cross, dot, ease, mul, orth, qm, unit } from "../../../../mgt/src/logic/algebra.ts";
import { fib } from "../../../../mgt/src/logic/hopf.ts";
import { raizPx } from "../../../../mgt/src/ux/medidas.js";
import { crearTooltip } from "../../../../mgt/src/ux/tooltip.js";
import { fundeIcono } from "../../../../mgt/src/ux/atoms/icono.js";
import { crearMorph } from "../../../../mgt/src/ux/morph.js";
import { crearRender } from "../../../../mgt/src/logic/render";
import { instalar as instalarDibujo } from "../../../../mgt/src/logic/dibujo.js";
import { instalar as instalarVista } from "../../../../mgt/src/logic/vista.js";
import { instalar as instalarCromo } from "../../../../mgt/src/ux/cromo.js";
import { instalar as instalarPanel } from "../../../../mgt/src/ux/panel.js";
import { dolly } from "../../../../mgt/src/logic/camara.ts";
import { instalarGestosEscena } from "../../../../mgt/src/ux/organisms/escena.js";

export async function arrancarHiperesfera(HS) {
  const { signal } = HS;
  if (signal.aborted) return;
  let raf;
  signal.addEventListener("abort", () => {
    cancelAnimationFrame(raf);
    HS.morph?.limpia?.();
  });

  Object.assign(HS, {
    crearGEO, B, TAU, RAD, add, cj, cross, dot, ease, mul, orth, qm, unit, fib,
    raizPx, crearTooltip, crearMorph, fundeIcono,
  });
  instalarDibujo();
  instalarCromo();
  instalarPanel();
  instalarVista();
  HS.restaura();
  HS.VC = null;
  // la fila del panel que se ve de ese nodo: él, o la de afuera si la suya está plegada. El nodo es el de la pieza dibujada, no una copia
  HS.filaDe=A=>{for(let B=A;B;B=B.up){if(B.def)return null;const fc=HS.PONES.get(B)?.[0];if(!fc||!fc.isConnected||!fc.closest('#lista3'))continue;
    const w=fc.closest('[data-w]');if(w&&w.classList.contains('fuera'))continue;if(!(fc.getBoundingClientRect().height>0))continue;return B}return null},
  HS.seVe=A=>{if(!HS.VC||!A)return false;const N=new Set(HS.nodos(A));
   return(HS.gw>0&&HS.VC.S.some(e=>N.has(e.A)&&e.a>0))||HS.VC.D.some(e=>N.has(e.A)&&e.a>0)||HS.VC.P.some(e=>N.has(e.A))||HS.VC.T.some(e=>N.has(e.A)&&e.al>0)},
  // lo que se dibuja bajo el puntero, de lo más chico: un punto, una letra, una esfera o el trazo de una curva
  HS.formaEn=({x,y})=>{if(!HS.enCero()||!HS.VC)return null;const R=HS.R0(),X=x*HS.DPR,Y=y*HS.DPR,Q=[],
    pon=(A,z)=>{const B=HS.filaDe(A);if(B&&HS.seVe(B))Q.push([B,z])},
    dist=(ax,ay,bx,by,px,py)=>{const vx=bx-ax,vy=by-ay,n=vx*vx+vy*vy,t=n?Math.max(0,Math.min(1,((px-ax)*vx+(py-ay)*vy)/n)):0;return Math.hypot(px-(ax+t*vx),py-(ay+t*vy))};
   if(HS.gw>0)for(const e of HS.VC.S){if(!e.A||!(e.a>0))continue;const c=HS.scr(e.C),r=R*e.r;if(r>0&&Math.hypot(x-c.x,y-c.y)<=r)pon(e.A,r*r)}
   for(const e of HS.VC.D){if(!e.A||!(e.a>0))continue;const c=HS.scr(e.C);if(Math.hypot(x-c.x,y-c.y)<=HS.PT)pon(e.A,HS.PT*HS.PT)}
   for(const e of HS.VC.P){if(!e.A)continue;const[bx,by,w,h]=e.b;if(X>=bx&&X<=bx+w&&Y>=by&&Y<=by+h)pon(e.A,w*h)}
   for (const [curva, inicio, fin] of HS.VC.tramos ?? []) {
     const a = HS.scr(inicio), b = HS.scr(fin);
     if (dist(a.x, a.y, b.x, b.y, x, y) <= HS.PT) pon(curva, HS.PT ** 2);
   }
   Q.sort((a,b)=>a[1]-b[1]);return Q[0]?.[0]||null};
   HS.filaEncima=null;
  HS.ponEncima=A=>{if(HS.filaEncima){HS.filaEncima.classList.remove('encima');HS.filaEncima=null}HS.VT.hv=null;HS.s.style.cursor='';
   if(!A||!HS.seVe(A))return;HS.VT.hv=A;const fc=HS.PONES.get(A)?.[0];if(fc){fc.classList.add('encima');HS.filaEncima=fc}HS.s.style.cursor='pointer'},
  // el click del dibujo: conformar o deformar esa forma, y el panel queda en el mismo estado
  HS.toca=A=>{if(!A||A.m==='foco'||!HS.filaDe(A))return;A.ab=!A.ab;HS.L3.mas()};
  HS.$('lista3').addEventListener('pointerover',e=>{if(!HS.enCero())return;const fc=e.target.closest('.forma');if(!fc)return;
   let A=null;for(const[B,[x]]of HS.PONES)if(x===fc){A=B;break}HS.ponEncima(A&&HS.seVe(A)?HS.filaDe(A):null)}, { signal });
  HS.$('lista3').addEventListener('pointerleave',()=>{if(HS.enCero())HS.ponEncima(null)}, { signal });

  let svg = "";
  function dibuja() {
    HS.TRAZOS = [];
    HS.MARCAS = [];
    HS.RETIC = null;
    const fondo = HS.enFondo(), cero = !fondo && HS.enCero();
    let V, html = "";
    if (fondo) V = HS.VC = { S: [], D: [], P: [], T: [] };
    else if (cero) {
      V = HS.VC = HS.vistaC(HS.VT);
      html = HS.geometria(V);
    } else if (HS.tab === 1) html = HS.drawSpheres(V = HS.vista1());
    else if (HS.tab === 2) html = HS.drawSize(V = HS.vista2(HS.VE));
    else html = HS.drawSandbox(V = HS.vista3());
    const { RETIC, TRAZOS: trazos, MARCAS: marcas } = HS;
    const cam = HS.camaraVista();
    const wire = getComputedStyle(document.documentElement).getPropertyValue("--wire").trim();
    if (html !== svg) HS.s.innerHTML = svg = html;
    const reticula = RETIC && { ...RETIC, cam };
    escena.frame({ S: cero ? [] : V.S, A: V.A, trazos, marcas, reticula, wire }, cam);
  }

  instalarGestosEscena(HS);

  const escena = await crearRender(HS.cv);
  if (escena.canvas && escena.canvas !== HS.cv) {
    HS.cv = escena.canvas;
    HS.size?.();
  }
  if (signal.aborted) return escena.dispose();
  signal.addEventListener("abort", () => escena.dispose());
  let anterior;
  function cuadro(t) {
    const dt = Math.min(.05, (t - (anterior ?? t)) / 1000);
    anterior = t;
    if (HS.run) {
      const g = HS.GIROS?.[HS.giro] ?? HS.GIROS?.[1];
      const sy = g?.[2] ?? (HS.enCero() && HS.ESP.d < 3 ? 1 : -1), sp = g?.[3] ?? 0, sz = g?.[4] ?? 0;
      if (sz) {
        HS.centro = null;
        // Centrípeto/centrífugo = dolly recto; no arrastrar el pan en espiral.
        dolly(HS, Math.exp(sz * dt * .35));
      } else {
        const n = Math.hypot(sy, sp) || 1, v = dt * .15;
        HS.yaw += sy / n * v;
        if (sp) HS.pitch = Math.max(-Math.PI / 2, Math.min(Math.PI / 2, HS.pitch + sp / n * v));
      }
    }
    if (HS.run4) HS.a4 += dt * .12;
    for (const F of HS.I1) {
      if (HS.flow) {
        const giro = 57.6 * dt;
        F.th += giro;
        F.ta += giro;
        F.t0 += giro;
      }
      if (HS.sweep) F.phi += dt * .3;
      if (HS.tab === 1 && (HS.flow || HS.sweep)) F.fila.sigue();
    }
    HS.gw = HS.hacia(HS.gw, HS.GEOV && HS.enCero(), dt);
    HS.centrar(dt);
    HS.paso(dt, t);
    if (!HS.capturando) dibuja();
    if (!HS.ESCENA) {
      HS.ESCENA = escena;
      document.documentElement.dataset.motor = escena.motor;
    }
  }
  // También los fallos de un cuadro posterior llegan al desmontaje de React.
  return new Promise((resolve, reject) => {
    signal.addEventListener("abort", resolve, { once: true });
    raf = requestAnimationFrame(function pinta(t) {
      if (signal.aborted) return;
      try {
        cuadro(t);
        raf = requestAnimationFrame(pinta);
      } catch (error) { reject(error); }
    });
  });
}
