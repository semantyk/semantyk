"use client";

import Link from "next/link";
import { useLayoutEffect, useRef, ViewTransition } from "react";
import { buttonClass } from "@semantyk/ux/components/atoms/Button/Button";
import { Isotipo } from "@semantyk/ux/components/atoms/Isotipo/Isotipo";
import { HIPERESFERA_MARKUP } from "@/logic/hiperesfera/markup";
import { PiecesTheme } from "@/ux/components/atoms/PiecesTheme";
import { stylesheetsLoaded } from "@/ux/lib/stylesheets-loaded";
import { useSavedTheme } from "@/ux/lib/use-theme";
import { nuevoMontaje } from "../../../../mgt/src/logic/vivo.js";

export function HiperesferaApp() {
  const root = useRef<HTMLDivElement>(null);
  useSavedTheme();

  useLayoutEffect(() => {
    const host = root.current;
    if (!host) return;
    const montaje = nuevoMontaje();
    const html = document.documentElement;
    if (!host.hasChildNodes()) host.innerHTML = HIPERESFERA_MARKUP;
    montaje.signal.addEventListener("abort", () => {
      host.replaceChildren();
      for (const key of ["tab", "cero", "motor"]) delete html.dataset[key];
      html.classList.remove("mgt-listo");
    });
    /* Lee colores y medidas de sus estilos: sin ellos no puede empezar. */
    void Promise.all([import("@/logic/hiperesfera/arranque.js"), stylesheetsLoaded()])
      .then(([{ arrancarHiperesfera }]) => arrancarHiperesfera(montaje))
      .catch((error) => {
        if (montaje.signal.aborted) return;
        montaje.detener();
        console.error("No se pudo iniciar MGT", error);
      });
    return montaje.detener;
  }, []);

  return (
    <>
      <ViewTransition name="semantyk-marca" share="stays">
        <Link id="inicio" href="/" className={buttonClass({ iconOnly: true })} data-tip="Inicio" aria-label="Inicio">
          <Isotipo />
        </Link>
      </ViewTransition>
      <PiecesTheme className="ajustes" />
      {/* Al llegar no: tarda en estar listo, y entonces se enfoca solo. */}
      <ViewTransition enter="none" update="none">
        <div
          ref={root}
          className="mgt-root"
          dangerouslySetInnerHTML={{ __html: HIPERESFERA_MARKUP }}
        />
      </ViewTransition>
    </>
  );
}
