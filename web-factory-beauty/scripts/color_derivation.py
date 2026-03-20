#!/usr/bin/env python3
"""
color_derivation.py — Deriva una paleta completa de colores desde la identidad de marca.
Garantiza contraste WCAG AA (4.5:1) en las combinaciones texto/fondo.

Uso: python color_derivation.py <primary_hex> <method> [segment]
  method: brand-direct | brand-analogous | brand-complementary | mood-board-derived
  segment: femenino | masculino | unisex (optional, influences defaults)

Output: JSON con paleta completa (primary, secondary, accent, background, text, muted, border)
"""

import json
import sys
import colorsys


def hex_to_hsl(hex_color: str) -> tuple[float, float, float]:
    """Convierte hex a HSL (h: 0-360, s: 0-1, l: 0-1)."""
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i : i + 2], 16) / 255.0 for i in (0, 2, 4))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h * 360, s, l


def hsl_to_hex(h: float, s: float, l: float) -> str:
    """Convierte HSL a hex."""
    h = (h % 360) / 360
    s = max(0, min(1, s))
    l = max(0, min(1, l))
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}"


def relative_luminance(hex_color: str) -> float:
    """Calcula luminancia relativa según WCAG."""
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i : i + 2], 16) / 255.0 for i in (0, 2, 4))

    def linearize(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * linearize(r) + 0.7152 * linearize(g) + 0.0722 * linearize(b)


def contrast_ratio(color1: str, color2: str) -> float:
    """Calcula ratio de contraste entre dos colores (WCAG)."""
    l1 = relative_luminance(color1)
    l2 = relative_luminance(color2)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def ensure_contrast(text_color: str, bg_color: str, min_ratio: float = 4.5) -> str:
    """Ajusta el color de texto para garantizar contraste mínimo contra el fondo."""
    if contrast_ratio(text_color, bg_color) >= min_ratio:
        return text_color

    h, s, l = hex_to_hsl(text_color)
    bg_luminance = relative_luminance(bg_color)

    # Si fondo es claro, oscurecer texto; si fondo es oscuro, aclarar texto
    if bg_luminance > 0.5:
        # Oscurecer progresivamente
        while l > 0.05:
            l -= 0.05
            candidate = hsl_to_hex(h, s, l)
            if contrast_ratio(candidate, bg_color) >= min_ratio:
                return candidate
        return "#1a1a1a"
    else:
        # Aclarar progresivamente
        while l < 0.95:
            l += 0.05
            candidate = hsl_to_hex(h, s, l)
            if contrast_ratio(candidate, bg_color) >= min_ratio:
                return candidate
        return "#fafafa"


def derive_palette(
    primary_hex: str,
    method: str = "brand-direct",
    secondary_hex: str | None = None,
    accent_hex: str | None = None,
    segment: str = "unisex",
) -> dict:
    """Deriva paleta completa desde color primario."""

    h, s, l = hex_to_hsl(primary_hex)

    if method == "brand-direct":
        secondary = secondary_hex or hsl_to_hex(h, s * 0.6, l * 0.7)
        accent = accent_hex or hsl_to_hex((h + 30) % 360, s, l)

    elif method == "brand-analogous":
        secondary = secondary_hex or hsl_to_hex((h + 15) % 360, s * 0.8, l)
        accent = accent_hex or hsl_to_hex((h - 15) % 360, s, l * 0.9)

    elif method == "brand-complementary":
        secondary = secondary_hex or hsl_to_hex((h + 180) % 360, s * 0.5, l)
        accent = accent_hex or hsl_to_hex((h + 180) % 360, s * 0.7, l * 0.8)

    elif method == "mood-board-derived":
        # Para mood-board, usar los colores proporcionados o defaults por segmento
        if segment == "femenino":
            secondary = secondary_hex or "#E8A0B4"
            accent = accent_hex or "#C9A87C"
        elif segment == "masculino":
            secondary = secondary_hex or "#4A4A4A"
            accent = accent_hex or "#C8A951"
        else:
            secondary = secondary_hex or "#C4B8AC"
            accent = accent_hex or "#8B6F47"
    else:
        secondary = secondary_hex or hsl_to_hex(h, s * 0.6, l * 0.7)
        accent = accent_hex or hsl_to_hex((h + 30) % 360, s, l)

    # Background y text según segmento
    if segment == "masculino":
        background = "#1a1a1a"
        text = "#fafafa"
        muted = "#6b6b6b"
        border = "#333333"
    else:
        background = "#fefcf6" if segment == "femenino" else "#fafaf8"
        text = "#3d2b1f" if segment == "femenino" else "#333333"
        muted = "#9ca3af"
        border = "#e5e7eb"

    # Garantizar contraste WCAG AA
    text = ensure_contrast(text, background, 4.5)

    palette = {
        "primary": primary_hex,
        "secondary": secondary,
        "accent": accent,
        "background": background,
        "text": text,
        "muted": muted,
        "border": border,
        "method": method,
        "segment": segment,
        "wcag_contrast": {
            "text_on_bg": round(contrast_ratio(text, background), 2),
            "primary_on_bg": round(contrast_ratio(primary_hex, background), 2),
        },
    }

    return palette


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python color_derivation.py <primary_hex> <method> [segment]")
        print("  method: brand-direct | brand-analogous | brand-complementary | mood-board-derived")
        print("  segment: femenino | masculino | unisex")
        sys.exit(1)

    primary = sys.argv[1]
    method = sys.argv[2]
    segment = sys.argv[3] if len(sys.argv) > 3 else "unisex"

    palette = derive_palette(primary, method, segment=segment)
    print(json.dumps(palette, ensure_ascii=False, indent=2))
