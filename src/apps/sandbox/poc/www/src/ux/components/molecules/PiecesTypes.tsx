import { useState } from "react";
import type { Icon } from "@tabler/icons-react";
import { buttonClass } from "@semantyk/ux/components/atoms/Button/Button";
import { PiecesOptions } from "./PiecesOptions";

export type PieceType = { name: string; icon?: boolean; text?: boolean };

const TYPES: readonly PieceType[] = [
  { name: "Ícono", icon: true },
  { name: "Ícono + Texto", icon: true, text: true },
  { name: "Texto", text: true },
];

/** Lo que lleva adentro un botón de ese tipo. */
export function contentOf({ icon, text }: PieceType, Icon: Icon, label: string) {
  return text
    ? { children: <>{icon && <Icon aria-hidden />}{label}</> }
    : { iconOnly: true as const, "aria-label": label, children: <Icon aria-hidden /> };
}

/** Empieza en Ícono + Texto. Cada pieza lleva su propia elección. */
export const usePiecesType = () => useState(TYPES[1]);

type PiecesTypesProps = {
  value: PieceType;
  onChange: (type: PieceType) => void;
  /** Lo que enseña cada opción. */
  icon: Icon;
  label: string;
};

/** Sección para elegir el tipo de las muestras de una pieza. */
export function PiecesTypes({ value, onChange, icon, label }: PiecesTypesProps) {
  return (
    <PiecesOptions
      title="Tipos"
      options={TYPES}
      value={value}
      onChange={onChange}
      /* Solo la apariencia: un botón no puede llevar otro adentro. */
      preview={(option) => {
        const { iconOnly, children } = contentOf(option, icon, label);
        return <span className={buttonClass({ iconOnly })}>{children}</span>;
      }}
    />
  );
}
