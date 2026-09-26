"use client";

import { useEffect, useRef } from "react";
import { loadMonaco, syncMonacoTheme, type Monaco, type MonacoEditor } from "@/ux/lib/monaco";

const SOURCE = `// mandala.js
class Mandala {
  constructor(nombre) {
    this.nombre = nombre;
  }
  saludar() {
    return \`Hola, \${this.nombre}\`;
  }
}
const app = new Mandala('Mundo');
console.log(app.saludar());`;

const LANGUAGE = "sample";

/** Tokenizer tailored to SOURCE: every token maps to a theme role. */
const TOKENIZER = {
  tokenizer: {
    root: [
      [/\/\/.*$/, "comment"],
      [/`/, "string", "@template"],
      [/'[^']*'/, "string"],
      [/"[^"]*"/, "string"],
      [/\b(class|const|constructor)\b/, "storage"],
      [/\breturn\b/, "keyword"],
      [/\b(new|console|log)\b/, "operator"],
      [/\b(Mandala|saludar)\b/, "name"],
      [/[{}()[\].,;]/, "delimiter"],
      [/=/, "operator"],
      [/\s+/, "white"],
      [/[A-Za-z_]\w*/, ""],
    ],
    template: [
      [/\$\{/, "delimiter", "@expr"],
      [/`/, "string", "@pop"],
      [/[^`$]+/, "string"],
    ],
    expr: [[/\}/, "delimiter", "@pop"], { include: "root" }],
  },
};

let languageRegistered = false;

function registerLanguage(monaco: Monaco) {
  if (languageRegistered) return;
  monaco.languages.register({ id: LANGUAGE });
  monaco.languages.setMonarchTokensProvider(LANGUAGE, TOKENIZER);
  languageRegistered = true;
}

export function CodeSample() {
  const frame = useRef<HTMLDivElement>(null);
  const host = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const box = frame.current;
    const el = host.current;
    if (!box || !el) return;
    let editor: MonacoEditor | undefined;
    let cancelled = false;
    const style = getComputedStyle(el);
    const fontFamily = style.fontFamily;
    const fontSize = parseFloat(style.fontSize);
    const lineHeight = parseFloat(style.lineHeight);
    const padding = () => {
      const pad = parseFloat(style.getPropertyValue("--code-pad"));
      return { top: pad, bottom: pad };
    };

    loadMonaco()
      .then((monaco) => {
        if (cancelled) return;
        registerLanguage(monaco);
        const instance = monaco.editor.create(el, {
          value: SOURCE,
          language: LANGUAGE,
          readOnly: true,
          domReadOnly: true,
          automaticLayout: true,
          fontFamily,
          fontSize,
          lineHeight,
          padding: padding(),
          minimap: { enabled: false },
          wordWrap: "on",
          scrollBeyondLastLine: false,
          overviewRulerLanes: 0,
          foldingStrategy: "indentation",
          showFoldingControls: "always",
          renderLineHighlight: "none",
          selectionHighlight: false,
          occurrencesHighlight: "off",
          contextmenu: false,
          scrollbar: { vertical: "hidden", horizontal: "hidden", handleMouseWheel: false },
        });
        editor = instance;
        const fit = () => box.style.setProperty("--code-h", `${instance.getContentHeight()}px`);
        instance.onDidContentSizeChange(fit);
        // --code-pad is fluid: re-read it on every automaticLayout pass.
        instance.onDidLayoutChange(() => instance.updateOptions({ padding: padding() }));
        fit();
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

  return (
    <div ref={frame} className="type-code">
      <pre className="type-code-measure" aria-hidden="true">
        {SOURCE}
      </pre>
      <div ref={host} className="type-code-editor" />
    </div>
  );
}
