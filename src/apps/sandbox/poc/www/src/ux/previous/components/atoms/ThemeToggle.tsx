"use client";

import { IconMoon, IconSun } from "@tabler/icons-react";
import { Button } from "@/ux/previous/components/atoms/Button";
import type { Theme } from "@semantyk/ux/lib/theme";

export type ThemeToggleProps = {
  theme: Theme;
  onToggle: () => void;
};

export function ThemeToggle({ theme, onToggle }: ThemeToggleProps) {
  const dark = theme === "dark";
  return (
    <Button
      variant="outline"
      size="icon"
      className="tool tool-icon"
      aria-label={dark ? "Activar modo claro" : "Activar modo oscuro"}
      onClick={onToggle}
    >
      {dark ? <IconSun aria-hidden /> : <IconMoon aria-hidden />}
    </Button>
  );
}
