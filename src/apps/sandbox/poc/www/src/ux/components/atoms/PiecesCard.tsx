import type { ComponentProps } from "react";
import clsx from "clsx";
import "./PiecesCard.styles.css";

/** Cajita: agrupa algo sobre un fondo tenue. */
export function PiecesCard({ className, ...props }: ComponentProps<"div">) {
  return <div {...props} className={clsx("pieces-card", className)} />;
}
