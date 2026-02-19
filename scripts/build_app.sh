#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

"$PROJECT_ROOT/scripts/setup_macos.sh"

if [[ ! -f "$PROJECT_ROOT/assets/logo.svg" && ! -f "$PROJECT_ROOT/assets/logo-1024.png" ]]; then
  "$PROJECT_ROOT/.venv/bin/python" "$PROJECT_ROOT/scripts/create_placeholder_icon.py"
fi

"$PROJECT_ROOT/scripts/make_icns.sh"

for artifact_dir in "$PROJECT_ROOT/build" "$PROJECT_ROOT/dist"; do
  if [[ -d "$artifact_dir" ]]; then
    chmod -R u+w "$artifact_dir" 2>/dev/null || true
    rm -rf "$artifact_dir" 2>/dev/null || {
      echo "Warning: could not fully remove $artifact_dir, continuing build"
    }
  fi
done

"$PROJECT_ROOT/.venv/bin/pyinstaller" \
  --noconfirm \
  --clean \
  "$PROJECT_ROOT/Remover.spec"

echo "Built app at: $PROJECT_ROOT/dist/Remover.app"
