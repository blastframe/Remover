#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE_IMAGE="${1:-}"
if [[ -z "$SOURCE_IMAGE" ]]; then
  if [[ -f "$PROJECT_ROOT/assets/logo.svg" ]]; then
    SOURCE_IMAGE="$PROJECT_ROOT/assets/logo.svg"
  else
    SOURCE_IMAGE="$PROJECT_ROOT/assets/logo-1024.png"
  fi
fi

ICONSET_DIR="$PROJECT_ROOT/assets/Remover.iconset"
OUTPUT_ICNS="$PROJECT_ROOT/assets/Remover.icns"
TMP_PNG=""

if [[ ! -f "$SOURCE_IMAGE" ]]; then
  echo "Source image not found: $SOURCE_IMAGE"
  echo "Tip: generate one with scripts/create_placeholder_icon.py"
  exit 1
fi

if [[ "$SOURCE_IMAGE" == *.svg ]]; then
  TMP_PNG="$PROJECT_ROOT/assets/.logo-1024-from-svg.png"
  sips -s format png "$SOURCE_IMAGE" --out "$TMP_PNG" >/dev/null
  SOURCE_PNG="$TMP_PNG"
else
  SOURCE_PNG="$SOURCE_IMAGE"
fi

mkdir -p "$ICONSET_DIR"

sips -z 16 16     "$SOURCE_PNG" --out "$ICONSET_DIR/icon_16x16.png" >/dev/null
sips -z 32 32     "$SOURCE_PNG" --out "$ICONSET_DIR/icon_16x16@2x.png" >/dev/null
sips -z 32 32     "$SOURCE_PNG" --out "$ICONSET_DIR/icon_32x32.png" >/dev/null
sips -z 64 64     "$SOURCE_PNG" --out "$ICONSET_DIR/icon_32x32@2x.png" >/dev/null
sips -z 128 128   "$SOURCE_PNG" --out "$ICONSET_DIR/icon_128x128.png" >/dev/null
sips -z 256 256   "$SOURCE_PNG" --out "$ICONSET_DIR/icon_128x128@2x.png" >/dev/null
sips -z 256 256   "$SOURCE_PNG" --out "$ICONSET_DIR/icon_256x256.png" >/dev/null
sips -z 512 512   "$SOURCE_PNG" --out "$ICONSET_DIR/icon_256x256@2x.png" >/dev/null
sips -z 512 512   "$SOURCE_PNG" --out "$ICONSET_DIR/icon_512x512.png" >/dev/null
sips -z 1024 1024 "$SOURCE_PNG" --out "$ICONSET_DIR/icon_512x512@2x.png" >/dev/null

iconutil -c icns "$ICONSET_DIR" -o "$OUTPUT_ICNS"
rm -rf "$ICONSET_DIR"
if [[ -n "$TMP_PNG" ]]; then
  rm -f "$TMP_PNG"
fi

echo "Created $OUTPUT_ICNS"
