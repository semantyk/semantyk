import clsx from "clsx";
import type { ComponentProps } from "react";
import type { Size } from "../../../types/scale";
import type { ButtonLook } from "../../atoms/Button/Button";
import "./ButtonGroup.styles.css";

export type ButtonGroupListProps = ComponentProps<"div"> &
  Pick<ButtonLook, "variant"> & {
    orientation?: "horizontal" | "vertical";
    /** Tamaño de todos sus botones. */
    size?: Size;
    /** Se abre sobre la página. */
    floating?: boolean;
  };

/** El mismo aspecto para lo que no es React. */
export function buttonGroupClass({ variant, floating, className }: Pick<ButtonGroupListProps, "variant" | "floating" | "className"> = {}) {
  return clsx(
    "button-group",
    variant === "ghost" && "button-group--ghost",
    floating && "button-group--floating",
    className,
  );
}

/** El fondo y el acomodo de los botones, abiertos o flotando. */
export function ButtonGroupList({
  orientation = "horizontal",
  variant,
  size,
  floating,
  className,
  ...props
}: ButtonGroupListProps) {
  return (
    <div
      {...props}
      data-orientation={orientation}
      data-size={size}
      className={buttonGroupClass({ variant, floating, className })}
    />
  );
}
