import type { ReactNode } from "react";
import "@semantyk/ux/styles/index.styles.css";
import "@tabler/icons-webfont/dist/tabler-icons.min.css";
import { MGT_STYLE } from "./estilos";

export const metadata = {
  title: "MGT• Semantyk",
};

export default function MgtLayout({ children }: { children: ReactNode }) {
  return (
    <>
      <link rel="stylesheet" href={MGT_STYLE} />
      {children}
    </>
  );
}
