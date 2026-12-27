# T3 Code Theme for Orca

[English](README.md) · [简体中文](README.zh-CN.md)

Neutral dark and light app and terminal themes for [Orca](https://github.com/stablyai/orca), designed for high contrast and zero color cast.

> **Disclaimer:** This is an **unofficial theme inspired by T3 Code**. It is not affiliated with, endorsed by, or maintained by T3 Code.

## Preview

![T3 Code Theme for Orca preview](assets/preview.png)

## What's included

This is a data-only plugin (`execution: "data"`) — no code runs and no extra permissions are requested.

| Type | Name | File |
| :--- | :--- | :--- |
| App theme (dark) | T3 Code Dark | `themes/dark.json` |
| App theme (light) | T3 Code Light | `themes/light.json` |
| Terminal theme (dark) | T3 Code Dark | `terminal/dark.json` |
| Terminal theme (light) | T3 Code Light | `terminal/light.json` |

### Highlights

- **Dark mode:** True black background (`#000000`), layered neutral grays for sidebars and cards, muted text contrast, and readable blue links (`#8fb8ff`).
- **Light mode:** Clean white background (`#ffffff`), soft neutral gray surfaces and borders, dark charcoal text (`#171717`), and crisp blue links (`#2563eb`).
- **Matching terminal palettes:** Full 16-color ANSI palettes tuned for both dark and light modes.

## Requirements

- Orca `>= 1.4.246`

## Installation

### From Orca Store

Once listed in the Orca Store, search for **T3 Code Theme** (`gomez5757`) and install it directly from Orca.

### From GitHub (CLI)

```sh
orca plugin install https://github.com/gomez5757/orca-plugin-t3-code-theme
```

### From a local clone (development)

```sh
git clone https://github.com/gomez5757/orca-plugin-t3-code-theme
cd orca-plugin-t3-code-theme
orca plugin validate .
orca plugin dev watch .
```

Press `Ctrl-C` to unload the development plugin when finished.

## Customization

Edit the JSON files directly to adjust any token or ANSI color:

- App theme tokens live in `themes/dark.json` and `themes/light.json`. Omitted tokens are automatically derived by Orca from `--background` and `--foreground`.
- Terminal colors live in `terminal/dark.json` and `terminal/light.json`.

A helper script, `build.py`, is also included to regenerate base theme and terminal JSON files from an OKLCH palette source:

```sh
python build.py path/to/palette.json
```

Note: The shipped theme files include small manual refinements (such as link colors, tab indicator, bold chat text, and worktree section divider) on top of the generated output. Back up your changes before re-running `build.py`.

## Validation

```sh
orca plugin validate .
orca plugin inspect .
```

## License

[MIT](LICENSE) © 2026 gomez5757

---

## Resumen en español

Tema **no oficial inspirado en T3 Code** para Orca (sin afiliación con T3 Code). Es un plugin solo de datos (`execution: "data"`), sin ejecución de código ni permisos extra.

- **Incluye:** tema de aplicación y tema de terminal en modo oscuro (**T3 Code Dark**, fondo `#000000`) y modo claro (**T3 Code Light**, fondo `#ffffff`).
- **Instalación:** desde Orca Store cuando esté publicado, o con `orca plugin install https://github.com/gomez5757/orca-plugin-t3-code-theme`.
- **Personalización:** edita directamente `themes/*.json` y `terminal/*.json` (o usa `python build.py <paleta.json>` como punto de partida; ten en cuenta que los JSON incluidos llevan ajustes manuales finos).
- **Licencia:** MIT © 2026 gomez5757.
