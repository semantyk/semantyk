import clsx from "clsx";
import type { CSSProperties, ReactNode } from "react";
import type { Icon } from "@tabler/icons-react";
import "./PiecesShape.styles.css";

type PiecesShapeProps = {
  Icon: Icon;
  className?: string;
  style?: CSSProperties;
  /** Lo que va encima de la forma. */
  children?: ReactNode;
};

/** Una forma para enseñar lo que se le aplica. */
export function PiecesShape({ Icon, className, style, children }: PiecesShapeProps) {
  return (
    <span className={clsx("pieces-shape", className)} style={style}>
      <Icon aria-hidden />
      {children}
    </span>
  );
}
