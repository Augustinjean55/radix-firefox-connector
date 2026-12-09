#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
bash "$root/scripts/prepare-firefox.sh"
cd "$root/.work/firefox"
version="${FIREFOX_BUILD_VERSION:-$(node -p "require('$root/package.json').version")}"
# Update the upstream UI version only during bundling. Keep the patched
# worktree reproducible for subsequent prepare/build invocations.
backup="$(mktemp)"
cp package.json "$backup"
trap 'cp "$backup" package.json; rm -f "$backup"' EXIT
node - "$version" <<'JS'
const fs = require('node:fs')
const version = process.argv[2]
if (!/^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$/.test(version)) throw Error('Invalid Firefox build version')
const p = JSON.parse(fs.readFileSync('package.json', 'utf8'))
p.version = version
fs.writeFileSync('package.json', JSON.stringify(p, null, 2) + '\n')
JS
node node_modules/typescript/bin/tsc --noEmit
node node_modules/vite/bin/vite.js build --config vite.firefox.config.ts --mode firefox
node node_modules/vite/bin/vite.js build --config vite.firefox.config.ts --mode firefox-content
cp src/firefox/manifest.json LICENSE dist-firefox/
node - "$version" <<'JS'
const fs = require('node:fs')
const path = 'dist-firefox/manifest.json'
const manifest = JSON.parse(fs.readFileSync(path, 'utf8'))
manifest.version = process.argv[2]
fs.writeFileSync(path, JSON.stringify(manifest, null, 2) + '\n')
JS
mkdir -p "$root/dist"
python3 "$root/scripts/package-firefox.py" dist-firefox "$root/dist/radix-firefox-connector-stokenet.xpi"
