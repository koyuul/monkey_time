import gc
import sys

import lvgl as lv


def _color(rgb_hex):
    # Both Linux SDL and ESP32 ST7796 expect BGR byte order here,
    # so Red and Blue channels are swapped (0xRRGGBB -> 0xBBGGRR).
    r = (rgb_hex >> 16) & 0xFF
    g = (rgb_hex >> 8) & 0xFF
    b = rgb_hex & 0xFF
    rgb_hex = (b << 16) | (g << 8) | r
    return lv.color_hex(rgb_hex)


COLORS = {
    "terracotta": _color(0xB5552D),
    "ivory": _color(0xF2EBE1),
    "forest": _color(0x3C4A3B),
    "slate": _color(0x1D1D1B),
    "ash": _color(0xCFCFC9)
}

PALETTES = {
    "LIGHT_MODE": {
        "BACKGROUND": COLORS["ivory"],
        "NEUTRAL": COLORS["slate"],
        "NEUTRAL_MUTED": COLORS["ash"],
        "ACCENT": COLORS["terracotta"],
        "STATUS": COLORS["forest"],
    },
    "DARK_MODE": {
        "BACKGROUND": COLORS["slate"],
        "NEUTRAL": COLORS["ivory"],
        "ACCENT": COLORS["terracotta"],
        "STATUS": COLORS["forest"],
    },
}

_USE_BUILTIN_FONTS = False

_FONT_SPECS = {
    "space_mono_lg": ("K:space_mono_104.bin", "font_montserrat_48"),
    "space_sans_serif_sm": ("K:space_sans_serif_16.bin", "font_montserrat_16"),
    "space_sans_serif_md": ("K:space_sans_serif_24.bin", "font_montserrat_24"),
}

_FONTS = None


def _load_binfont(path, fallback_name):
    if _USE_BUILTIN_FONTS:
        return getattr(lv, fallback_name, None) or getattr(lv, "font_montserrat_14", None)
    try:
        return lv.binfont_create(path)
    except (MemoryError, OSError) as err:
        print(f"Failed to load font {path}: {err}; using fallback")
        return getattr(lv, fallback_name, None) or getattr(lv, "font_montserrat_14", None)


def get_fonts():
    """Load and cache theme fonts once (call after LVGL and K: fs are initialized)."""
    global _FONTS
    if _FONTS is None:
        gc.collect()
        _FONTS = {
            name: _load_binfont(path, fallback)
            for name, (path, fallback) in _FONT_SPECS.items()
        }
    return _FONTS