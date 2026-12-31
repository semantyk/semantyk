import { buttonClass } from "@semantyk/ux/components/atoms/Button/Button";
import { FOV_DEF, FOV_MAX, VIS_DEF } from "../../../../mgt/src/logic/camara";
import { opcion } from "../../../../mgt/src/ux/atoms/boton.js";
import { botonIcono, botonMenu, grupo } from "../../../../mgt/src/ux/molecules/grupo.js";
import { regula } from "../../../../mgt/src/ux/molecules/regula.js";

const PRUEBAS = [
  [8, "Fondo", "background"],
  [3, "Foco", "point"],
  [4, "Flujo", "line"],
  [5, "Faz", "shape"],
  [6, "Volumen", "cube"],
  [7, "Hipervolumen", "hexagon-3d"],
  [1, "Cero Semiótico", "triangle", true],
  [2, "Cuaternión Cero", "number-0", true],
  [0, "Demostraciones", "flask", true],
].map(([e, nombre, icono, oculta]) =>
  opcion(`data-e="${e}"${oculta ? " hidden" : ""}`, nombre, icono)).join("");

const FLUJO = `<button id="f" class="${buttonClass()}" data-tip="Detener flujo" aria-label="Detener flujo"><i class="ti ti-ripple"></i><span>Detener flujo</span></button>`;

const TABS = grupo("tabs", [
  botonIcono("t1", "Hiperesfera", "sphere", { hidden: true }),
  botonIcono("t2", "Esferas", "circles", { hidden: true }),
  botonIcono("t4", "Canvas", "artboard"),
  botonIcono("t3", "Sandbox", "flask"),
]);

const REPS2 = grupo("reps2", [
  botonIcono("r0", "Flecha: su largo es la magnitud, su punta el sentido y su ángulo la dirección", "arrow-up-right"),
  botonIcono("r1", "Anidadas: tres esferas dentro de la del foco, una por atributo", "circle-dot"),
  botonIcono("r2", "Separadas: una esfera por atributo, juntas por donde se tocan", "circles-relation"),
], { clase: "reps" });

const FORMAS = grupo("formas", [
  botonMenu("rp", "Representación", ""),
  botonIcono("g", "Giro", "rotate-3d"),
  botonMenu("or", "Disposición", ""),
  botonIcono("b", "Giro", "radar"),
], { clase: "bajo", vertical: true });

const ESCENA = grupo("abajo", [
  botonIcono("geo", "Retícula", "cube-3d-sphere-off"),
  botonMenu("p", "Giro", "arrow-right"),
  botonIcono("run", "Pausa", "player-pause"),
], { vertical: true });

const CAMARA = grupo("camara", [
  botonMenu("fov", "Orientación", "square"),
  botonMenu("persp", "FOV", "photo-sensor-3", { contenido: regula({ nombre: "FOV", max: FOV_MAX, valor: FOV_DEF, vertical: true }) }),
  botonMenu("vis", "Visibilidad", "sunset-2", { contenido: regula({ nombre: "Visibilidad", max: 1, valor: VIS_DEF, vertical: true }) }),
  botonIcono("c", "Centrar", "current-location"),
], { vertical: true });

export const HIPERESFERA_MARKUP = `
<div id="ui">
 <div id="top">
  ${grupo("bar", [FLUJO])}
  ${TABS}
  ${botonMenu("ex", "Pruebas", "", { menu: "exP", contenido: PRUEBAS })}
  ${botonMenu("mf", "Formas", "circle-dotted", { menu: "mfP" })}
  ${REPS2}
 </div>
 <div id="ctl1" class="panel lado"><div id="lista1" class="lista"></div><div class="fila mas"><button id="mas1" class="ic" data-tip="Agregar un foco" aria-label="Agregar un foco"><i class="ti ti-plus"></i></button></div></div>
 <div id="ctl2" class="panel lado"><div id="lista2" class="lista"></div><div class="fila mas"><span id="modo" class="seg"><button id="m4" data-tip="4D: el zoom de su esfera en la hiperesfera">4D</button><button id="m3" data-tip="3D: polos opuestos">3D</button></span><button id="mas2" class="ic" data-tip="Agregar un foco" aria-label="Agregar un foco"><i class="ti ti-plus"></i></button></div></div>
 <div id="ctl3" class="panel lado">
  <div id="dm" class="col"><span class="seg"><button id="d0">Conmutación</button><button id="d1">= y ≠</button><button id="d2">Cadena</button><button id="d3">Monopolo</button></span>
  <div id="sa" class="col"><div class="fila"><span class="seg"><button id="s0" data-tip="El producto no depende del orden: ab = ba">Conmuta</button><button id="s1" data-tip="Cambiar el orden cambia el signo: ij = −ji">Con signo</button></span><button id="sx"><i class="ti ti-arrows-exchange"></i><span>Intercambiar</span></button></div><p id="la" class="lec"></p></div>
  <div id="sb" class="col"><p id="lb" class="lec"></p></div>
  <div id="sm" class="col"><div class="fila"><span class="seg"><button id="mo0" data-tip="Un monopolo de carga n en el centro de la esfera de significantes">Carga</button><button id="mo1" data-tip="Una carga +1 y una −1, y un anillo alrededor de la recta que las une">Dipolo</button></span><span id="mq" class="seg"></span></div><p id="lm" class="lec"></p></div></div>
  <div id="lista3" class="formas"></div>
 </div>
 <div id="esp">
  <div id="espW" class="plega fuera" inert><div></div></div>
 </div>
</div>
${FORMAS}
<div id="rail-der" class="bajo">${ESCENA}${CAMARA}</div>
<canvas id="cv"></canvas><svg id="s"></svg>
<!-- Contorno de letras: blur 1px × α×4 bajo el glifo (#ol). -->
<svg id="fx" aria-hidden="true"><filter id="ol" x="-25%" y="-25%" width="150%" height="150%" color-interpolation-filters="sRGB">
 <feGaussianBlur in="SourceGraphic" stdDeviation="1"/>
 <feComponentTransfer><feFuncA type="linear" slope="4"/></feComponentTransfer>
 <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>
`;
