"use client";

import { IconSquareRounded } from "@tabler/icons-react";
import { Button } from "@/ux/previous/components/atoms/Button";

export type ShellBordersToggleProps = {
  on: boolean;
  onToggle: () => void;
};

export function ShellBordersToggle({ on, onToggle }: ShellBordersToggleProps) {
  return (
    <Button
      variant="outline"
      size="icon"
      className="tool tool-icon"
      aria-pressed={on}
      aria-label={on ? "Ocultar bordes de secciones" : "Mostrar bordes de secciones"}
      onClick={onToggle}
    >
      <IconSquareRounded aria-hidden />
    </Button>
  );
}
