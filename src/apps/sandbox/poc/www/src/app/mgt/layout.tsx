import type { ReactNode } from "react";

export const metadata = {
  title: "MGT• Semantyk",
};

export default function MgtLayout({ children }: { children: ReactNode }) {
  return (
    <>
      <link rel="stylesheet" href="/mgt/hiperesfera.css?v=ux-alineado-2" />
      <link
        rel="stylesheet"
        href="https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@3.59.0/dist/tabler-icons.min.css"
      />
      {children}
    </>
  );
}
