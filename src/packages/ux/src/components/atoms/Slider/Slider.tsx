import { Slider as BaseSlider } from "@base-ui/react/slider";
import type { Size } from "../../../types/scale";
import "./Slider.styles.css";

export type SliderProps = Omit<BaseSlider.Root.Props<number>, "className" | "children" | "render"> & {
  /** Nombre para lectores de pantalla. */
  "aria-label": string;
  size?: Size;
};

/** Elige un valor dentro de un rango. */
export function Slider({ "aria-label": label, size, disabled, ...props }: SliderProps) {
  return (
    <BaseSlider.Root
      {...props}
      disabled={disabled}
      aria-disabled={disabled}
      thumbAlignment="edge"
      data-size={size}
      className="interactive interactive--text slider"
    >
      <BaseSlider.Control className="slider-control">
        <BaseSlider.Track className="slider-track">
          <BaseSlider.Indicator className="slider-indicator" />
          <BaseSlider.Thumb className="slider-thumb" aria-label={label} />
        </BaseSlider.Track>
      </BaseSlider.Control>
    </BaseSlider.Root>
  );
}
