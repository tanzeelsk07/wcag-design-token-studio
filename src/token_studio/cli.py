from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import List, Optional
from .engine import contrast_ratio, export_tokens, simulate_cvd, suggest_passing_fg


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="token-studio", description="Audit, auto-fix, simulate CVD, and export color design tokens.")
    ap.add_argument("--tokens", required=True, type=Path)
    ap.add_argument("--export", choices=("css", "scss", "tailwind", "w3c", "android_xml"))
    ap.add_argument("--fix-fg", nargs=2, metavar=("FG", "BG"))
    ap.add_argument("--cvd", choices=("deuteranopia", "protanopia", "tritanopia"))
    args = ap.parse_args(argv)
    tokens = json.loads(args.tokens.read_text(encoding="utf-8"))
    if args.fix_fg:
        fg, bg = args.fix_fg
        print(suggest_passing_fg(fg, bg, 4.5))
        return 0
    if args.cvd:
        tokens = {k: simulate_cvd(v, args.cvd) for k, v in tokens.items()}
    if args.export:
        print(export_tokens(tokens, args.export), end="")
        return 0
    print(json.dumps({f"{a}/{b}": contrast_ratio(va, vb) for a, va in tokens.items() for b, vb in tokens.items() if a != b}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
