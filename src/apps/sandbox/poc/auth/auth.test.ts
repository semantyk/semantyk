/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `auth.test.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the auth product specification requirements under poc.

@created: 2026-09-23 13:40
@modified: 2026-09-28 18:45

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import { expect, workspace } from "@semantyk/test";
import { describe, test } from "bun:test";
import { existsSync } from "node:fs";
import { resolve } from "node:path";

const here = import.meta.dir;
const project = await workspace.readJson<{
  name?: string;
  targets?: Record<string, { command?: string }>;
}>("src/apps/sandbox/poc/auth/project.json");
const compose = await workspace.readYaml<{
  services?: Record<
    string,
    {
      image?: string;
      environment?: Record<string, string>;
      entrypoint?: string[];
    }
  >;
}>("src/apps/sandbox/poc/auth/compose.yaml");
const caddy = await workspace.readText("src/apps/sandbox/poc/auth/Caddyfile");
const card = await workspace.readText(
  "src/apps/sandbox/poc/auth/src/seed/pod/base/profile/card$.ttl.hbs",
);
const podAcl = await workspace.readText(
  "src/apps/sandbox/poc/auth/src/seed/pod/wac/.acl.hbs",
);
const index = await workspace.readText(
  "src/apps/sandbox/poc/auth/src/seed/index.html",
);
const layout = await workspace.readText(
  "src/apps/sandbox/poc/auth/src/seed/main.html.ejs",
);
const styles = await workspace.readText(
  "src/apps/sandbox/poc/auth/src/seed/main.css",
);
const entrypoint = await workspace.readText(
  "src/apps/sandbox/poc/auth/entrypoint.sh",
);

describe("AUTH", () => {
  test("REQ.F.a91c0 — DEBE corresponder al servidor Solid", () => {
    expect(import.meta.dirname).toMatch(/[/\\]auth$/);
  });

  test("REQ.F.b82d1 — DEBE declarar su proyecto nx en `project.json`", () => {
    expect(existsSync(resolve(here, "project.json"))).toBe(true);
    expect(project.name).toBe("@semantyk/auth");
  });

  test("REQ.F.c73e2 — DEBE declarar los targets `build`, `dev`, `start`, `stop` y `test` en nx", () => {
    for (const target of ["build", "dev", "start", "stop", "test"] as const) {
      expect(project.targets?.[target]?.command).toBeDefined();
    }
    expect(project.targets?.build?.command).toMatch(/\bdocker compose build\b/);
    expect(project.targets?.dev?.command).toMatch(/\bdocker compose up\b/);
    expect(project.targets?.start?.command).toMatch(/\bdocker compose up -d\b/);
    expect(project.targets?.stop?.command).toMatch(/\bdocker compose down\b/);
    expect(project.targets?.test?.command).toMatch(/\bbun test\b/);
  });

  test("REQ.F.d64f3 — DEBE ejecutar Community Solid Server en `auth.semantyk.com`", () => {
    expect(compose.services?.auth?.image).toBe(
      "solidproject/community-server:7.2.0",
    );
    expect(compose.services?.auth?.environment?.CSS_BASE_URL).toBe(
      "https://auth.semantyk.com/",
    );
    expect(compose.services?.data?.environment?.CSS_BASE_URL).toBe(
      "https://data.semantyk.com/",
    );
    expect(compose.services?.data?.environment?.SEED_POD).toBe("semantyk");
    expect(compose.services?.data?.environment?.SEED_WEBID).toBe(
      "https://id.semantyk.com",
    );
    expect(compose.services?.data?.environment?.SEED_ISSUER).toBe(
      "https://auth.semantyk.com/",
    );
    expect(compose.services?.data?.environment?.SEED_NAME).toBe("Semantyk");
    expect(compose.services?.id?.environment?.SEED_POD).toBe("semantyk");
    expect(compose.services?.auth?.entrypoint).toEqual([
      "sh",
      "/semantyk/entrypoint.sh",
    ]);
    expect(entrypoint).toContain("process.env.SEED_WEBID");
    expect(entrypoint).toContain("oidcIssuer: process.env.SEED_ISSUER");
    expect(entrypoint).toContain("linkStorage: true");
    expect(entrypoint).toContain("CSS_SEED_CONFIG");
  });

  test("REQ.F.e55a4 — DEBE servir la ficha del pod en `https://id.semantyk.com`", () => {
    expect(compose.services?.id?.image).toBe("caddy:2");
    expect(caddy).toContain("id.semantyk.com");
    expect(caddy).toContain("rewrite * /{$SEED_POD}/profile/card");
    expect(caddy).toContain("header_up Host data.semantyk.com");
    expect(caddy).toContain("header_up -X-Forwarded-Host");
  });

  test("REQ.F.a17c4 — DEBE mostrar Semantyk en la raíz, no la página de Community Solid Server", () => {
    expect(index).toContain("<h1>Semantyk</h1>");
    expect(index).not.toContain("Welcome to Solid");
    expect(index).toContain('href="/.account/login/password/"');
  });

  test("REQ.F.b28d5 — DEBE vestir las pantallas de cuenta como Semantyk", () => {
    expect(layout).toContain(">Semantyk</a>");
    expect(layout).not.toContain("Community Solid Server");
    expect(layout).not.toContain("solid.svg");
    expect(styles).not.toContain("--solid-purple");
  });

  test("REQ.F.f4605 — DEBE declarar el agente `https://id.semantyk.com` en la ficha", () => {
    expect(card).toContain("foaf:primaryTopic <{{webId}}>");
    expect(card).toContain("a foaf:Organization");
    expect(card).toContain("solid:oidcIssuer <{{oidcIssuer}}>");
    expect(card).toContain("pim:storage <{{base.path}}>");
    expect(card).not.toContain("https://");
    expect(podAcl).toContain("acl:agent <{{webId}}>");
    expect(podAcl).not.toContain("https://");
    expect(podAcl).not.toContain("foaf:Agent");
  });
});
