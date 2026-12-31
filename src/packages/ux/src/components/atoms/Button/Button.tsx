import { Button as BaseButton } from "@base-ui/react/button";
import clsx from "clsx";
import type { Size } from "../../../types/scale";
import "./Button.styles.css";

/** Solo ícono: el botón es redondo y su nombre es obligatorio. */
type Content = { iconOnly?: false } | { iconOnly: true; "aria-label": string };

export type ButtonLook = {
  className?: string;
  /** `ghost`: sin fondo hasta que se interactúa con él. */
  variant?: "filled" | "ghost";
};

export type ButtonProps = Omit<BaseButton.Props, "className"> & ButtonLook & { size?: Size } & Content;

/** El mismo aspecto para lo que no es un botón, como un enlace. */
export function buttonClass({ className, variant, iconOnly }: ButtonLook & { iconOnly?: boolean } = {}) {
  return clsx(
    "interactive",
    variant === "ghost" && "interactive--ghost",
    "button",
    iconOnly && "button--icon",
    className,
  );
}

export function Button({ className, size, variant, iconOnly, ...props }: ButtonProps) {
  return (
    <BaseButton
      {...props}
      data-size={size}
      className={buttonClass({ className, variant, iconOnly })}
    />
  );
}
