import { useState } from "react";
import { IconHandClick } from "@tabler/icons-react";
import { Button, buttonClass } from "@semantyk/ux/components/atoms/Button/Button";
import { Tooltip } from "@semantyk/ux/components/atoms/Tooltip/Tooltip";
import { PiecesExample } from "@/ux/components/molecules/PiecesExample";
import { PiecesOptions } from "@/ux/components/molecules/PiecesOptions";
import "./TooltipBlock.styles.css";

const SIDES = [
  { name: "Arriba", side: "top" },
  { name: "Derecha", side: "right" },
  { name: "Abajo", side: "bottom" },
  { name: "Izquierda", side: "left" },
] as const;

export function TooltipBlock() {
  const [place, setPlace] = useState<(typeof SIDES)[number]>(SIDES[2]);

  return (
    <>
      <PiecesExample>
        <Tooltip label="Tooltip" side={place.side}>
          <Button iconOnly aria-label="Ejemplo"><IconHandClick aria-hidden /></Button>
        </Tooltip>
      </PiecesExample>
      <PiecesOptions
        title="Lado"
        columns={4}
        options={SIDES}
        value={place}
        onChange={setPlace}
        /* Solo la apariencia: un botón no puede llevar otro adentro. */
        preview={({ side }) => (
          <span className="tooltip-block-preview" data-side={side}>
            <span className={buttonClass({ iconOnly: true })}><IconHandClick aria-hidden /></span>
            <span className="tooltip">Tooltip</span>
          </span>
        )}
      />
    </>
  );
}
