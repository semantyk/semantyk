"use client";

import { ViewTransition, type ReactNode } from "react";
import { useGoBack } from "@/ux/lib/use-go-back";
import "./PiecesOverlay.styles.css";

type PiecesOverlayProps = { "aria-label": string; children: ReactNode };

/** Bloquea la página de atrás y toma el foco; al cerrarse, la libera y regresa el foco a donde estaba. */
function open(dialog: HTMLDialogElement) {
  const page = document.querySelector<HTMLElement>(".pieces")!;
  const previous = document.activeElement as HTMLElement;
  dialog.show();
  dialog.focus();
  page.inert = true;
  return () => {
    page.inert = false;
    previous.focus({ preventScroll: true });
  };
}

/** Una página que se abre encima de otra, sobre el vidrio. */
export function PiecesOverlay(props: PiecesOverlayProps) {
  const goBack = useGoBack();

  return (
    <ViewTransition enter="overlay" exit="overlay" update="none">
      <dialog
        ref={open}
        tabIndex={-1}
        className="pieces-overlay"
        onKeyDown={({ key }) => key === "Escape" && goBack()}
        {...props}
      />
    </ViewTransition>
  );
}

/** El vidrio que deja ver, difuminada, la página de atrás. Va antes de lo que se abre. */
export function PiecesGlass() {
  return <div className="pieces-glass" />;
}
