import { Toggle } from "@base-ui/react/toggle";
import { ToggleGroup } from "@base-ui/react/toggle-group";
import type { CSSProperties, ReactNode } from "react";
import { buttonClass, type ButtonLook } from "../../atoms/Button/Button";
import { ButtonGroupList, type ButtonGroupListProps } from "./ButtonGroupList";
import { ButtonGroupSelect } from "./ButtonGroupSelect";

type Option<Value extends string> = { value: Value; label: string; icon?: ReactNode };

export type ButtonGroupProps<Value extends string> = ButtonLook &
  Pick<ButtonGroupListProps, "orientation" | "size"> & {
    /** Nombre para lectores de pantalla. */
    "aria-label": string;
    options: readonly Option<Value>[];
    value: Value;
    onValueChange?: (value: Value) => void;
    /** Cerrado: solo se ve el botón elegido, y al picarlo se abren los demás. */
    collapsed?: boolean;
    /** Si está cerrado y se abre, elegir no lo vuelve a cerrar: sirve para comparar opciones. */
    keepOpen?: boolean;
    /** Si está cerrado, abre al pasar el mouse. El clic siempre funciona. */
    openOnHover?: boolean;
    /** Los botones enseñan solo su ícono. */
    iconOnly?: boolean;
    disabled?: boolean;
    style?: CSSProperties;
  };

/** Botones de los que se elige uno. Abierto sirve de Tab Bar; cerrado, de Select. */
export function ButtonGroup<Value extends string>({
  collapsed,
  keepOpen,
  openOnHover,
  ...props
}: ButtonGroupProps<Value>) {
  if (collapsed) return <ButtonGroupSelect {...props} keepOpen={keepOpen} openOnHover={openOnHover} />;

  const { options, value, onValueChange, orientation, size, variant, iconOnly, ...rest } = props;
  return (
    <ToggleGroup
      {...rest}
      orientation={orientation}
      value={[value]}
      /* Siempre queda uno elegido: picarlo otra vez no lo quita. */
      onValueChange={([next]) => next && onValueChange?.(next)}
      render={<ButtonGroupList orientation={orientation} size={size} variant={variant} />}
    >
      {options.map((option) => (
        <Toggle
          key={option.value}
          value={option.value}
          aria-label={iconOnly ? option.label : undefined}
          className={buttonClass({ variant, iconOnly })}
        >
          {option.icon}
          {!iconOnly && option.label}
        </Toggle>
      ))}
    </ToggleGroup>
  );
}
