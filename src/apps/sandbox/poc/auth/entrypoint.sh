#!/bin/sh
set -eu

: "${AUTH_EMAIL:?}"
: "${AUTH_PASSWORD:?}"

node -e '
  const fs = require("fs");
  const account = {
    email: process.env.AUTH_EMAIL,
    password: process.env.AUTH_PASSWORD,
  };
  if (process.env.SEED_POD) {
    for (const key of ["SEED_WEBID", "SEED_ISSUER", "SEED_NAME"]) {
      if (!process.env[key]) {
        console.error(key + " is required when SEED_POD is set");
        process.exit(1);
      }
    }
    account.pods = [{
      name: process.env.SEED_POD,
      settings: {
        webId: process.env.SEED_WEBID,
        oidcIssuer: process.env.SEED_ISSUER,
        name: process.env.SEED_NAME,
        email: process.env.AUTH_EMAIL,
        linkStorage: true,
      },
    }];
  }
  fs.writeFileSync("/tmp/accounts.json", JSON.stringify([account]));
'

export CSS_SEED_CONFIG=/tmp/accounts.json
exec node bin/server.js
