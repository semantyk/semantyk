#!/bin/sh
set -eu

: "${AUTH_EMAIL:?}"
: "${AUTH_PASSWORD:?}"

node -e '
  const fs = require("fs");
  fs.writeFileSync("/tmp/accounts.json", JSON.stringify([{
    email: process.env.AUTH_EMAIL,
    password: process.env.AUTH_PASSWORD,
    pods: [{ name: "semantyk" }],
  }]));
'

exec node bin/server.js --seedConfig /tmp/accounts.json
