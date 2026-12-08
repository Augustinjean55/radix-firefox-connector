#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REV="$(tr -d '\r\n' < "$ROOT/upstream.lock")"
[[ "$REV" =~ ^[0-9a-f]{40}$ ]] || { echo "Invalid upstream commit" >&2; exit 1; }
WORK="$ROOT/.work/upstream"
mkdir -p "$ROOT/.work"
if [[ ! -e "$WORK" ]]; then
  git clone --no-checkout https://github.com/radixdlt/connector-extension.git "$WORK"
  git -C "$WORK" fetch --no-tags origin "$REV"
  git -C "$WORK" checkout --detach "$REV"
else
  [[ -d "$WORK/.git" ]] || { echo "Not an upstream Git workspace" >&2; exit 1; }
  [[ "$(git -C "$WORK" remote get-url origin)" == "https://github.com/radixdlt/connector-extension.git" ]] || { echo "Unexpected upstream remote" >&2; exit 1; }
  if [[ -n "$(git -C "$WORK" status --porcelain --untracked-files=normal)" ]]; then
    echo "Upstream workspace has changes. Move or clean it manually before preparing again." >&2
    exit 1
  fi
  git -C "$WORK" fetch --no-tags origin "$REV"
  git -C "$WORK" checkout --detach "$REV"
fi
test "$(git -C "$WORK" rev-parse HEAD)" = "$REV"
echo "Prepared pinned upstream at $WORK"
