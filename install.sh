#!/usr/bin/env bash
set -euo pipefail

REPO="$(cd "$(dirname "$0")" && pwd)"
TARGET="$HOME/.config/herdr-app"

mkdir -p "$TARGET/layouts" "$TARGET/mods"

cp "$REPO/layouts/personal.json" "$TARGET/layouts/personal.json"
cp "$REPO/keys.json" "$TARGET/keys.json"
cp "$REPO/settings.json" "$TARGET/settings.json"

for dir in "$REPO/mods"/*/; do
  name="$(basename "$dir")"
  rm -rf "$TARGET/mods/$name"
  cp -R "$dir" "$TARGET/mods/$name"
done

echo "Installed Herdr layout, mods, keys.json, and settings.json into $TARGET"

if command -v herdr-app >/dev/null 2>&1; then
  herdr-app do layout.switch --name personal 2>/dev/null || \
    echo "Start Herdr and run: herdr-app do layout.switch --name personal"
fi
