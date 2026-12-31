"use client";

import Link from "next/link";
import { useSelectedLayoutSegment } from "next/navigation";
import { ViewTransition, type ReactNode } from "react";
import { GradualBlur } from "@semantyk/ux/components/atoms/GradualBlur/GradualBlur";
import { PiecesNavbar } from "@/ux/components/molecules/PiecesNavbar";
import { useSavedTheme } from "@/ux/lib/use-theme";
import "./PiecesPage.styles.css";

type PiecesPageProps = {
  navbar?: boolean;
  children?: ReactNode;
};

/** Lo que se difumina la página al llegar a la orilla de la ventana. */
const EDGE = { level: 48, tint: 100 };

/** Página de la v0.4: tema guardado, barra, contenido y pie. */
export function PiecesPage({ navbar = true, children }: PiecesPageProps) {
  useSavedTheme();
  const page = useSelectedLayoutSegment();

  return (
    /* Al pasar a otra cambia completa, con sus orillas; la barra, que está en las dos, se queda. */
    <ViewTransition key={page} update="none">
      <div className="pieces">
        {navbar && (
          <>
            <GradualBlur {...EDGE} direction="to top" className="pieces-blur-top" />
            <GradualBlur {...EDGE} edge="end" layers={5} className="pieces-blur-bottom" />
            <PiecesNavbar />
          </>
        )}
        {children}
        <footer>
          <Link href="/" className="interactive interactive--text">Semantyk</Link>&nbsp; © &nbsp;{new Date().getFullYear()}
        </footer>
      </div>
    </ViewTransition>
  );
}
