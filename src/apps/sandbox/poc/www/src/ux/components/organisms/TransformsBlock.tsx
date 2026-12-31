import { useState } from "react";
import { IconCircle, IconPentagon, IconSquare, IconTriangle } from "@tabler/icons-react";
import { PiecesShape } from "@/ux/components/atoms/PiecesShape";
import { PiecesExample } from "@/ux/components/molecules/PiecesExample";
import { PiecesOptions } from "@/ux/components/molecules/PiecesOptions";
import "./TransformsBlock.styles.css";

/** `animation` es su nombre en el CSS; `half`, cómo se ve a medio camino. */
const TYPES = [
  { name: "Disolver", animation: "dissolve", Icon: IconCircle, half: { opacity: 0.5 } },
  { name: "Difuminar", animation: "blur", Icon: IconPentagon, half: { filter: "blur(var(--blur-8))" } },
  { name: "Redimensionar", animation: "resize", Icon: IconTriangle, half: { scale: 0.5 } },
  { name: "Trasladar", animation: "translate", Icon: IconSquare, half: { translate: "50%" } },
];

export function TransformsBlock() {
  const [type, setType] = useState(TYPES[0]);
  /** Cuántas veces se ha elegido: cada una vuelve a empezar la animación. */
  const [plays, setPlays] = useState(0);

  return (
    <>
      <PiecesExample>
        <div key={plays} className="transforms-block-example" data-animation={plays ? type.animation : undefined}>
          <IconCircle aria-hidden />
          <IconTriangle aria-hidden />
          <IconSquare aria-hidden />
          <IconPentagon aria-hidden />
        </div>
      </PiecesExample>
      <PiecesOptions
        title="Tipos"
        level={4}
        columns={4}
        options={TYPES}
        value={type}
        onChange={(option) => {
          setType(option);
          setPlays(plays + 1);
        }}
        preview={({ Icon, half }) => <PiecesShape Icon={Icon} style={half} />}
      />
    </>
  );
}
