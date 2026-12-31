import { useState, type CSSProperties } from "react";
import { IconCircle, IconHexagon, IconPentagon, IconSquare, IconTriangle } from "@tabler/icons-react";
import { GradualBlur } from "@semantyk/ux/components/atoms/GradualBlur/GradualBlur";
import { PiecesShape } from "@/ux/components/atoms/PiecesShape";
import { PiecesExample } from "@/ux/components/molecules/PiecesExample";
import { PiecesOptions } from "@/ux/components/molecules/PiecesOptions";
import { LEVEL_OPTIONS, useLevel, type LevelOption } from "@/ux/components/molecules/PiecesOptions.hook";
import { PiecesSection } from "@/ux/components/molecules/PiecesSection";
import "./EffectsBlock.styles.css";

/** Lo que flota se separa del fondo con sombra o difuminándose poco a poco, nunca con ambas. */
const ELEVATED = { name: "Elevado" };
const GRADUAL = { name: "Gradual" };

/** Las muestras son chicas y hay muchas a la vez: les bastan pocas capas. */
const GradualSample = ({ level }: LevelOption) => <GradualBlur level={level} direction="to top" layers={5} />;

const blurOf = ({ level }: LevelOption) => `blur(var(--blur-${level}))`;
const shadowOf = (separation: LevelOption, opacity: LevelOption) =>
  `var(--shadow-${separation.level}) oklch(from var(--foreground) l c h / ${opacity.name})`;

const Card = ({ style }: { style: CSSProperties }) => <span className="effects-block-card" style={style} />;

export function EffectsBlock() {
  const [type, setType] = useState(ELEVATED);
  const [blur, setBlur] = useLevel(0);
  const [backdrop, setBackdrop] = useLevel(20);
  const [opacity, setOpacity] = useLevel(20);
  const [shadowOpacity, setShadowOpacity] = useLevel(20);
  const [separation, setSeparation] = useLevel(20);

  const gradual = type === GRADUAL;
  const boxShadow = shadowOf(separation, shadowOpacity);

  return (
    <>
      <PiecesExample>
        <div className="effects-block-example">
          <span>
            <IconCircle aria-hidden />
            <IconTriangle aria-hidden />
            <IconSquare aria-hidden />
            <IconPentagon aria-hidden />
          </span>
          {gradual ? (
            <GradualBlur level={backdrop.level} tint={opacity.level} direction="to top" />
          ) : (
            <div
              className="effects-block-float"
              style={{
                background: `oklch(from var(--background) l c h / ${opacity.name})`,
                boxShadow,
                filter: blurOf(blur),
                backdropFilter: blurOf(backdrop),
              }}
            />
          )}
        </div>
      </PiecesExample>
      <PiecesOptions
        title="Tipos"
        level={4}
        options={[ELEVATED, GRADUAL]}
        value={type}
        onChange={setType}
        preview={(option) => (
          <PiecesShape className="effects-block-sample" Icon={IconCircle}>
            {option === GRADUAL ? (
              <GradualSample {...backdrop} />
            ) : (
              <Card style={{ boxShadow }} />
            )}
          </PiecesShape>
        )}
      />
      <PiecesSection id="difuminacion" title="Difuminación" level={4}>
        <PiecesOptions
          scale
          title="De elemento"
          options={LEVEL_OPTIONS}
          value={blur}
          onChange={(option) => {
            // Solo lo elevado tiene una tarjeta que difuminar.
            setType(ELEVATED);
            setBlur(option);
          }}
          preview={(option) => <PiecesShape className="effects-block-sample" Icon={IconCircle} style={{ filter: blurOf(option) }} />}
        />
        <PiecesOptions
          scale
          title="De fondo"
          options={LEVEL_OPTIONS}
          value={backdrop}
          onChange={setBackdrop}
          preview={(option) => (
            <PiecesShape className="effects-block-sample" Icon={IconTriangle}>
              {gradual ? (
                <GradualSample {...option} />
              ) : (
                <Card style={{ background: "var(--fill-1)", backdropFilter: blurOf(option) }} />
              )}
            </PiecesShape>
          )}
        />
      </PiecesSection>
      <PiecesOptions
        scale
        id="opacidad"
        title="Opacidad"
        level={4}
        options={LEVEL_OPTIONS}
        value={opacity}
        onChange={setOpacity}
        preview={({ name }) => <PiecesShape className="effects-block-sample" Icon={IconSquare} style={{ opacity: name }} />}
      />
      <PiecesSection id="sombra" title="Sombra" level={4} hidden={gradual}>
        <PiecesOptions
          scale
          title="Opacidad"
          options={LEVEL_OPTIONS}
          value={shadowOpacity}
          onChange={setShadowOpacity}
          preview={(option) => (
            <PiecesShape className="effects-block-sample" Icon={IconPentagon}><Card style={{ boxShadow: shadowOf(separation, option) }} /></PiecesShape>
          )}
        />
        <PiecesOptions
          scale
          title="Separación"
          options={LEVEL_OPTIONS}
          value={separation}
          onChange={setSeparation}
          preview={(option) => (
            <PiecesShape className="effects-block-sample" Icon={IconHexagon}><Card style={{ boxShadow: shadowOf(option, shadowOpacity) }} /></PiecesShape>
          )}
        />
      </PiecesSection>
    </>
  );
}
