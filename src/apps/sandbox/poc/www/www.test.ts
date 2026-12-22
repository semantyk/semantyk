/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `www.test.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the www product specification requirements under poc.

@created: 2026-09-01 17:35
@modified: 2026-12-21 09:50

@since: 0.1.0-alpha.42
@version: 0.1.0-alpha.42

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import { expect, workspace } from "@semantyk/test";
import { describe, test } from "bun:test";
import { existsSync, statSync } from "node:fs";
import { resolve } from "node:path";
import { isValidElement } from "react";
import { camaraInicial, rot, unrot } from "../mgt/src/logic/camara";
import {
  cuentaVentana, fogDe, lodEfectivo, ventanaReticula,
} from "../mgt/src/logic/reticula";
import { HiperesferaApp } from "./src/app/mgt/HiperesferaApp";
import MgtPage from "./src/app/mgt/page";

const here = import.meta.dir;
const project = await workspace.readJson<{
  name?: string;
  targets?: Record<string, { command?: string }>;
}>("src/apps/sandbox/poc/www/project.json");

describe("WWW", () => {
  test("REQ.F.c4e8a — DEBE corresponder al sitio web en semantyk.com", () => {
    expect(import.meta.dirname).toMatch(/[/\\]www$/);
  });

  test("REQ.F.2d8f1 — DEBE declarar su proyecto nx en `project.json`", () => {
    expect(existsSync(resolve(here, "project.json"))).toBe(true);
    expect(project.name).toBe("@semantyk/www");
  });

  test("REQ.F.6a1c3 — DEBE declarar los targets `build`, `dev`, `start` y `test` en nx", () => {
    for (const target of ["build", "dev", "start", "test"] as const) {
      expect(project.targets?.[target]?.command).toBeDefined();
    }
    expect(project.targets?.build?.command).toMatch(/\bnext build\b/);
    expect(project.targets?.dev?.command).toMatch(/\bnext dev\b/);
    expect(project.targets?.start?.command).toMatch(/\bnext start\b/);
    expect(project.targets?.test?.command).toMatch(/\bbun test\b/);
  });

  test("REQ.F.7c4e2 — DEBE contener el código fuente en `src`", () => {
    const src = resolve(here, "src");
    expect(existsSync(src)).toBe(true);
    expect(statSync(src).isDirectory()).toBe(true);
  });

  test("REQ.F.8d5f3 — DEBE contener los módulos `app`, `ux` y `logic` dentro de `src`", () => {
    for (const name of ["app", "ux", "logic"] as const) {
      const dir = resolve(here, "src", name);
      expect(existsSync(dir)).toBe(true);
      expect(statSync(dir).isDirectory()).toBe(true);
    }
  });

  test("REQ.F.e2190 — DEBE exponer el BFF en `src/app/api`", () => {
    const api = resolve(here, "src/app/api");
    expect(existsSync(api)).toBe(true);
    expect(statSync(api).isDirectory()).toBe(true);
  });

  describe("REQ.F.3376e — DEBE montar la hiperesfera en `src/app/mgt`", () => {
    test("la página devuelve la aplicación y resuelve sus imports locales diferidos", async () => {
      const route = resolve(here, "src/app/mgt/page.tsx");
      expect(statSync(route).isFile()).toBe(true);
      const page = MgtPage();
      expect(isValidElement(page)).toBe(true);
      expect(page.type).toBe(HiperesferaApp);
      const build = await Bun.build({ entrypoints: [route], target: "browser", packages: "external" });
      expect(build.success).toBe(true);
    });

    test("la cámara combina ambos giros y recupera el punto original", () => {
      const cam = { ...camaraInicial(), yaw: Math.PI / 2, pitch: Math.PI / 2 };
      const p = rot(cam, [1, 2, 3]);
      [-2, -3, 1].forEach((v, i) => expect(p[i]).toBeCloseTo(v));
      const original = unrot(cam, p);
      [1, 2, 3].forEach((v, i) => expect(original[i]).toBeCloseTo(v));
    });

    test.each([0, 1, 2, 3, 4])("retícula %iD: paneo, zoom y ventana GPU", (d) => {
      const inicial = { ...camaraInicial(), d, faz: d === 2 };
      const base = { ...inicial, yaw: 0, pitch: 0 };
      for (const zoom of [0.5, 2]) {
        const cam = { ...base, zoom, panX: 1200, panY: -300 };
        const centrada = ventanaReticula(d, { ...base, zoom });
        const v = ventanaReticula(d, cam);
        expect([v.ni > 1, v.nj > 1, v.nk > 1]).toEqual([d >= 1, d >= 3, d >= 2]);
        expect(cuentaVentana(v)).toBe(cuentaVentana(centrada));
        if (d === 0) expect(cuentaVentana(v)).toBe(1);
        else expect(v.i0).toBeLessThan(centrada.i0);
      }

      for (const cam of [
        { ...inicial, zoom: 0.5 },
        { ...inicial, zoom: 1.5, focal: true, panX: 155, panY: -95 },
      ]) {
        const L = lodEfectivo(d, cam);
        const v = ventanaReticula(d, cam, L);
        expect(cuentaVentana(v)).toBeGreaterThan(0);
        expect(L.uf).toBeGreaterThan(0);
        const fog = fogDe(d, cam, L);
        if (d > 0) expect(fog.far).toBeGreaterThan(fog.near);
        expect(Number.isFinite(fog.centro[0]) && Number.isFinite(fog.centro[2])).toBe(true);
      }
    });
  });
});
