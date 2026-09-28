/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `CodeSample.logic.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `CodeSample.logic.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import { type Monaco } from "@/ux/lib/monaco";

export const SOURCE = `// mandala.js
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

export const LANGUAGE = "sample";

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

export function registerLanguage(monaco: Monaco) {
  if (languageRegistered) return;
  monaco.languages.register({ id: LANGUAGE });
  monaco.languages.setMonarchTokensProvider(LANGUAGE, TOKENIZER);
  languageRegistered = true;
}
