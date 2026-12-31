<!--–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `README.md`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `README.md` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––-->

# `@semantyk/ux`

Sistema de diseño de Semantyk. Los módulos (Identidad, MGT…) lo extienden, no lo reemplazan.

```tsx
import "@semantyk/ux/styles";
import { Button } from "@semantyk/ux/components/atoms/Button/Button";
import { ButtonGroup } from "@semantyk/ux/components/molecules/ButtonGroup/ButtonGroup";
```

- `src/styles/css`: `scale` (unidad de 8 px y tamaños), `colors` (tinta y grises), `themes` (claro y oscuro),
  `typography`, `shape`, `effects`, `motion`, `states` (Default, Hover…) y `base` (el documento).
- `src/components`: una carpeta por componente, con su estilo y su lógica. El comportamiento es de Base UI.
- `src/lib` y `src/types`: el tema, y los nombres de tamaños y niveles.
- `src/styles/puml`: el estilo de los diagramas de la documentación.

El tema sigue al sistema; `data-theme="light"` o `"dark"` en `<html>` lo fija.

Se ve en `@semantyk/www` → `/identity`.
