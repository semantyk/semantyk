import type { ReactNode } from "react";
// Va primero: define el orden de capas que usan los componentes.
import "@semantyk/ux/styles/index.styles.css";
import { PiecesGlass } from "@/ux/components/templates/PiecesOverlay";
import { PiecesPage } from "@/ux/components/templates/PiecesPage";

export default function SiteLayout({ children, modal }: { children: ReactNode; modal: ReactNode }) {
  return (
    <>
      <PiecesPage>{children}</PiecesPage>
      <PiecesGlass />
      {modal}
    </>
  );
}
