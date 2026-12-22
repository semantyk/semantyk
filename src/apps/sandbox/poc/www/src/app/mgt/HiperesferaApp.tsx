"use client";

import { useLayoutEffect, useRef, ViewTransition } from "react";
import { useRouter } from "next/navigation";
import { Isotipo } from "@/ux/components/atoms/Isotipo";
import { HIPERESFERA_MARKUP } from "@/logic/hiperesfera/markup";
import { nuevoMontaje } from "../../../../mgt/src/logic/vivo.js";
import { aplicaTemaMgt } from "./tema";

export function HiperesferaApp() {
  const root = useRef<HTMLDivElement>(null);
  const inicio = useRef<HTMLButtonElement>(null);
  const router = useRouter();

  useLayoutEffect(() => {
    const host = root.current;
    if (!host) return;
    const montaje = nuevoMontaje();
    const html = document.documentElement;
    aplicaTemaMgt();
    inicio.current?.style.removeProperty("opacity");
    if (!host.hasChildNodes()) host.innerHTML = HIPERESFERA_MARKUP;
    montaje.signal.addEventListener("abort", () => {
      host.replaceChildren();
      html.classList.remove("claro");
      for (const key of ["tema", "tab", "cero", "motor"]) delete html.dataset[key];
      html.style.removeProperty("--dis");
      html.style.removeProperty("--apa");
      html.classList.remove("mgt-listo");
    });
    router.prefetch("/");
    void import("@/logic/hiperesfera/arranque.js")
      .then(({ arrancarHiperesfera }) => arrancarHiperesfera(montaje))
      .catch((error) => {
        if (montaje.signal.aborted) return;
        montaje.detener();
        if (inicio.current) inicio.current.style.opacity = "1";
        console.error("No se pudo iniciar MGT", error);
      });
    return montaje.detener;
  }, [router]);

  return (
    <>
      <ViewTransition name="semantyk-marca">
        <button
          ref={inicio}
          id="inicio"
          className="ic"
          type="button"
          data-tip="Inicio"
          aria-label="Inicio"
          onClick={() => router.push("/")}
        >
          <Isotipo />
        </button>
      </ViewTransition>
      {/* Sin ViewTransition: overflow:hidden aísla el frost. */}
      <div
        ref={root}
        className="mgt-root"
        dangerouslySetInnerHTML={{ __html: HIPERESFERA_MARKUP }}
      />
    </>
  );
}
