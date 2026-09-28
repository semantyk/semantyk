/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `monaco.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `monaco.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import { cssHex } from "@/ux/lib/color";

const CDN = "https://cdn.jsdelivr.net/npm/monaco-editor@0.52.2/min/vs";
const THEME = "semantyk";

const TONES = {
  light: {
    bg: "--card",
    fg: "--gray-13",
    line: "--gray-10",
    comment: "--gray-7",
    storage: "--ochre-dark",
    keyword: "--terracotta-dark",
    operator: "--rust-dark",
    name: "--gray-10",
    string: "--moss-dark",
    punct: "--gray-9",
  },
  dark: {
    bg: "--ink",
    fg: "--linen-light",
    line: "--gray-9",
    comment: "--gray-12",
    storage: "--ochre-light",
    keyword: "--terracotta-light",
    operator: "--rust-light",
    name: "--gray-9",
    string: "--moss-light",
    punct: "--gray-10",
  },
} as const;

const TOKEN_ROLES = {
  "": "fg",
  comment: "comment",
  storage: "storage",
  keyword: "keyword",
  operator: "operator",
  name: "name",
  string: "string",
  delimiter: "punct",
} as const;

const HIDDEN_COLORS = [
  "editor.lineHighlightBackground",
  "editor.lineHighlightBorder",
  "editorBracketMatch.background",
  "editorBracketMatch.border",
];

export type MonacoEditor = {
  dispose: () => void;
};

export type Monaco = {
  editor: {
    create: (el: HTMLElement, options: object) => MonacoEditor;
    defineTheme: (name: string, theme: object) => void;
    setTheme: (name: string) => void;
  };
  languages: {
    register: (lang: { id: string }) => void;
    setMonarchTokensProvider: (id: string, provider: object) => void;
  };
};

declare global {
  interface Window {
    monaco?: Monaco;
    require?: {
      config: (value: { paths: { vs: string } }) => void;
      (deps: string[], ready: () => void): void;
    };
    MonacoEnvironment?: { getWorkerUrl: () => string };
  }
}

type Mode = keyof typeof TONES;
type Palette = Record<keyof (typeof TONES)[Mode] | "selection" | "selectionIdle", string>;

function resolvePalette(mode: Mode): Palette {
  const tokens = TONES[mode];
  const mix = (amount: string) =>
    cssHex(`color-mix(in oklch, var(--primary) ${amount}, var(${tokens.bg}))`);
  return {
    ...(Object.fromEntries(
      Object.entries(tokens).map(([role, token]) => [role, cssHex(`var(${token})`)]),
    ) as Record<keyof typeof tokens, string>),
    selection: mix("var(--emphasis)"),
    selectionIdle: mix("calc(var(--emphasis) / 2)"),
  };
}

function defineTheme(monaco: Monaco, mode: Mode) {
  const color = resolvePalette(mode);
  monaco.editor.defineTheme(THEME, {
    base: mode === "dark" ? "vs-dark" : "vs",
    inherit: false,
    rules: Object.entries(TOKEN_ROLES).map(([token, role]) => ({ token, foreground: color[role] })),
    colors: {
      "editor.background": "#00000000",
      "editor.foreground": `#${color.fg}`,
      "editorLineNumber.foreground": `#${color.line}`,
      "editorLineNumber.activeForeground": `#${color.fg}`,
      "editorGutter.background": "#00000000",
      "editorIndentGuide.background1": `#${color.punct}66`,
      "editorIndentGuide.activeBackground1": `#${color.punct}`,
      "editorGutter.foldingControlForeground": `#${color.line}`,
      "editor.selectionBackground": `#${color.selection}`,
      "editor.inactiveSelectionBackground": `#${color.selectionIdle}`,
      "editorCursor.foreground": `#${color.fg}`,
      ...Object.fromEntries(HIDDEN_COLORS.map((key) => [key, "#00000000"])),
    },
  });
  monaco.editor.setTheme(THEME);
}

/** Re-resolves the editor theme from the page `data-theme`. */
export function syncMonacoTheme() {
  const monaco = window.monaco;
  if (!monaco) return;
  defineTheme(monaco, document.documentElement.dataset.theme === "dark" ? "dark" : "light");
}

let loading: Promise<Monaco> | null = null;

/** Loads Monaco from the CDN once (AMD loader) and applies the page theme. */
export function loadMonaco(): Promise<Monaco> {
  if (window.monaco) return Promise.resolve(window.monaco);
  if (loading) return loading;

  loading = new Promise<Monaco>((resolve, reject) => {
    const fail = (error?: unknown) => {
      loading = null;
      reject(error instanceof Error ? error : new Error("Monaco no cargó"));
    };
    const style = document.createElement("link");
    style.rel = "stylesheet";
    style.href = `${CDN}/editor/editor.main.css`;
    document.head.appendChild(style);

    const script = document.createElement("script");
    script.src = `${CDN}/loader.js`;
    script.onerror = () => fail();
    script.onload = () => {
      const req = window.require;
      if (!req) return fail();
      req.config({ paths: { vs: CDN } });
      window.MonacoEnvironment = {
        getWorkerUrl: () =>
          `data:text/javascript,${encodeURIComponent(
            `self.MonacoEnvironment={baseUrl:'${CDN}/'};importScripts('${CDN}/base/worker/workerMain.js');`,
          )}`,
      };
      req(["vs/editor/editor.main"], () => {
        const monaco = window.monaco;
        if (!monaco) return fail();
        try {
          syncMonacoTheme();
          resolve(monaco);
        } catch (error) {
          fail(error);
        }
      });
    };
    document.head.appendChild(script);
  });

  return loading;
}
