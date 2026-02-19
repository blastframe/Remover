# Remover (macOS setup + app packaging)

## One-time setup on a Mac

```bash
./scripts/setup_macos.sh
```

This installs Homebrew dependencies (`python@3.14`, `python-tk@3.14`), creates `.venv`, and installs Python packages.

## Run the GUI

```bash
python3 remover_gui.py
```

The GUI lets you:

- choose a root folder,
- type the exact directory name to remove,
- see a live preview (updated on each keystroke) of all matching paths,
- apply deletion for all previewed matches.

The script auto-switches into the local `.venv` when executed directly.

## Build a macOS app (.app)

```bash
./scripts/build_app.sh
```

Output: `dist/Remover.app` (built with PyInstaller)

## Install app to Applications

```bash
./scripts/install_app.sh
```

Output: `/Applications/Remover.app`

## Custom app icon

1. Put a 1024x1024 PNG at `assets/logo-1024.png` (replace the placeholder).
2. Generate `.icns`:

```bash
./scripts/make_icns.sh assets/logo-1024.png
```

If you do not provide a PNG, `build_app.sh` generates a placeholder icon automatically.
