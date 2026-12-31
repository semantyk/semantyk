import { Collapsible } from "@base-ui/react/collapsible";
import type { ElementType, ReactNode } from "react";
import { Separator, type SeparatorProps } from "@semantyk/ux/components/atoms/Separator/Separator";
import type { Size } from "@semantyk/ux/types/scale";
import { PiecesTitle } from "./PiecesTitle";
import { useHidePiece } from "./PiecesTree";
import "./PiecesSection.styles.css";

export type Level = 2 | 3 | 4 | 5 | 6;

/** Las grandes secciones son separadores. De ahí, entre más adentro, más chico. */
const HEADINGS: Record<Level, { Heading: ElementType; size?: Size }> = {
  2: { Heading: (props: SeparatorProps) => <Separator as="h2" {...props} /> },
  3: { Heading: "h3", size: "xl" },
  4: { Heading: "h4", size: "lg" },
  5: { Heading: "h5", size: "md" },
  6: { Heading: "h6", size: "sm" },
};

type PiecesSectionProps = {
  title: string;
  level: Level;
  /** Con `id`, el sidebar puede llevar a ella y se señalan juntas. */
  id?: string;
  /** No se ve, y el sidebar no lleva a ella. */
  hidden?: boolean;
  /** Aún no existe: se ve su título, pero no se abre. */
  pending?: boolean;
  children?: ReactNode;
};

/** Sección que se abre y se cierra con su título. Provisional hasta tener el componente Plegable. */
export function PiecesSection({
  title,
  level,
  id,
  hidden,
  pending,
  children,
}: PiecesSectionProps) {
  useHidePiece(id, hidden);
  const { Heading, size } = HEADINGS[level];

  return (
    <Collapsible.Root
      defaultOpen={!pending}
      disabled={pending}
      render={<section id={id} hidden={hidden} className="pieces-section" />}
    >
      <Heading>
        <Collapsible.Trigger render={<PiecesTitle piece={id} size={size} />}>{title}</Collapsible.Trigger>
      </Heading>
      {/* Cerrada, el buscador del navegador aún encuentra lo de adentro y la abre. */}
      <Collapsible.Panel hiddenUntilFound>{children}</Collapsible.Panel>
    </Collapsible.Root>
  );
}
