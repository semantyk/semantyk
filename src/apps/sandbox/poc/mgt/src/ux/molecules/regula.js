/** Un deslizador nativo. */
export const regula = ({ nombre, max, min = 0, paso = 0.01, valor = min, datos = "", vertical = false }) =>
  `<input type="range" class="regula${vertical ? " vertical" : ""}" min="${min}" max="${max}" step="${paso}" value="${valor}" aria-label="${nombre}" ${datos}>`;

/** Le da un valor y pinta lo recorrido: CSS aún no puede leerlo. */
export function ponRegula(rango, valor = rango.value) {
  rango.value = valor;
  rango.style.setProperty("--valor", (rango.value - rango.min) / (rango.max - rango.min));
}
