/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `next.config.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `next.config.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  transpilePackages: ["@semantyk/ux"],
  agentRules: false,
};

export default nextConfig;
