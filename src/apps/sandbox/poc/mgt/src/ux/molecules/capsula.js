export const capsula = (id, cls, inner, slots = {}) =>
  `<div${id ? ` id="${id}"` : ""}${slots.root ? ` data-slot="${slots.root}"` : ""} class="panel capsula${cls ? ` ${cls}` : ""}">${inner}</div>`;

export const tab = (id, tip, icono, { on = false, hidden = false } = {}) =>
  `<button id="${id}" class="ic${on ? " on" : ""}" data-slot="tabs-trigger" data-tip="${tip}" aria-label="${tip}"${hidden ? " hidden" : ""}><i class="ti ti-${icono}"></i></button>`;

export const tabBar = (id, botones) =>
  capsula(id, "", botones.map(([bid, tip, icono, opts]) => tab(bid, tip, icono, opts || {})).join(""), { root: "tabs-list" });

export const reps = (id, botones) =>
  capsula(id, "reps", botones.map(([bid, tip, icono]) => tab(bid, tip, icono)).join(""));
