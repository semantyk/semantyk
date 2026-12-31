import { crearGEO } from "../../../../mgt/src/data/letras.js";
import { FORMAS as B, fib } from "../../../../mgt/src/data/formas.ts";
import { TAU, RAD, add, cj, cross, dot, ease, mul, orth, qm, unit } from "../../../../mgt/src/logic/algebra.ts";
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
  });

  Object.assign(HS, {
    crearGEO, B, TAU, RAD, add, cj, cross, dot, ease, mul, orth, qm, unit, fib,
    crearTooltip, crearMorph, fundeIcono,
  });
  instalarDibujo();
  instalarCromo();
  instalarPanel();
  instalarVista();
  HS.restaura();
  HS.VC = null;
  // la fila del panel que se ve de ese nodo: él, o la de afuera si la suya está plegada. El nodo es el de la pieza dibujada, no una copia
  HS.filaDe=A=>{for(let B=A;B;B=B.up){const fc=HS.PONES.get(B)?.[0];if(!fc||!fc.isConnected||!fc.closest('#lista3'))continue;
    const w=fc.closest('[data-w]');if(w&&w.classList.contains('fuera'))continue;if(!(fc.getBoundingClientRect().height>0))continue;return B}return null},
  HS.seVe=A=>{if(!HS.VC||!A)return false;const N=new Set(HS.nodos(A));
   return(HS.gw>0&&HS.VC.S.some(e=>N.has(e.A)&&e.a>0))||HS.VC.D.some(e=>N.has(e.A)&&e.a>0)||HS.VC.P.some(e=>N.has(e.A))||HS.VC.T.some(e=>N.has(e.A)&&e.al>0)};
  const alTramo = (a, b, x, y) => {
    const vx = b.x - a.x, vy = b.y - a.y, n = vx * vx + vy * vy;
    const t = n ? Math.max(0, Math.min(1, ((x - a.x) * vx + (y - a.y) * vy) / n)) : 0;
    return Math.hypot(x - a.x - t * vx, y - a.y - t * vy);
  };
  // Lo que se dibuja en un punto de la pantalla, de lo más chico a lo más grande: puntos, letras, trazos y formas.
  HS.piezasEn = ({ x, y }) => {
    if (!HS.enCero() || !HS.VC) return [];
    const { S, D, P, tramos = [] } = HS.VC, X = x * HS.DPR, Y = y * HS.DPR;
    return [
      ...[...(HS.gw > 0 ? S : []), ...D].filter(e => e.a > 0).map(e => {
        const c = HS.redondo(e);
        return [e.A, c.r ** 2, Math.hypot(x - c.x, y - c.y) <= c.r];
      }),
      ...P.map(({ A, b: [bx, by, w, h] }) => [A, w * h, X >= bx && X <= bx + w && Y >= by && Y <= by + h]),
      ...tramos.map(([A, a, b]) => [A, HS.PT ** 2, alTramo(HS.scr(a), HS.scr(b), x, y) <= HS.PT]),
    ].filter(([A, , dentro]) => A && dentro).sort((a, b) => a[1] - b[1]).map(([A]) => A);
  };
  HS.formaEn = pt => HS.piezasEn(pt).map(HS.filaDe).find(HS.seVe) ?? null;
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
    HS.RELLENOS = [];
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
    const { RETIC, TRAZOS: trazos, MARCAS: marcas, RELLENOS: rellenos } = HS;
    const cam = HS.camaraVista();
    const estilo = getComputedStyle(document.documentElement);
    const [wire, relleno] = ["--borde", "--relleno"].map(color => estilo.getPropertyValue(color).trim());
    if (html !== svg) HS.s.innerHTML = svg = html;
    const reticula = RETIC && { ...RETIC, cam };
    escena.frame({ S: cero ? [] : V.S, A: V.A, trazos, marcas, rellenos, relleno, reticula, wire }, cam);
  }

  instalarGestosEscena(HS);

  const escena = await crearRender(HS.cv);
  if (signal.aborted) return escena.dispose();
  signal.addEventListener("abort", () => escena.dispose());
  let anterior;
  function cuadro(t) {
    const dt = Math.min(.05, (t - (anterior ?? t)) / 1000);
    anterior = t;
    if (HS.run) {
      const [, , sy, sp, sz] = HS.GIROS[HS.giro];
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
    HS.paso(dt);
    dibuja();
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
