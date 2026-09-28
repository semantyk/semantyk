/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `ux.test.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the global UX specification requirements.

@created: 2026-08-30 01:51
@modified: 2026-09-24 11:20

@since: 0.1.0-alpha.6
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import { expect, workspaceRoot } from "@semantyk/test";
import { describe, test } from "bun:test";
import { existsSync, readdirSync, statSync } from "node:fs";
import { basename, relative, resolve } from "node:path";

const ATOMIC = ["atoms", "molecules", "organisms", "pages", "templates"] as const;

/** PascalCase component: `Button.tsx` */
const COMPONENT = /^[A-Z][A-Za-z0-9]*\.tsx$/;
/** Companions: `Button.logic.ts` | `Button.hook.ts` | `Button.styles.css` */
const LOGIC = /^[A-Z][A-Za-z0-9]*\.logic\.ts$/;
const HOOK = /^[A-Z][A-Za-z0-9]*\.hook\.ts$/;
const STYLES = /^[A-Z][A-Za-z0-9]*\.styles\.css$/;

function listFiles(dir: string, found: string[] = []) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    if (entry.name.startsWith(".")) continue;
    const path = resolve(dir, entry.name);
    if (entry.isDirectory()) listFiles(path, found);
    else found.push(path);
  }
  return found;
}

function listUxModules(dir = resolve(workspaceRoot, "src"), found: string[] = []) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    if (!entry.isDirectory() || entry.name.startsWith(".")) continue;
    if (entry.name === "node_modules") continue;
    const path = resolve(dir, entry.name);
    if (entry.name === "ux") found.push(path);
    else listUxModules(path, found);
  }
  return found;
}

function componentsDir(ux: string) {
  const nested = resolve(ux, "src/components");
  return existsSync(nested) ? nested : resolve(ux, "components");
}

function companionTsx(path: string, suffix: RegExp) {
  return path.replace(suffix, ".tsx");
}

describe("UX", () => {
  describe("REQ.F.a7e2b — DEBE tener una arquitectura de componentes atómicos", () => {
    test("REQ.F.b8f3c — DEBE contener la carpeta `components`", () => {
      const modules = listUxModules();
      expect(modules.length).toBeGreaterThan(0);
      for (const ux of modules) {
        const components = componentsDir(ux);
        expect(existsSync(components), relative(workspaceRoot, ux)).toBe(true);
        expect(statSync(components).isDirectory()).toBe(true);
      }
    });

    for (const tier of ATOMIC) {
      test(`REQ.F — DEBE contener el módulo \`${tier}\``, () => {
        for (const ux of listUxModules()) {
          const dir = resolve(componentsDir(ux), tier);
          expect(existsSync(dir), relative(workspaceRoot, ux)).toBe(true);
          expect(statSync(dir).isDirectory()).toBe(true);
        }
      });
    }
  });

  test("REQ.F.9d41b — Cada componente DEBE tener un archivo PascalCase `{Nombre}.tsx`", () => {
    for (const ux of listUxModules()) {
      const components = componentsDir(ux);
      if (!existsSync(components)) continue;
      for (const path of listFiles(components)) {
        const name = basename(path);
        const id = relative(workspaceRoot, path);

        if (LOGIC.test(name) || HOOK.test(name)) {
          expect(existsSync(companionTsx(path, /\.(logic|hook)\.ts$/)), id).toBe(
            true,
          );
          continue;
        }
        if (STYLES.test(name)) {
          expect(existsSync(companionTsx(path, /\.styles\.css$/)), id).toBe(true);
          continue;
        }
        expect(COMPONENT.test(name), id).toBe(true);
      }
    }
  });

  test("REQ.F.4e8a2 — Cada componente PUEDE tener `{Nombre}.logic.ts`", () => {
    for (const ux of listUxModules()) {
      const components = componentsDir(ux);
      if (!existsSync(components)) continue;
      for (const path of listFiles(components)) {
        const name = basename(path);
        if (!name.endsWith(".logic.ts")) continue;
        expect(LOGIC.test(name), relative(workspaceRoot, path)).toBe(true);
      }
    }
  });

  test("REQ.F.6b3c1 — Cada componente PUEDE tener `{Nombre}.hook.ts`", () => {
    for (const ux of listUxModules()) {
      const components = componentsDir(ux);
      if (!existsSync(components)) continue;
      for (const path of listFiles(components)) {
        const name = basename(path);
        if (!name.endsWith(".hook.ts")) continue;
        expect(HOOK.test(name), relative(workspaceRoot, path)).toBe(true);
      }
    }
  });

  test("REQ.F.7c4d2 — Cada componente PUEDE tener `{Nombre}.styles.css`", () => {
    for (const ux of listUxModules()) {
      const components = componentsDir(ux);
      if (!existsSync(components)) continue;
      for (const path of listFiles(components)) {
        const name = basename(path);
        if (!name.endsWith(".styles.css")) continue;
        expect(STYLES.test(name), relative(workspaceRoot, path)).toBe(true);
      }
    }
  });
});
