# WCAG 2.2 Design Token & CVD Accessibility Studio

[![Live App](https://img.shields.io/badge/Live_App-GitHub_Pages-e8b86d?style=flat-square)](https://tanzeelsk07.github.io/wcag-design-token-studio/)

Editable color token builder with exact **N×N WCAG 2.2 contrast matrix**, live SVG colorblindness filters, and exports to **CSS `:root`**, **Tailwind v4 `@theme`**, and **W3C Design Tokens JSON** — paired with `wcag_audit.py`.

## Usage (Python CLI)
```bash
python3 -m unittest discover -s tests -v
python3 wcag_audit.py --tokens tokens.json --format md
```
