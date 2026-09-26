# `@semantyk/ux`

Reusable design-system package: φ-based CSS tokens, light/dark themes, and primitives.

```ts
import "@semantyk/ux/styles";
import { Button, buttonVariants } from "@semantyk/ux/components/atoms/Button";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@semantyk/ux/components/atoms/Select";
import {
  applyTheme,
  DARK_SCHEME_QUERY,
  nextTheme,
  subscribeSystemTheme,
  systemTheme,
  type Theme,
} from "@semantyk/ux/lib/theme";
import { GRAY_COUNT, HUES, NEUTRALS } from "@semantyk/ux/lib/palette";
import { cn } from "@semantyk/ux/lib/utils";
```

- `@semantyk/ux/styles` — Tailwind v4 entry with every token and theme. Individual layers: `@semantyk/ux/styles/{scale,colors,themes}.styles.css`.
- Themes apply through `data-theme="light|dark"` on `<html>` (`applyTheme` also toggles `.dark`); Tailwind's `dark:` variant follows it.
- `@semantyk/ux/styles/puml/*` — PlantUML skin for the docs diagrams.

Showcase: `@semantyk/www` → `/identity`.
