#!/usr/bin/env python3
"""
wcag_audit.py — Zero-dependency Python WCAG 2.2 luminance & contrast matrix auditor.

Usage:
  python3 wcag_audit.py --tokens tokens.json --format md
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List, Optional


def rel_luminance(hex_color: str) -> float:
    h = hex_color.strip().lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Expected 6-digit hex color, got {hex_color!r}")
    channels = []
    for i in (0, 2, 4):
        c = int(h[i : i + 2], 16) / 255.0
        channels.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = rel_luminance(fg), rel_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def grade_contrast(ratio: float) -> str:
    if ratio >= 7.0:
        return "AAA"
    if ratio >= 4.5:
        return "AA"
    if ratio >= 3.0:
        return "AA_LARGE"
    return "FAIL"


def audit_palette(tokens: Dict[str, str], min_ratio: float = 4.5) -> Dict[str, object]:
    pairs: List[Dict[str, object]] = []
    passing = 0
    for fg_name, fg_hex in tokens.items():
        for bg_name, bg_hex in tokens.items():
            if fg_name == bg_name:
                continue
            r = contrast_ratio(fg_hex, bg_hex)
            ok = r >= min_ratio
            if ok:
                passing += 1
            pairs.append({
                "fg": fg_name,
                "fg_hex": fg_hex,
                "bg": bg_name,
                "bg_hex": bg_hex,
                "ratio": r,
                "grade": grade_contrast(r),
                "passes_target": ok,
            })
    return {"total_pairs": len(pairs), "passing_pairs": passing, "min_ratio": min_ratio, "pairs": pairs}


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Audit color token pairs for WCAG 2.2 contrast compliance.")
    ap.add_argument("--tokens", required=True, type=Path, help="JSON map of token_name -> #rrggbb")
    ap.add_argument("--min", type=float, default=4.5)
    ap.add_argument("--format", choices=("json", "md"), default="md")
    args = ap.parse_args(argv)
    tokens = json.loads(args.tokens.read_text(encoding="utf-8"))
    report = audit_palette(tokens, args.min)
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(f"# WCAG 2.2 Contrast Audit ({report['passing_pairs']}/{report['total_pairs']} pairs >= {args.min}:1)\n")
        print("| Foreground | Background | Ratio | Grade |")
        print("| :--- | :--- | ---: | :--- |")
        for p in sorted(report["pairs"], key=lambda x: x["ratio"], reverse=True):
            print(f"| `{p['fg']}` ({p['fg_hex']}) | `{p['bg']}` ({p['bg_hex']}) | {p['ratio']:.2f}:1 | `{p['grade']}` |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
