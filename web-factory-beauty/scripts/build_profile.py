#!/usr/bin/env python3
"""
build_profile.py — Fusiona datos de múltiples fuentes en un BusinessProfile JSON validado.
Calcula el digital_maturity_score y detecta conflictos entre fuentes.

Uso: python build_profile.py <input_json_path> <output_json_path>
"""

import json
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path


def calculate_digital_maturity(profile: dict) -> dict:
    """Calcula el score de madurez digital (0-10) según la matriz definida."""
    score = 0
    breakdown = {
        "website": 0,
        "booking": 0,
        "social_platforms": 0,
        "posting_frequency": 0,
        "rating": 0,
        "review_volume": 0,
    }

    dm = profile.get("digital_maturity", {})

    # +2 si tiene web
    if dm.get("has_website", False):
        score += 2
        breakdown["website"] = 2

    # +2 si tiene booking activo
    if dm.get("has_booking_system", False):
        score += 2
        breakdown["booking"] = 2

    # +1 por plataforma social activa (max 3)
    social = profile.get("social_media", {})
    active_platforms = 0
    for platform in ["instagram", "facebook", "tiktok"]:
        if social.get(platform, {}).get("url"):
            active_platforms += 1
    social_score = min(active_platforms, 3)
    score += social_score
    breakdown["social_platforms"] = social_score

    # +1 si publica >2x/semana
    content = profile.get("content", {})
    freq = content.get("posting_frequency", "")
    if freq and _parse_frequency(freq) >= 2:
        score += 1
        breakdown["posting_frequency"] = 1

    # +1 si rating > 4.0
    reviews = profile.get("reviews", {})
    avg_rating = reviews.get("avg_rating", 0)
    if avg_rating > 4.0:
        score += 1
        breakdown["rating"] = 1

    # +1 si >50 reviews totales
    total_reviews = reviews.get("total_count", 0)
    if total_reviews > 50:
        score += 1
        breakdown["review_volume"] = 1

    score = min(score, 10)

    # Assessment text
    if score <= 3:
        assessment = "Presencia digital mínima. Necesita establecer presencia online básica. Candidato para Tier 1."
    elif score <= 6:
        assessment = "Presencia social activa pero sin sistema de conversión web. Pierde oportunidades de captación. Candidato para Tier 2."
    else:
        assessment = "Ecosistema digital activo. Necesita automatización para escalar operaciones. Candidato para Tier 3."

    return {
        "score": score,
        "has_website": dm.get("has_website", False),
        "website_quality": dm.get("website_quality", "inexistente"),
        "has_booking_system": dm.get("has_booking_system", False),
        "social_active": social_score >= 1 and breakdown["posting_frequency"] == 1,
        "seo_presence": dm.get("seo_presence", False),
        "has_google_business": bool(social.get("google_business", {}).get("url")),
        "manages_reviews": dm.get("manages_reviews", False),
        "uses_whatsapp_business": dm.get("uses_whatsapp_business", False),
        "assessment": assessment,
        "breakdown": breakdown,
    }


def _parse_frequency(freq_str: str) -> float:
    """Parsea frecuencia de publicación a posts/semana. Ej: '3/semana' -> 3, '1/día' -> 7."""
    freq_str = freq_str.lower().strip()
    try:
        if "/día" in freq_str or "/dia" in freq_str:
            return float(freq_str.split("/")[0]) * 7
        elif "/semana" in freq_str:
            return float(freq_str.split("/")[0])
        elif "/mes" in freq_str:
            return float(freq_str.split("/")[0]) / 4
        elif "irregular" in freq_str:
            return 0.5
        else:
            return 0
    except (ValueError, IndexError):
        return 0


def detect_conflicts(profile: dict) -> list[dict]:
    """Detecta datos conflictivos entre fuentes."""
    conflicts = []
    social = profile.get("social_media", {})

    # Teléfono: comparar entre fuentes
    phones = set()
    if profile.get("contact", {}).get("phone"):
        phones.add(profile["contact"]["phone"])

    for platform in ["google_business", "facebook", "instagram"]:
        platform_data = social.get(platform, {})
        if "phone" in platform_data and platform_data["phone"]:
            phones.add(platform_data["phone"])

    if len(phones) > 1:
        conflicts.append({
            "field": "contact.phone",
            "values": list(phones),
            "resolution": "Priorizar Google Business > Facebook > Instagram",
        })

    return conflicts


def ensure_meta(profile: dict) -> dict:
    """Asegura que meta existe con valores por defecto."""
    if "meta" not in profile:
        profile["meta"] = {}

    meta = profile["meta"]
    if not meta.get("profile_id"):
        meta["profile_id"] = f"bf-{datetime.now().strftime('%Y')}-{uuid.uuid4().hex[:4]}"
    if not meta.get("created_at"):
        meta["created_at"] = datetime.now(timezone.utc).isoformat()

    meta["updated_at"] = datetime.now(timezone.utc).isoformat()
    meta.setdefault("generated_sites", [])

    return profile


def infer_price_tier(profile: dict) -> str:
    """Infiere el tier de precios del negocio basándose en los servicios."""
    services = profile.get("services", {})
    categories = services.get("categories", [])

    prices = []
    for cat in categories:
        for svc in cat.get("services", []):
            if svc.get("price_min"):
                prices.append(svc["price_min"])
            if svc.get("price_max"):
                prices.append(svc["price_max"])

    if not prices:
        return "medio"

    avg_price = sum(prices) / len(prices)

    if avg_price < 20:
        return "economico"
    elif avg_price < 50:
        return "medio"
    elif avg_price < 100:
        return "premium"
    else:
        return "lujo"


def build_profile(input_path: str, output_path: str) -> None:
    """Pipeline principal: lee, enriquece, valida y escribe el perfil."""
    with open(input_path, "r", encoding="utf-8") as f:
        profile = json.load(f)

    # 1. Asegurar meta
    profile = ensure_meta(profile)

    # 2. Calcular digital maturity
    profile["digital_maturity"] = calculate_digital_maturity(profile)

    # 3. Inferir price tier si no existe
    services = profile.get("services", {})
    if not services.get("price_tier"):
        services["price_tier"] = infer_price_tier(profile)
        profile["services"] = services

    # 4. Calcular engagement rate de Instagram si hay datos
    ig = profile.get("social_media", {}).get("instagram", {})
    if ig.get("avg_likes") and ig.get("followers") and ig["followers"] > 0:
        avg_engagement = ig.get("avg_likes", 0) + ig.get("avg_comments", 0)
        ig["engagement_rate"] = round((avg_engagement / ig["followers"]) * 100, 2)

    # 5. Detectar conflictos
    conflicts = detect_conflicts(profile)
    if conflicts:
        profile["_conflicts"] = conflicts

    # 6. Actualizar fase
    profile["meta"]["phase_completed"] = 2

    # 7. Escribir output
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(profile, f, ensure_ascii=False, indent=2)

    print(f"Profile built: {output_path}")
    print(f"Digital maturity score: {profile['digital_maturity']['score']}/10")
    print(f"Price tier: {services.get('price_tier', 'unknown')}")
    if conflicts:
        print(f"⚠ {len(conflicts)} conflict(s) detected — review needed")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python build_profile.py <input.json> <output.json>")
        sys.exit(1)
    build_profile(sys.argv[1], sys.argv[2])
