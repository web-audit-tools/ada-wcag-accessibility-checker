#!/usr/bin/env python3
"""Exact WCAG 2.1/2.2 relative luminance contrast ratio calculator."""

import argparse
import re


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    cleaned = value.strip().lstrip("#")
    if len(cleaned) == 3:
        cleaned = "".join(c * 2 for c in cleaned)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", cleaned):
        raise ValueError(f"Invalid hex color: {value}")
    return int(cleaned[0:2], 16), int(cleaned[2:4], 16), int(cleaned[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def channel(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1 = relative_luminance(hex_to_rgb(fg))
    l2 = relative_luminance(hex_to_rgb(bg))
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def status(ok: bool) -> str:
    return "PASS" if ok else "FAIL"


def main() -> int:
    parser = argparse.ArgumentParser(description="Check WCAG 2.2 contrast ratio between two hex colors.")
    parser.add_argument("--fg", required=True, help="Foreground text hex color (e.g. #1E293B)")
    parser.add_argument("--bg", required=True, help="Background hex color (e.g. #FFFFFF)")
    args = parser.parse_args()

    ratio = contrast_ratio(args.fg, args.bg)
    print(f"Colors: {args.fg.upper()} on {args.bg.upper()}")
    print(f"Contrast Ratio: {ratio:.2f}:1")
    print("-" * 40)
    print(f"WCAG AA  Normal Text (>=4.5:1): {status(ratio >= 4.5)}")
    print(f"WCAG AA  Large Text  (>=3.0:1): {status(ratio >= 3.0)}")
    print(f"WCAG AAA Normal Text (>=7.0:1): {status(ratio >= 7.0)}")
    print(f"WCAG AAA Large Text  (>=4.5:1): {status(ratio >= 4.5)}")
    print(f"WCAG 1.4.11 UI Comp  (>=3.0:1): {status(ratio >= 3.0)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
