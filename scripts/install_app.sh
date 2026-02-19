#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
APP_PATH="$PROJECT_ROOT/dist/Remover.app"

if [[ ! -d "$APP_PATH" ]]; then
  "$PROJECT_ROOT/scripts/build_app.sh"
fi

cp -R "$APP_PATH" /Applications/

echo "Installed /Applications/Remover.app"
