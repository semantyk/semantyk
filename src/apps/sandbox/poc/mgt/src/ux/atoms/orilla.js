import { gradualBlur } from "@semantyk/ux/components/atoms/GradualBlur/GradualBlur";

const css = variables => Object.entries(variables).map(([k, v]) => `${k}:${v}`).join(";");

/** El difuminado gradual de la UX, para lo que el MGT escribe como HTML. */
const orilla = edge => {
  const { className, style, layers } = gradualBlur({ level: 16, layers: 5, edge });
  return `<div aria-hidden="true" class="${className}" style="${css(style)}">${layers.map(l => `<span style="${css(l)}"></span>`).join("")}</div>`;
};

/** Hacen notar que una lista sigue hacia arriba o hacia abajo. */
export const ORILLAS = orilla("start") + orilla("end");
