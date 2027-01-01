from __future__ import annotations
from typing import Dict, List, Tuple


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    h = hex_color.strip().lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Expected 6-digit hex, got {hex_color!r}")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{max(0, min(255, r)):02x}{max(0, min(255, g)):02x}{max(0, min(255, b)):02x}"


def rel_luminance(hex_color: str) -> float:
    r, g, b = hex_to_rgb(hex_color)
    def lin(c: int) -> float:
        v = c / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = rel_luminance(fg), rel_luminance(bg)
    return round((max(l1, l2) + 0.05) / (min(l1, l2) + 0.05), 2)


def suggest_passing_fg(fg: str, bg: str, target: float = 4.5) -> str:
    if contrast_ratio(fg, bg) >= target:
        return fg
    r, g, b = hex_to_rgb(fg)
    lighten = rel_luminance(bg) < 0.5
    for step in range(1, 21):
        f = step / 20.0
        nr = int(r + (255 - r) * f) if lighten else int(r * (1 - f))
        ng = int(g + (255 - g) * f) if lighten else int(g * (1 - f))
        nb = int(b + (255 - b) * f) if lighten else int(b * (1 - f))
        cand = rgb_to_hex(nr, ng, nb)
        if contrast_ratio(cand, bg) >= target:
            return cand
    return "#ffffff" if lighten else "#000000"


def export_tokens(tokens: Dict[str, str], fmt: str) -> str:
    if fmt == "css":
        return ":root {\n" + "\n".join(f"  --color-{k}: {v};" for k, v in tokens.items()) + "\n}\n"
    if fmt == "scss":
        return "\n".join(f"$color-{k}: {v};" for k, v in tokens.items()) + "\n"
    if fmt == "tailwind":
        return "@theme {\n" + "\n".join(f"  --color-{k}: {v};" for k, v in tokens.items()) + "\n}\n"
    if fmt == "android_xml":
        return "<resources>\n" + "\n".join(f'  <color name="{k}">{v}</color>' for k, v in tokens.items()) + "\n</resources>\n"
    import json
    return json.dumps({k: {"$value": v, "$type": "color"} for k, v in tokens.items()}, indent=2) + "\n"


def simulate_cvd(hex_color: str, mode: str) -> str:
    matrices = {
        "deuteranopia": (0.625, 0.375, 0.0, 0.7, 0.3, 0.0, 0.0, 0.3, 0.7),
        "protanopia": (0.567, 0.433, 0.0, 0.558, 0.442, 0.0, 0.0, 0.242, 0.758),
        "tritanopia": (0.95, 0.05, 0.0, 0.0, 0.433, 0.567, 0.0, 0.475, 0.525),
    }
    m = matrices.get(mode.lower())
    if not m:
        return hex_color
    r, g, b = hex_to_rgb(hex_color)
    return rgb_to_hex(
        int(r * m[0] + g * m[1] + b * m[2]),
        int(r * m[3] + g * m[4] + b * m[5]),
        int(r * m[6] + g * m[7] + b * m[8]),
    )
