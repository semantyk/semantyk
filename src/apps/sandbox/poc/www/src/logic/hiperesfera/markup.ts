import { tabBar, reps } from "../../../../mgt/src/ux/molecules/capsula.js";

const TABS = tabBar("tabs", [
  ["t1", "Hiperesfera", "sphere", { hidden: true }],
  ["t2", "Esferas", "circles", { hidden: true }],
  ["t4", "Canvas", "artboard"],
  ["t3", "Sandbox", "flask", { on: true }],
]);

const REPS2 = reps("reps2", [
  ["r0", "Flecha: su largo es la magnitud, su punta el sentido y su ángulo la dirección", "arrow-up-right"],
  ["r1", "Anidadas: tres esferas dentro de la del foco, una por atributo", "circle-dot"],
  ["r2", "Separadas: una esfera por atributo, juntas por donde se tocan", "circles-relation"],
]);

const REPS3 = reps("reps3", [
  ["u0", "Desagregada", "circles"],
  ["u1", "Agregada", "playstation-circle"],
  ["u2", "Unificada", "circle"],
]);

export const HIPERESFERA_MARKUP = `
<div id="ui">
 <div id="top">
  <div id="bar" class="panel"><button id="f" data-tip="Detener flujo" aria-label="Detener flujo"><i class="ti ti-ripple"></i><span>Detener flujo</span></button></div>
  <div id="centro">${TABS}<div id="mando"><div id="exCaja"><div id="ex" class="sel morph" data-tit="Pruebas"><button class="ic" aria-haspopup="menu" data-tip="Pruebas" aria-label="Pruebas"><i class="ti"></i></button><div class="menu" id="exP" role="menu"><button data-e="8" role="menuitem"><i class="ti ti-background"></i>Fondo</button><button data-e="3" role="menuitem"><i class="ti ti-point"></i>Foco</button><button data-e="4" role="menuitem"><i class="ti ti-line"></i>Flujo</button><button data-e="5" role="menuitem"><i class="ti ti-shape"></i>Faz</button><button data-e="6" role="menuitem"><i class="ti ti-cube"></i>Volumen</button><button data-e="7" role="menuitem"><i class="ti ti-hexagon-3d"></i>Hipervolumen</button><button data-e="1" role="menuitem" hidden><i class="ti ti-triangle"></i>Cero Semiótico</button><button data-e="2" role="menuitem" hidden><i class="ti ti-number-0"></i>Cuaternión Cero</button><button data-e="0" role="menuitem" hidden><i class="ti ti-flask"></i>Demostraciones</button></div></div></div></div></div>
  <div id="marca"><span id="inicio-hueco" aria-hidden="true"></span><div id="mfCaja"><div id="mf" class="sel morph" data-tit="Metaformas"><button id="pM" class="ic" data-tip="Metaformas" aria-label="Metaformas" aria-haspopup="menu"><i class="ti ti-circle-dotted"></i></button><div class="menu" id="mfP" role="menu"></div></div></div></div>
  ${REPS2}
  ${REPS3}
 </div>
 <div id="ctl1" class="panel lado"><div id="lista1" class="lista"></div><div class="fila mas"><button id="mas1" class="ic" data-tip="Agregar un foco" aria-label="Agregar un foco"><i class="ti ti-plus"></i></button></div></div>
 <div id="ctl2" class="panel lado"><div id="lista2" class="lista"></div><div class="fila mas"><span id="modo" class="seg" data-slot="toggle-group"><button id="m4" data-slot="toggle-group-item" data-tip="4D: el zoom de su esfera en la hiperesfera">4D</button><button id="m3" data-slot="toggle-group-item" data-tip="3D: polos opuestos">3D</button></span><button id="mas2" class="ic" data-tip="Agregar un foco" aria-label="Agregar un foco"><i class="ti ti-plus"></i></button></div></div>
 <div id="ctl3" class="panel lado">
  <div id="dm" class="col"><span class="seg" data-slot="toggle-group"><button id="d0" data-slot="toggle-group-item">Conmutación</button><button id="d1" data-slot="toggle-group-item">= y ≠</button><button id="d2" data-slot="toggle-group-item">Cadena</button><button id="d3" data-slot="toggle-group-item">Monopolo</button></span>
  <div id="sa" class="col"><div class="fila"><span class="seg" data-slot="toggle-group"><button id="s0" data-slot="toggle-group-item" data-tip="El producto no depende del orden: ab = ba">Conmuta</button><button id="s1" data-slot="toggle-group-item" data-tip="Cambiar el orden cambia el signo: ij = −ji">Con signo</button></span><button id="sx"><i class="ti ti-arrows-exchange"></i><span>Intercambiar</span></button></div><p id="la" class="lec"></p></div>
  <div id="sb" class="col"><p id="lb" class="lec"></p></div>
  <div id="sm" class="col"><div class="fila"><span class="seg" data-slot="toggle-group"><button id="mo0" data-slot="toggle-group-item" data-tip="Un monopolo de carga n en el centro de la esfera de significantes">Carga</button><button id="mo1" data-slot="toggle-group-item" data-tip="Una carga +1 y una −1, y un anillo alrededor de la recta que las une">Dipolo</button></span><span id="mq" class="seg" data-slot="toggle-group"></span></div><p id="lm" class="lec"></p></div></div>
  <div id="lista3" class="formas"></div>
 </div>
 <div id="esp">
  <div id="hojas"><div id="hF" class="hoja"><div id="espW" class="plega fuera" inert><div></div></div></div></div>
 </div>
</div>
<div id="hM" hidden inert><div id="lista4" class="formas"><span class="grupo">0D</span><span class="grupo">1D</span><span class="grupo">2D</span><span class="grupo">3D</span><span class="grupo">4D</span></div><div class="fila mas"><button id="mas4" class="ic" data-tip="Enfocar" aria-label="Enfocar"><i class="ti ti-circle-dot"></i></button></div></div>
<div id="formas" class="panel bajo capsula"><button id="g" class="ic" data-tip="Giro" aria-label="Giro"><i class="ti ti-rotate-3d"></i></button><div id="or" class="sel morph" data-tit="Disposición"><button class="ic" aria-haspopup="menu" data-tip="Disposición" aria-label="Disposición"><i class="ti"></i></button><div class="menu" role="menu"></div></div><button id="b" class="ic" data-tip="Giro" aria-label="Giro"><i class="ti ti-radar"></i></button></div>
<div id="rail-der" class="bajo"><div id="abajo" class="panel capsula"><button id="geo" class="ic" data-tip="Retícula" aria-label="Retícula"><i class="ti ti-cube-3d-sphere-off"></i></button><button id="run" class="ic" data-tip="Pausa" aria-label="Pausa"><i class="ti ti-player-pause"></i></button></div><div id="camara" class="panel capsula"><div id="p" class="sel morph" data-tit="Giro"><button class="ic" aria-haspopup="menu" aria-label="Giro" data-tip="Giro"><i class="ti ti-arrow-right"></i></button><div class="menu" role="menu"></div></div><div id="fov" class="sel morph" data-tit="Orientación"><button class="ic" aria-haspopup="menu" data-tip="Orientación" aria-label="Orientación"><i class="ti ti-square"></i></button><div class="menu" role="menu"></div></div><div id="persp" class="sel morph" data-tit="FOV"><button class="ic" aria-haspopup="menu" data-tip="FOV" aria-label="FOV"><i class="ti ti-photo-sensor-3"></i></button><div class="menu" role="menu"><div class="sec"><div class="regula" data-min="0" data-max="2" data-step="1" data-value="1" aria-label="FOV"></div></div></div></div><div id="vis" class="sel morph" data-tit="Visibilidad"><button class="ic" aria-haspopup="menu" data-tip="Visibilidad" aria-label="Visibilidad"><i class="ti ti-sunset-2"></i></button><div class="menu" role="menu"><div class="sec"><div class="regula" data-min="0" data-max="1" data-step="0.01" data-value="0.5" aria-label="Visibilidad"></div></div></div></div><button id="c" class="ic" data-tip="Centrar" aria-label="Centrar"><i class="ti ti-current-location"></i></button></div></div>
<div id="ajustes" class="panel bajo capsula"><button id="tema" class="ic" data-tip="Sistema" aria-label="Sistema"><i class="ti ti-device-desktop"></i></button></div>
<canvas id="cv"></canvas><svg id="s"></svg>
<!-- Contorno de letras: blur 1px × α×4 bajo el glifo (#ol). -->
<svg id="fx" aria-hidden="true"><filter id="ol" x="-25%" y="-25%" width="150%" height="150%" color-interpolation-filters="sRGB">
 <feGaussianBlur in="SourceGraphic" stdDeviation="1"/>
 <feComponentTransfer><feFuncA type="linear" slope="4"/></feComponentTransfer>
 <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>
`;
