#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if ! command -v brew >/dev/null 2>&1; then
  echo "Homebrew is required. Install it first: https://brew.sh"
  exit 1
fi

if [[ -f "$PROJECT_ROOT/Brewfile" ]]; then
  brew bundle --file "$PROJECT_ROOT/Brewfile"
fi

PY_BIN="$(brew --prefix)/opt/python@3.14/bin/python3.14"
if [[ ! -x "$PY_BIN" ]]; then
  echo "Expected Python binary not found: $PY_BIN"
  exit 1
fi

if [[ ! -d "$PROJECT_ROOT/.venv" ]]; then
  "$PY_BIN" -m venv "$PROJECT_ROOT/.venv"
fi

"$PROJECT_ROOT/.venv/bin/python" -m pip install --upgrade pip
"$PROJECT_ROOT/.venv/bin/pip" install -r "$PROJECT_ROOT/requirements-macos.txt"

"$PROJECT_ROOT/.venv/bin/python" - <<'PY'
import tkinter as tk
print(f"tkinter OK (Tk {tk.TkVersion})")
PY

echo "Setup complete. Run app with: python3 remover_gui.py"
