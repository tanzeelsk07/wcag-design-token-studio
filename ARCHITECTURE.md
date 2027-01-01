# Architecture — WCAG 2.2 Design Token Studio

## System Overview
`wcag-design-token-studio` separates pure domain logic (`src/token_studio/`) from I/O adapters, reporters, and the zero-build companion browser UI (`index.html`).

```mermaid
flowchart LR
  T["tokens.json"] --> L["luminance.py / contrast"]
  L --> F["suggest_passing_fg()"]
  T --> C["simulate_cvd()"]
  T --> E["exporters (CSS/SCSS/TW/XML/W3C)"]
```

## Module Boundaries
- **Domain & Models:** Typed dataclasses with zero I/O side effects so rules stay deterministically unit-testable.
- **CLI Layer (`cli.py`):** Argument parsing, exit codes, and multi-format report dispatch.
- **Reporters:** Self-contained formatters outputting JSON, Markdown, CSV, or standalone HTML without external runtime packages.
