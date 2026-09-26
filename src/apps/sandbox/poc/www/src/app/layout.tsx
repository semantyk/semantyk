import type { Viewport } from "next";
import type { ReactNode } from "react";
import Script from "next/script";
import { DARK_SCHEME_QUERY } from "@semantyk/ux/lib/theme";
import { SHELL_BORDERS_KEY } from "@/ux/lib/shell-borders";

// Routes that don't load @semantyk/ux/styles (e.g. `/`) have no CSS color-scheme.
export const viewport: Viewport = {
  colorScheme: "light dark",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: ReactNode;
}>) {
  return (
    <html lang="es" data-theme="light" suppressHydrationWarning>
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link
          rel="preconnect"
          href="https://fonts.gstatic.com"
          crossOrigin=""
        />
        <link
          href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400..700;1,400..700&family=Plus+Jakarta+Sans:ital,wght@0,200;0,300;0,400;0,500;0,600;0,700;0,800;1,200;1,300;1,400;1,500;1,600;1,700;1,800&family=DM+Mono:ital,wght@0,300;0,400;0,500;1,300;1,400;1,500&display=swap"
          rel="stylesheet"
        />
      </head>
      <body>
        <Script id="semantyk-ux-theme" strategy="beforeInteractive">
          {`(function(){try{var dark=window.matchMedia(${JSON.stringify(DARK_SCHEME_QUERY)}).matches;var r=document.documentElement;r.dataset.theme=dark?"dark":"light";r.classList.toggle("dark",dark);if(sessionStorage.getItem(${JSON.stringify(SHELL_BORDERS_KEY)})==="off"){r.dataset.shellBorders="off";}}catch(e){}})();`}
        </Script>
        {children}
      </body>
    </html>
  );
}
