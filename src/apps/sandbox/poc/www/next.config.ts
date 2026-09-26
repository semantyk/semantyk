import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  transpilePackages: ["@semantyk/ux"],
  agentRules: false,
};

export default nextConfig;
