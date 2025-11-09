import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  images: {
    domains: ["github.com", "avatars.githubusercontent.com"],
  },
  env: {
    GITHUB_ORG_NAME: process.env.GITHUB_ORG_NAME,
    GITHUB_ACCESS_TOKEN: process.env.GITHUB_ACCESS_TOKEN,
    SLACK_WEBHOOK_URL: process.env.SLACK_WEBHOOK_URL,
    CODECLERK_BACKEND_URL: process.env.CODECLERK_BACKEND_URL,
  },
};

export default nextConfig;
