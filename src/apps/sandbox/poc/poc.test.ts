/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `poc.test.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the poc maturity module specification requirements.

@created: 2026-09-02 11:22
@modified: 2026-12-21 09:50

@since: 0.1.0-alpha.42
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import { expect, expectModuleSpec } from "@semantyk/test";
import { describe, test } from "bun:test";
import { existsSync, readdirSync, statSync } from "node:fs";
import { resolve } from "node:path";

const here = import.meta.dir;
const products = ["www", "knowledge", "auth"] as const;

describe("POC", () => {
  test("REQ.F.ba472 — DEBE contener el producto `www`", () => {
    const www = resolve(here, "www");
    expect(existsSync(www)).toBe(true);
    expect(statSync(www).isDirectory()).toBe(true);
  });

  test("REQ.F.ed777 — DEBE contener el producto `knowledge`", () => {
    const knowledge = resolve(here, "knowledge");
    expect(existsSync(knowledge)).toBe(true);
    expect(statSync(knowledge).isDirectory()).toBe(true);
  });

  test("REQ.F.a1b2c — DEBE contener el producto `auth`", () => {
    const auth = resolve(here, "auth");
    expect(existsSync(auth)).toBe(true);
    expect(statSync(auth).isDirectory()).toBe(true);
  });

  test("REQ.F.18bb4 — DEBE contener `mgt` con `src/data`, `src/logic`, `src/ux` y `doc`", () => {
    for (const name of [".", "src/data", "src/logic", "src/ux", "doc"]) {
      const dir = resolve(here, "mgt", name);
      expect(statSync(dir, { throwIfNoEntry: false })?.isDirectory(), dir).toBe(true);
    }
  });

  test("REQ.F.825d7 — `mgt` NO DEBE ser una app Next ni un paquete del workspace", () => {
    for (const name of [
      "package.json", "project.json", "tsconfig.json", "mgt.test.ts",
      "next.config.ts", "next-env.d.ts", "postcss.config.mjs", "src/app",
      "doc/v0.4/artefactos/hiperesfera/vendor",
    ]) {
      expect(existsSync(resolve(here, "mgt", name)), name).toBe(false);
    }
  });

  test("REQ.F.0cad8 — PUEDE contener productos; cada uno DEBE tener su especificación", () => {
    for (const name of products) {
      expectModuleSpec(resolve(here, name));
    }
    for (const entry of readdirSync(here, { withFileTypes: true })) {
      if (!entry.isDirectory() || entry.name.startsWith(".")) continue;
      if (entry.name === "mgt") continue;
      expectModuleSpec(resolve(here, entry.name));
    }
  });
});
