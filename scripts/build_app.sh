#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

"$PROJECT_ROOT/scripts/setup_macos.sh"

if [[ ! -f "$PROJECT_ROOT/assets/Remover.icns" ]]; then
  if [[ ! -f "$PROJECT_ROOT/assets/logo-1024.png" ]]; then
    "$PROJECT_ROOT/.venv/bin/python" "$PROJECT_ROOT/scripts/create_placeholder_icon.py"
  fi
  "$PROJECT_ROOT/scripts/make_icns.sh" "$PROJECT_ROOT/assets/logo-1024.png"
fi

rm -rf "$PROJECT_ROOT/build" "$PROJECT_ROOT/dist"

"$PROJECT_ROOT/.venv/bin/pyinstaller" \
  --noconfirm \
  --clean \
  "$PROJECT_ROOT/Remover.spec"

echo "Built app at: $PROJECT_ROOT/dist/Remover.app"
