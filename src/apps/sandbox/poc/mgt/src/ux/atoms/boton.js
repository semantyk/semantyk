export const boton = (k, t, ic = "") =>
  `<button class="ic" data-k="${k}" data-tip="${t}" aria-label="${t}"><i class="ti${ic && " ti-" + ic}"></i></button>`;

/** Una fila de menú. */
export const opcion = (datos, texto, icono) =>
  `<button ${datos} role="menuitem">${icono ? `<i class="ti ti-${icono}"></i>` : ""}${texto}</button>`;

export const campo = (k, t, im = "") =>
  `<input class="val" data-k="${k}" data-tip="${t}" aria-label="${t}"${im && ` inputmode="${im}"`} spellcheck="false" autocomplete="off">`;

export const flota = (k, t) =>
  `<label class="cf"><input class="val" data-k="${k}" placeholder=" " spellcheck="false" autocomplete="off">${t ? `<span class="et">${t}</span>` : ""}</label>`;

export const bloque = (...p) => `<span class="atr">${p.join("")}</span>`;
