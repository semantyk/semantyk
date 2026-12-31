import type { AnchorHTMLAttributes, ElementType } from "react";
import { buttonClass } from "@semantyk/ux/components/atoms/Button/Button";
import type { Size } from "@semantyk/ux/types/scale";
import { usePiecesHover } from "./PiecesTree";
import "./PiecesTitle.styles.css";

type PiecesTitleProps = AnchorHTMLAttributes<HTMLElement> & {
  /** En el contenido es un botón, que abre y cierra; en el sidebar, un enlace. */
  as?: ElementType;
  /** El `id` de su sección: con él, los dos títulos se señalan juntos. */
  piece?: string;
  size?: Size;
};

/** El título de una sección, con el aspecto de un botón. */
export function PiecesTitle({ as: Element = "button", piece, size, ...props }: PiecesTitleProps) {
  return (
    <Element
      {...usePiecesHover(piece)}
      {...props}
      data-size={size}
      className={buttonClass({ variant: "ghost", className: "pieces-title" })}
    />
  );
}
