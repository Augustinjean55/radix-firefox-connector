#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
upstream="$root/.work/upstream"
work="$root/.work/firefox"
patch="$root/patches/firefox.patch"
revision="$(cat "$root/upstream.lock")"

if [[ ! -d "$upstream" ]] || [[ "$(git -C "$upstream" rev-parse HEAD)" != "$revision" ]]; then
  echo 'Run npm run prepare:upstream to check out upstream.lock.' >&2
  exit 1
fi
if [[ ! -e "$work" ]]; then
  git -C "$upstream" worktree add --detach "$work" "$revision"
fi
if [[ "$(git -C "$work" rev-parse HEAD)" != "$revision" ]]; then
  echo "The Firefox worktree must be at $revision." >&2
  exit 1
fi
if ! git -C "$work" apply --reverse --check "$patch" 2>/dev/null; then
  git -C "$work" apply --check "$patch"
  git -C "$work" apply "$patch"
fi
cp "$root/patches/package-lock.firefox.json" "$work/package-lock.json"
cp "$root/src/"{internal-transport,message-client-adapter}.mjs "$work/src/firefox/"
echo "Prepared Firefox worktree at $work"
