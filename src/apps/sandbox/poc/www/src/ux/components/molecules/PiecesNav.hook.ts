/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `PiecesNav.hook.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file tells which section is on screen.

@created: 2026-12-30 10:59
@modified: 2026-12-30 10:59

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import { useEffect, useState } from "react";

/** Dice qué título del contenido se está viendo: el último que ya llegó a donde baja un enlace. Al final de la página, el último de todos. */
export function useCurrentSection() {
  const [current, setCurrent] = useState<string>();

  useEffect(() => {
    const update = () => {
      // Se buscan cada vez: pueden ocultarse, cerrarse o cambiar.
      const sections = [...document.querySelectorAll("main section[id]")]
        .filter((section) => section.checkVisibility());
      const { scrollTop, scrollHeight, clientHeight } = document.documentElement;
      const atEnd = scrollTop > 0 && scrollTop + clientHeight >= scrollHeight - 1;
      const reached = atEnd ? sections.at(-1) : sections.findLast(
        (section) => section.getBoundingClientRect().top <= parseFloat(getComputedStyle(section).scrollMarginTop) + 1,
      );
      setCurrent((reached ?? sections[0])?.id);
    };
    update();
    addEventListener("scroll", update, { passive: true });
    addEventListener("resize", update);
    return () => {
      removeEventListener("scroll", update);
      removeEventListener("resize", update);
    };
  }, []);

  return current;
}
