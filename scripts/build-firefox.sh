#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
bash "$root/scripts/prepare-firefox.sh"
cd "$root/.work/firefox"
node node_modules/typescript/bin/tsc --noEmit
node node_modules/vite/bin/vite.js build --config vite.firefox.config.ts --mode firefox
node node_modules/vite/bin/vite.js build --config vite.firefox.config.ts --mode firefox-content
cp src/firefox/manifest.json LICENSE dist-firefox/
mkdir -p "$root/dist"
python3 "$root/scripts/package-firefox.py" dist-firefox "$root/dist/radix-firefox-connector-stokenet.xpi"
