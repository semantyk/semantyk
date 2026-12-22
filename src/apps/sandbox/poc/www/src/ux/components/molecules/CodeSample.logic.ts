/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `CodeSample.logic.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `CodeSample.logic.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-12-20 01:16

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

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

export type CodeRole = "comment" | "storage" | "keyword" | "operator" | "name" | "string" | "punct";

export type CodeToken = { text: string; role?: CodeRole };

const RULES: [RegExp, CodeRole | undefined][] = [
  [/^\/\/.*/, "comment"],
  [/^`(?:\\.|[^`])*`/, "string"],
  [/^'(?:\\.|[^'])*'/, "string"],
  [/^"(?:\\.|[^"])*"/, "string"],
  [/^(?:class|const|constructor)\b/, "storage"],
  [/^return\b/, "keyword"],
  [/^(?:new|console|log)\b/, "operator"],
  [/^(?:Mandala|saludar)\b/, "name"],
  [/^[{}()[\].,;=]/, "punct"],
  [/^\s+/, undefined],
  [/^[A-Za-z_]\w*/, undefined],
];

/** Parte una línea del ejemplo en tokens con rol de color. */
export function highlightLine(line: string): CodeToken[] {
  const tokens: CodeToken[] = [];
  let rest = line;

  while (rest) {
    const rule = RULES.find(([pattern]) => pattern.test(rest));
    if (!rule) {
      tokens.push({ text: rest[0] });
      rest = rest.slice(1);
      continue;
    }
    const text = rest.match(rule[0])?.[0] ?? rest[0];
    tokens.push(rule[1] ? { text, role: rule[1] } : { text });
    rest = rest.slice(text.length);
  }

  return tokens;
}

export const LINES = SOURCE.split("\n").map(highlightLine);
