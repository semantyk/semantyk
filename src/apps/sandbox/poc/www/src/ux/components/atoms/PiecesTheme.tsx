import { IconDeviceDesktop, IconMoon, IconSun } from "@tabler/icons-react";
import { ViewTransition } from "react";
import { Button, type ButtonLook } from "@semantyk/ux/components/atoms/Button/Button";
import { useTheme } from "@/ux/lib/use-theme";

const MODES = [
  { choice: "light", name: "Claro", Icon: IconSun },
  { choice: null, name: "Sistema", Icon: IconDeviceDesktop },
  { choice: "dark", name: "Oscuro", Icon: IconMoon },
] as const;

/** Enseña el tema elegido; cada clic pasa al siguiente. Entre páginas se traslada: es el mismo botón. */
export function PiecesTheme({ variant, className }: ButtonLook) {
  const { choice, setChoice } = useTheme();
  const index = MODES.findIndex((mode) => mode.choice === choice);
  const { name, Icon } = MODES[index];

  return (
    <ViewTransition name="semantyk-tema" share="stays" update="none">
      <Button
        variant={variant}
        className={className}
        iconOnly
        aria-label={`Tema: ${name}`}
        title={name}
        onClick={() => setChoice(MODES[(index + 1) % MODES.length].choice)}
      >
        <Icon aria-hidden />
      </Button>
    </ViewTransition>
  );
}
