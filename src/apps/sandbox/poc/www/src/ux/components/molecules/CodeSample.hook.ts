/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `CodeSample.hook.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `CodeSample.hook.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

"use client";

import { useEffect, useRef } from "react";
import { loadMonaco, syncMonacoTheme, type MonacoEditor } from "@/ux/lib/monaco";
import { LANGUAGE, registerLanguage, SOURCE } from "./CodeSample.logic";

export function useCodeSample() {
  const host = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const el = host.current;
    if (!el) return;
    let editor: MonacoEditor | undefined;
    let cancelled = false;
    const style = getComputedStyle(el);
    const fontFamily = style.fontFamily;
    const fontSize = parseFloat(style.fontSize);
    const lineHeight = parseFloat(style.lineHeight);

    loadMonaco()
      .then((monaco) => {
        if (cancelled) return;
        registerLanguage(monaco);
        editor = monaco.editor.create(el, {
          value: SOURCE,
          language: LANGUAGE,
          readOnly: true,
          domReadOnly: true,
          automaticLayout: true,
          fontFamily,
          fontSize,
          lineHeight,
          padding: { top: 0, bottom: 0 },
          lineNumbersMinChars: 2,
          scrollBeyondLastColumn: 0,
          minimap: { enabled: false },
          wordWrap: "off",
          scrollBeyondLastLine: false,
          overviewRulerLanes: 0,
          foldingStrategy: "indentation",
          showFoldingControls: "always",
          renderLineHighlight: "none",
          selectionHighlight: false,
          occurrencesHighlight: "off",
          contextmenu: false,
          scrollbar: {
            vertical: "hidden",
            horizontal: "hidden",
            verticalScrollbarSize: 0,
            horizontalScrollbarSize: 0,
            handleMouseWheel: false,
          },
        });
      })
      .catch(() => undefined);

    const theme = new MutationObserver(syncMonacoTheme);
    theme.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

    return () => {
      cancelled = true;
      theme.disconnect();
      editor?.dispose();
    };
  }, []);

  return { host, source: SOURCE };
}
