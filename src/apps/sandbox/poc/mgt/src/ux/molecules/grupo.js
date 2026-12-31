import { buttonClass } from "@semantyk/ux/components/atoms/Button/Button";
import { buttonGroupClass } from "@semantyk/ux/components/molecules/ButtonGroup/ButtonGroupList";

const BOTON = buttonClass({ iconOnly: true });

/** Los botones de la UX, para lo que el MGT escribe como HTML. */
export const botonIcono = (id, tip, icono, { hidden = false } = {}) =>
  `<button id="${id}" class="${BOTON}" data-tip="${tip}" aria-label="${tip}"${hidden ? " hidden" : ""}><i class="ti ti-${icono}"></i></button>`;

/** Un botón que se convierte en su menú. */
export const botonMenu = (id, titulo, icono, { menu = "", contenido = "" } = {}) =>
  `<div id="${id}" class="sel morph" data-tit="${titulo}"><button class="${BOTON}" aria-haspopup="menu" data-tip="${titulo}" aria-label="${titulo}"><i class="ti ti-${icono}"></i></button><div${menu ? ` id="${menu}"` : ""} class="menu" role="menu">${contenido}</div></div>`;

export const grupo = (id, botones, { clase = "", vertical = false } = {}) =>
  `<div id="${id}" class="${buttonGroupClass({ className: clase })}" data-size="sm" data-orientation="${vertical ? "vertical" : "horizontal"}">${botones.join("")}</div>`;
