import { Tooltip as BaseTooltip } from "@base-ui/react/tooltip";
import type { ReactElement } from "react";
import "./Tooltip.styles.css";

export type TooltipProps = {
  label: string;
  /** De qué lado sale. Si no cabe, sale del otro. */
  side?: "top" | "right" | "bottom" | "left";
  /** El elemento que explica, como un botón. */
  children: ReactElement;
};

/** Dice qué es algo al pasar el mouse o llegar con el teclado. */
export function Tooltip({ label, side = "bottom", children }: TooltipProps) {
  return (
    <BaseTooltip.Root disableHoverablePopup>
      <BaseTooltip.Trigger delay={0} render={children} />
      <BaseTooltip.Portal>
        <BaseTooltip.Positioner side={side} className="tooltip-positioner">
          <BaseTooltip.Popup className="tooltip">{label}</BaseTooltip.Popup>
        </BaseTooltip.Positioner>
      </BaseTooltip.Portal>
    </BaseTooltip.Root>
  );
}
