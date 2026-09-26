import { Palette } from "@/ux/components/molecules/Palette";
import { SwatchCard } from "@/ux/components/molecules/SwatchCard";
import { ShowcaseSection } from "@/ux/components/atoms/ShowcaseSection";
import { GRAY_COUNT, HUES, NEUTRALS } from "@semantyk/ux/lib/palette";

const GRAYS = Array.from({ length: GRAY_COUNT }, (_, i) => i + 1);

export function ColorBlock() {
  return (
    <ShowcaseSection title="Color">
      <Palette title="Paleta de neutros" className="palette-neutrals">
        {NEUTRALS.map((name) => (
          <SwatchCard key={name} kind="named" name={name} />
        ))}
      </Palette>
      <div className="color-panels">
        <Palette title="Paleta de colores">
          {HUES.map((name) => (
            <SwatchCard key={name} kind="named" name={name} />
          ))}
        </Palette>
        <Palette title="Escala de grises">
          {GRAYS.map((n) => (
            <SwatchCard key={n} kind="gray" n={n} />
          ))}
        </Palette>
      </div>
    </ShowcaseSection>
  );
}
