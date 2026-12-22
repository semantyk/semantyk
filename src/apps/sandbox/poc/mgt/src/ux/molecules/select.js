export function selector(HS, btn, menu, elige, prepara) {
  btn.dataset.slot = "select-trigger";
  menu.dataset.slot = "select-content";
  btn.setAttribute("aria-expanded", "false");
  btn.onclick = e => {
    if (HS.morph.abierto === menu) return HS.abre(null);
    prepara?.();
    HS.abre(menu, !e.detail);
  };
  if (!elige) return;
  menu.onclick = e => {
    const opcion = e.target.closest("button:enabled");
    if (!opcion) return;
    menu.querySelector(".on")?.classList.remove("on");
    opcion.classList.add("on");
    elige(opcion.dataset);
    HS.abre(null);
  };
}

export function marca(menu, k, v) {
  menu.querySelectorAll("button").forEach(b => {
    const elegido = b.dataset[k] === String(v);
    b.dataset.slot = "select-item";
    b.classList.toggle("on", elegido);
    b.setAttribute("role", "menuitemradio");
    b.setAttribute("aria-checked", String(elegido));
  });
}
