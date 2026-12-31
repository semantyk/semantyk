"use client";

import { PiecesNav, isReady, type Piece } from "@/ux/components/molecules/PiecesNav";
import { PiecesSection, type Level } from "@/ux/components/molecules/PiecesSection";
import { PiecesTools } from "@/ux/components/molecules/PiecesTools";
import { PiecesTree } from "@/ux/components/molecules/PiecesTree";
import { BrandBlock } from "@/ux/components/organisms/BrandBlock";
import { ButtonBlock } from "@/ux/components/organisms/ButtonBlock";
import { ButtonGroupBlock } from "@/ux/components/organisms/ButtonGroupBlock";
import { ColorsBlock } from "@/ux/components/organisms/ColorsBlock";
import { EffectsBlock } from "@/ux/components/organisms/EffectsBlock";
import { SliderBlock } from "@/ux/components/organisms/SliderBlock";
import { SoundBlock } from "@/ux/components/organisms/SoundBlock";
import { StatementsBlock } from "@/ux/components/organisms/StatementsBlock";
import { TextBlock } from "@/ux/components/organisms/TextBlock";
import { TooltipBlock } from "@/ux/components/organisms/TooltipBlock";
import { TransformsBlock } from "@/ux/components/organisms/TransformsBlock";

/** En la gráfica, de lo más simple a lo más compuesto; dentro de cada sección, en orden alfabético. Las que no tienen nada adentro siguen pendientes. */
const PIECES: Piece[] = [
  { id: "filosofia", title: "Filosofía", Block: StatementsBlock },
  {
    id: "grafica",
    title: "Gráfica",
    children: [
      {
        id: "general",
        title: "General",
        children: [
          { id: "color", title: "Color", Block: ColorsBlock },
          { id: "espacio", title: "Espacio" },
          { id: "estados", title: "Estados" },
          { id: "forma", title: "Forma" },
          { id: "texto", title: "Texto", Block: TextBlock },
        ],
      },
      {
        id: "efectos",
        title: "Efectos",
        Block: EffectsBlock,
        children: [
          { id: "difuminacion", title: "Difuminación" },
          { id: "opacidad", title: "Opacidad" },
          { id: "sombra", title: "Sombra" },
        ],
      },
      { id: "transformaciones", title: "Transformaciones", Block: TransformsBlock },
      {
        id: "atomos",
        title: "Átomos",
        children: [
          { id: "badge", title: "Badge" },
          { id: "boton", title: "Botón", Block: ButtonBlock },
          { id: "checkbox", title: "Checkbox" },
          { id: "deslizador", title: "Deslizador", Block: SliderBlock },
          { id: "tooltip", title: "Tooltip", Block: TooltipBlock },
        ],
      },
      {
        id: "moleculas",
        title: "Moléculas",
        children: [
          { id: "grupo-de-botones", title: "Grupo de botones", Block: ButtonGroupBlock },
        ],
      },
      {
        id: "organismos",
        title: "Organismos",
        children: [{ id: "navbar", title: "Navbar" }],
      },
    ],
  },
  { id: "sonora", title: "Sonora", Block: SoundBlock },
];

/** Lo que enseña una pieza: su bloque, o las piezas que ya existen adentro. */
function Content({ Block, children, level }: Piece & { level: Level }) {
  if (Block) return <Block />;
  return children?.filter(isReady).map((piece) => (
    <PiecesSection key={piece.id} id={piece.id} title={piece.title} level={level}>
      <Content {...piece} level={(level + 1) as Level} />
    </PiecesSection>
  ));
}

/** v0.4: las piezas de la UX nueva. Cada una abre con un ejemplo y sigue con sus particularidades. */
export function PiecesShowcase() {
  return (
    <>
      <header>
        <h1>Identidad</h1>
        <PiecesTools />
      </header>
      <PiecesTree>
        <PiecesNav pieces={PIECES} />
        <main>
          <BrandBlock />
          {PIECES.map((piece, index) => (
            <PiecesSection
              key={piece.id}
              // Si aún no existe, el sidebar no lleva a ella.
              id={isReady(piece) ? piece.id : undefined}
              title={`${String(index + 1).padStart(2, "0")} • ${piece.title}`}
              level={2}
              pending={!isReady(piece)}
            >
              <Content {...piece} level={3} />
            </PiecesSection>
          ))}
        </main>
      </PiecesTree>
    </>
  );
}
