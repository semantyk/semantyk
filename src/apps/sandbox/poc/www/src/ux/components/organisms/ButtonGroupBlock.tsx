import { useState } from "react";
import { IconCircle, IconHandClick, IconPointer, IconSquare, IconTriangle } from "@tabler/icons-react";
import { Button, buttonClass } from "@semantyk/ux/components/atoms/Button/Button";
import { ButtonGroup } from "@semantyk/ux/components/molecules/ButtonGroup/ButtonGroup";
import {
  ButtonGroupList,
  type ButtonGroupListProps,
} from "@semantyk/ux/components/molecules/ButtonGroup/ButtonGroupList";
import { PiecesSection } from "@/ux/components/molecules/PiecesSection";
import { PiecesOptions } from "@/ux/components/molecules/PiecesOptions";
import { PiecesSample, PiecesSamples, STATES } from "@/ux/components/molecules/PiecesSamples";
import { PiecesToggleExample } from "@/ux/components/molecules/PiecesToggleExample";
import { PiecesTypes, contentOf, usePiecesType } from "@/ux/components/molecules/PiecesTypes";

const OPTIONS = [
  { label: "Uno", Icon: IconCircle },
  { label: "Dos", Icon: IconTriangle },
  { label: "Tres", Icon: IconSquare },
];

const OPENINGS = [
  { name: "Cerrado", collapsed: true },
  { name: "Abierto", collapsed: false },
];

const TRIGGERS = [
  { name: "Clic", openOnHover: false },
  { name: "Hover", openOnHover: true },
];

const CHOICES = [
  { name: "Se cierra", keepOpen: false },
  { name: "Sigue abierto", keepOpen: true },
];

const ORIENTATIONS = [
  { name: "Horizontal", orientation: "horizontal" },
  { name: "Vertical", orientation: "vertical" },
] as const;

const VARIANTS = [
  { name: "Sin fondo", variant: "ghost" },
  { name: "Con fondo", variant: "filled" },
] as const;

const { Hover, Seleccionado, Presionado } = STATES;

/** Solo la apariencia: un botón no puede llevar otros adentro. */
function Preview({ variant, orientation }: Pick<ButtonGroupListProps, "variant" | "orientation">) {
  return (
    <ButtonGroupList variant={variant} orientation={orientation}>
      {OPTIONS.map(({ label, Icon }, index) => (
        <span
          key={label}
          className={buttonClass({ variant, iconOnly: true })}
          aria-current={index === 0 || undefined}
        >
          <Icon aria-hidden />
        </span>
      ))}
    </ButtonGroupList>
  );
}

function ClosedPreview() {
  return <span className={buttonClass({ iconOnly: true })}><IconCircle aria-hidden /></span>;
}

export function ButtonGroupBlock() {
  const [type, setType] = usePiecesType();
  const [opening, setOpening] = useState(OPENINGS[1]);
  const [trigger, setTrigger] = useState(TRIGGERS[0]);
  const [choice, setChoice] = useState(CHOICES[0]);
  const [direction, setDirection] = useState<(typeof ORIENTATIONS)[number]>(ORIENTATIONS[0]);
  const [background, setBackground] = useState<(typeof VARIANTS)[number]>(VARIANTS[1]);
  const [value, setValue] = useState("Uno");

  const { collapsed } = opening;
  const { orientation } = direction;
  const { variant } = background;
  const group = {
    "aria-label": "Opciones",
    collapsed,
    openOnHover: trigger.openOnHover,
    keepOpen: choice.keepOpen,
    orientation,
    variant,
    iconOnly: !type.text,
    options: OPTIONS.map(({ label, Icon }) => ({
      value: label,
      label,
      icon: type.icon && <Icon aria-hidden />,
    })),
    value,
  };

  return (
    <>
      <PiecesToggleExample>
        {(disabled) => <ButtonGroup {...group} disabled={disabled} onValueChange={setValue} />}
      </PiecesToggleExample>
      <PiecesTypes value={type} onChange={setType} icon={IconCircle} label="Uno" />
      <PiecesOptions
        title="Apertura"
        options={OPENINGS}
        value={opening}
        onChange={setOpening}
        preview={({ collapsed }) => (collapsed ? <ClosedPreview /> : <Preview />)}
      />
      {collapsed && (
        <>
          <PiecesOptions
            title="Se abre con"
            options={TRIGGERS}
            value={trigger}
            onChange={setTrigger}
            preview={({ openOnHover }) => (
              <span className={buttonClass({ iconOnly: true })} style={openOnHover ? Hover.style : Presionado.style}>
                {openOnHover ? <IconPointer aria-hidden /> : <IconHandClick aria-hidden />}
              </span>
            )}
          />
          <PiecesOptions
            title="Al elegir"
            options={CHOICES}
            value={choice}
            onChange={setChoice}
            preview={({ keepOpen }) => (keepOpen ? <Preview /> : <ClosedPreview />)}
          />
        </>
      )}
      <PiecesOptions
        title="Orientación"
        options={ORIENTATIONS}
        value={direction}
        onChange={setDirection}
        preview={({ orientation }) => <Preview orientation={orientation} />}
      />
      <PiecesOptions
        title="Fondo"
        options={VARIANTS}
        value={background}
        onChange={setBackground}
        preview={({ variant }) => <Preview variant={variant} />}
      />
      <PiecesSection title="Estados" level={5}>
        {collapsed && (
          <PiecesSection title="Cerrado" level={6}>
            <PiecesSamples>
              {Object.entries(STATES).map(([name, state]) => (
                <PiecesSample key={name} name={name}>
                  <ButtonGroup {...group} {...state} />
                </PiecesSample>
              ))}
            </PiecesSamples>
          </PiecesSection>
        )}
        <PiecesSection title="Abierto" level={6}>
          {/* Un grupo por estado: lo enseña el botón elegido. */}
          <PiecesSamples>
            {Object.entries({ Hover, Seleccionado, Presionado }).map(([name, state]) => (
              <PiecesSample key={name} name={name}>
                <ButtonGroupList orientation={orientation} variant={variant}>
                  {OPTIONS.map(({ label, Icon }) => (
                    <Button
                      key={label}
                      {...contentOf(type, Icon, label)}
                      {...(label === value && { ...state, "aria-pressed": true })}
                      variant={variant}
                    />
                  ))}
                </ButtonGroupList>
              </PiecesSample>
            ))}
          </PiecesSamples>
        </PiecesSection>
      </PiecesSection>
    </>
  );
}
