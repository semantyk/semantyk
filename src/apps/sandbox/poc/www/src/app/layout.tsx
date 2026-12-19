import type { Viewport } from "next";
import type { ReactNode } from "react";
import Script from "next/script";
import { aplicaTemaMgt } from "./mgt/tema";
import "./marca.css";

// Carga completa; en navegación cliente lo aplica HiperesferaApp.
const MGT_ARRANQUE = `if (location.pathname === "/mgt" || location.pathname.startsWith("/mgt/")) (${aplicaTemaMgt})();`;

// Pinta /identity con la elección guardada antes del primer frame.
const IDENTITY_TEMA = `(function(){try{var p=location.pathname;if(p!=="/identity"&&p.indexOf("/identity/")!==0)return;var t=localStorage.getItem("semantyk-theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}catch(e){}})();`;

// Routes that don't load @semantyk/ux/styles have no CSS color-scheme.
export const viewport: Viewport = {
  colorScheme: "light dark",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: ReactNode;
}>) {
  return (
    <html lang="es" suppressHydrationWarning>
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link
          rel="preconnect"
          href="https://fonts.gstatic.com"
          crossOrigin=""
        />
        <link
          href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400..700;1,400..700&family=Plus+Jakarta+Sans:ital,wght@0,200;0,300;0,400;0,500;0,600;0,700;0,800;1,200;1,300;1,400;1,500&family=DM+Mono:ital,wght@0,300;0,400;0,500;1,300;1,400;1,500&display=swap"
          rel="stylesheet"
        />
        <Script id="mgt-arranque" strategy="beforeInteractive">
          {MGT_ARRANQUE}
        </Script>
        <script
          id="identity-tema"
          dangerouslySetInnerHTML={{ __html: IDENTITY_TEMA }}
        />
      </head>
      <body>{children}</body>
    </html>
  );
}
