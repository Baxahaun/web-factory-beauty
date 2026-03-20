#!/usr/bin/env python3
"""
generate_prompt.py — Ensambla el prompt one-shot final desde el BusinessProfile,
los design tokens seleccionados y el template.

Uso: python generate_prompt.py <profile.json> <output_prompt.md> [--auto-tokens]

Flags:
  --auto-tokens: Derivar tokens automáticamente desde el brand identity del perfil
"""

import hashlib
import json
import os
import random
import sys
from datetime import datetime
from pathlib import Path


# --- Design Token Options ---

LAYOUT_OPTIONS = [
    "editorial-scroll", "card-mosaic", "split-hero", "full-bleed-gallery",
    "minimal-centered", "asymmetric-grid", "parallax-sections", "stacked-panels",
]
HERO_OPTIONS = [
    "video-background", "image-carousel", "split-image-text",
    "gradient-overlay", "text-only-bold", "interactive-before-after",
]
NAV_OPTIONS = [
    "sticky-minimal", "hamburger-fullscreen", "sidebar-fixed",
    "top-bar-transparent", "bottom-nav-mobile-first",
]
GALLERY_OPTIONS = [
    "masonry-grid", "horizontal-scroll", "lightbox-tiles",
    "before-after-slider", "instagram-feed-embed", "curated-carousel",
]
COLOR_METHODS = ["brand-direct", "brand-analogous", "brand-complementary", "mood-board-derived"]
TYPOGRAPHY_OPTIONS = [
    "playfair-source", "cormorant-montserrat", "dm-serif-inter",
    "fraunces-outfit", "clash-display-satoshi", "instrument-serif-geist",
    "bebas-work-sans", "abril-lato", "space-grotesk-cabinet", "lora-nunito",
]
TEXTURE_OPTIONS = [
    "grain-overlay", "glassmorphism-cards", "soft-shadows", "line-art-borders",
    "gradient-blobs", "noise-texture", "paper-texture", "none",
]
TRANSITION_OPTIONS = [
    "sharp-cuts", "diagonal-dividers", "wave-dividers", "overlap-sections", "fade-spacing",
]
ANIMATION_OPTIONS = ["none-static", "subtle-fade", "scroll-reveal", "playful-bounce"]
SOCIAL_PROOF_OPTIONS = [
    "testimonial-carousel", "review-grid", "google-rating-badge", "instagram-wall",
]

# --- Derivation Maps ---

STYLE_MAP = {
    "moderno": {"layout": ["split-hero", "stacked-panels"], "hero": ["split-image-text"], "typo": ["dm-serif-inter", "clash-display-satoshi"], "animation": "subtle-fade"},
    "clasico": {"layout": ["editorial-scroll"], "hero": ["image-carousel"], "typo": ["playfair-source", "cormorant-montserrat"], "animation": "none-static"},
    "edgy": {"layout": ["asymmetric-grid"], "hero": ["text-only-bold"], "typo": ["clash-display-satoshi", "space-grotesk-cabinet"], "animation": "playful-bounce"},
    "minimalista": {"layout": ["minimal-centered"], "hero": ["gradient-overlay"], "typo": ["instrument-serif-geist", "dm-serif-inter"], "animation": "subtle-fade"},
    "glamuroso": {"layout": ["editorial-scroll", "full-bleed-gallery"], "hero": ["video-background"], "typo": ["cormorant-montserrat", "abril-lato"], "animation": "scroll-reveal"},
    "natural": {"layout": ["minimal-centered", "stacked-panels"], "hero": ["split-image-text"], "typo": ["fraunces-outfit", "lora-nunito"], "animation": "subtle-fade"},
    "industrial": {"layout": ["split-hero", "asymmetric-grid"], "hero": ["text-only-bold"], "typo": ["bebas-work-sans", "space-grotesk-cabinet"], "animation": "none-static"},
    "vintage": {"layout": ["editorial-scroll"], "hero": ["image-carousel"], "typo": ["playfair-source", "abril-lato"], "animation": "none-static"},
    "boho": {"layout": ["full-bleed-gallery"], "hero": ["image-carousel"], "typo": ["fraunces-outfit", "lora-nunito"], "animation": "scroll-reveal"},
}

TONE_MAP = {
    "profesional": {"texture": ["soft-shadows", "none"], "social_proof": "google-rating-badge", "transitions": "sharp-cuts"},
    "cercano": {"texture": ["soft-shadows"], "social_proof": "testimonial-carousel", "transitions": "fade-spacing"},
    "divertido": {"texture": ["gradient-blobs"], "social_proof": "instagram-wall", "transitions": "wave-dividers"},
    "lujoso": {"texture": ["glassmorphism-cards", "grain-overlay"], "social_proof": "testimonial-carousel", "transitions": "overlap-sections"},
    "casual": {"texture": ["none"], "social_proof": "instagram-wall", "transitions": "fade-spacing"},
    "tecnico": {"texture": ["none"], "social_proof": "google-rating-badge", "transitions": "sharp-cuts"},
    "inspiracional": {"texture": ["gradient-blobs", "grain-overlay"], "social_proof": "review-grid", "transitions": "wave-dividers"},
}

# --- Incompatibilities ---

INCOMPATIBLE_PAIRS = [
    ("parallax-sections", "playful-bounce"),
    ("minimal-centered", "grain-overlay"),
    ("text-only-bold", "none-static"),
    ("editorial-scroll", "bottom-nav-mobile-first"),
    ("video-background", "playful-bounce"),
    ("glassmorphism-cards", "paper-texture"),
    ("bebas-work-sans", "gradient-blobs"),
]


def compute_hash(tokens: dict) -> str:
    """Genera hash de la combinación de tokens."""
    hashable = {k: v for k, v in tokens.items() if k not in ["color_derivation", "combination_hash"]}
    canonical = json.dumps(hashable, sort_keys=True)
    return hashlib.sha256(canonical.encode()).hexdigest()[:10]


def check_compatibility(tokens: dict) -> list[tuple[str, str]]:
    """Detecta pares incompatibles en los tokens seleccionados."""
    all_values = set()
    all_values.add(tokens.get("layout_archetype", ""))
    all_values.add(tokens.get("hero_pattern", ""))
    all_values.add(tokens.get("animation_personality", ""))
    all_values.add(tokens.get("nav_style", ""))
    all_values.add(tokens.get("typography_pairing", ""))
    for t in tokens.get("texture_effects", []):
        all_values.add(t)

    conflicts = []
    for a, b in INCOMPATIBLE_PAIRS:
        if a in all_values and b in all_values:
            conflicts.append((a, b))
    return conflicts


def resolve_incompatibilities(tokens: dict, rng: random.Random) -> dict:
    """Resuelve conflictos reemplazando el segundo token del par."""
    conflicts = check_compatibility(tokens)
    for _a, b in conflicts:
        # Buscar qué campo contiene b y reemplazar
        if tokens.get("animation_personality") == b:
            options = [x for x in ANIMATION_OPTIONS if x != b]
            tokens["animation_personality"] = rng.choice(options)
        elif b in tokens.get("texture_effects", []):
            tokens["texture_effects"] = [x for x in tokens["texture_effects"] if x != b]
        elif tokens.get("nav_style") == b:
            options = [x for x in NAV_OPTIONS if x != b]
            tokens["nav_style"] = rng.choice(options)
    return tokens


def select_tokens(profile: dict) -> dict:
    """Selecciona design tokens basándose en el brand identity del perfil."""
    brand = profile.get("brand", {})
    style = brand.get("visual_style", "moderno")
    tone = brand.get("tone_of_voice", "profesional")
    segment = brand.get("segment_palette", "unisex")

    # Seed for reproducibility but uniqueness
    seed = hash(profile.get("meta", {}).get("profile_id", str(datetime.now())))
    rng = random.Random(seed)

    style_prefs = STYLE_MAP.get(style, STYLE_MAP["moderno"])
    tone_prefs = TONE_MAP.get(tone, TONE_MAP["profesional"])

    tokens = {
        "layout_archetype": rng.choice(style_prefs["layout"]),
        "hero_pattern": rng.choice(style_prefs["hero"]),
        "nav_style": rng.choice(NAV_OPTIONS),
        "gallery_treatment": rng.choice(GALLERY_OPTIONS),
        "color_derivation": "brand-direct" if brand.get("colors", {}).get("primary") else "mood-board-derived",
        "typography_pairing": rng.choice(style_prefs["typo"]),
        "texture_effects": [rng.choice(tone_prefs["texture"])],
        "section_transitions": tone_prefs["transitions"],
        "animation_personality": style_prefs["animation"],
        "social_proof_layout": tone_prefs["social_proof"],
    }

    # Resolve incompatibilities
    tokens = resolve_incompatibilities(tokens, rng)

    # Collision check against registry
    registry_path = Path(__file__).resolve().parent.parent / ".registry" / "generated-hashes.json"
    existing_hashes = set()
    if registry_path.exists():
        with open(registry_path, "r") as f:
            registry = json.load(f)
            existing_hashes = {e["hash"] for e in registry.get("entries", [])}

    token_hash = compute_hash(tokens)
    attempts = 0
    while token_hash in existing_hashes and attempts < 50:
        # Re-roll non-brand tokens
        tokens["layout_archetype"] = rng.choice(LAYOUT_OPTIONS)
        tokens["hero_pattern"] = rng.choice(HERO_OPTIONS)
        tokens["nav_style"] = rng.choice(NAV_OPTIONS)
        tokens["gallery_treatment"] = rng.choice(GALLERY_OPTIONS)
        tokens = resolve_incompatibilities(tokens, rng)
        token_hash = compute_hash(tokens)
        attempts += 1

    tokens["combination_hash"] = token_hash
    return tokens


def register_combination(tokens: dict, business_name: str) -> None:
    """Registra la combinación en el archivo de hashes."""
    registry_path = Path(__file__).resolve().parent.parent / ".registry" / "generated-hashes.json"
    registry_path.parent.mkdir(parents=True, exist_ok=True)

    if registry_path.exists():
        with open(registry_path, "r") as f:
            registry = json.load(f)
    else:
        registry = {"version": "1.0", "entries": []}

    registry["entries"].append({
        "hash": tokens["combination_hash"],
        "business_name": business_name,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "tokens": tokens,
    })

    with open(registry_path, "w") as f:
        json.dump(registry, f, ensure_ascii=False, indent=2)


def generate_prompt(profile_path: str, output_path: str, auto_tokens: bool = True) -> None:
    """Pipeline principal: carga perfil, selecciona tokens, ensambla prompt."""
    with open(profile_path, "r", encoding="utf-8") as f:
        profile = json.load(f)

    # Select or use existing tokens
    if auto_tokens or "design_tokens" not in profile:
        tokens = select_tokens(profile)
        profile["design_tokens"] = tokens
    else:
        tokens = profile["design_tokens"]

    # Build the prompt (simplified — the actual prompt is assembled by the skill
    # using the template from references/prompt-template.md with the profile data)
    tier = profile.get("recommended_tier", {}).get("tier", 1)
    name = profile.get("identity", {}).get("name", "Unknown")

    prompt_header = f"""# Brief de Proyecto: {name}
# Generado: {datetime.now().strftime('%Y-%m-%d %H:%M')}
# Tier: {tier}
# Design Hash: {tokens.get('combination_hash', 'N/A')}
# Tokens: {json.dumps(tokens, ensure_ascii=False)}
"""

    # Write prompt file
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(prompt_header)
        f.write("\n")
        f.write(f"Profile data:\n```json\n{json.dumps(profile, ensure_ascii=False, indent=2)}\n```\n")

    # Register combination
    register_combination(tokens, name)

    print(f"Prompt generated: {output_path}")
    print(f"Design hash: {tokens.get('combination_hash')}")
    print(f"Tier: {tier}")
    print(f"Layout: {tokens.get('layout_archetype')}")
    print(f"Hero: {tokens.get('hero_pattern')}")
    print(f"Typography: {tokens.get('typography_pairing')}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python generate_prompt.py <profile.json> <output.md> [--auto-tokens]")
        sys.exit(1)

    profile_path = sys.argv[1]
    output_path = sys.argv[2]
    auto_tokens = "--auto-tokens" in sys.argv

    generate_prompt(profile_path, output_path, auto_tokens)
