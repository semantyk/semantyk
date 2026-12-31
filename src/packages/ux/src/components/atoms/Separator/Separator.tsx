import clsx from "clsx";
import type { ElementType, HTMLAttributes } from "react";
import "./Separator.styles.css";

export type SeparatorProps = HTMLAttributes<HTMLElement> & {
  /** Con qué elemento se dibuja: un título, por ejemplo, si encabeza una sección. */
  as?: ElementType;
};

/** Lo que lleva adentro, al centro, con una línea a cada lado. */
export function Separator({ as: Element = "p", className, ...props }: SeparatorProps) {
  return <Element {...props} className={clsx("separator", className)} />;
}
