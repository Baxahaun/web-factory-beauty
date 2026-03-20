#!/usr/bin/env python3
"""
recommend_tier.py — Recomienda el tier óptimo basándose en el BusinessProfile.

Uso: python recommend_tier.py <profile.json>
Output: JSON con tier recomendado, confianza y justificación.
"""

import json
import sys


def recommend_tier(profile: dict) -> dict:
    """Aplica la matriz de decisión para recomendar Tier 1, 2 o 3."""

    dm = profile.get("digital_maturity", {})
    score = dm.get("score", 0)
    identity = profile.get("identity", {})
    goals = profile.get("goals", {})
    services = profile.get("services", {})
    reviews = profile.get("reviews", {})
    social = profile.get("social_media", {})
    pain_points = goals.get("pain_points", [])
    pain_text = " ".join(pain_points).lower()

    # --- Señales Tier 3 ---
    tier3_signals = [
        identity.get("team_size", 1) >= 4,
        any(kw in pain_text for kw in ["no-show", "no show", "ausencia", "inasistencia", "cancelacion"]),
        any(kw in pain_text for kw in ["saturación", "saturacion", "demasiadas llamadas", "no doy abasto", "whatsapp"]),
        _count_services(services) > 15,
        reviews.get("total_count", 0) > 100,
        goals.get("wants_online_booking", False) and not dm.get("has_booking_system", False),
    ]

    # --- Señales Tier 2 ---
    tier2_signals = [
        dm.get("has_booking_system", False),
        social.get("instagram", {}).get("followers", 0) > 2000,
        _freq_gte_2(profile.get("content", {}).get("posting_frequency", "")),
        any(kw in pain_text for kw in ["leads", "gestión", "gestion", "organización", "organizacion", "caos"]),
        identity.get("team_size", 1) >= 2,
    ]

    tier3_count = sum(tier3_signals)
    tier2_count = sum(tier2_signals)

    # --- Decisión ---
    if tier3_count >= 3:
        tier = 3
        name = "Ecosistema Operativo Autónomo"
        confidence = round(tier3_count / len(tier3_signals), 2)
        monthly = "349€ - 499€"
        setup = "300€ - 500€"
        justification = _build_justification(3, tier3_signals, [
            "equipo de 4+ profesionales",
            "problema de no-shows/cancelaciones",
            "saturación de canales de comunicación",
            "catálogo amplio de servicios (>15)",
            "alto volumen de reviews (>100)",
            "necesita booking sin sistema actual",
        ])
    elif tier2_count >= 2 or score >= 4:
        tier = 2
        name = "Crecimiento y Retención"
        confidence = round(max(tier2_count / len(tier2_signals), 0.5), 2)
        monthly = "199€ - 249€"
        setup = "0€"
        justification = _build_justification(2, tier2_signals, [
            "ya tiene sistema de booking",
            "base de seguidores significativa (>2K)",
            "publicación frecuente en RRSS",
            "necesita gestión/organización de leads",
            "equipo de 2+ profesionales",
        ])
    else:
        tier = 1
        name = "Cimientos Digitales"
        confidence = round(1 - score / 10, 2)
        monthly = "99€ - 129€"
        setup = "0€"
        justification = f"Madurez digital baja ({score}/10). El negocio necesita establecer presencia web profesional como primer paso. Sin sistema de reservas ni web propia, el Tier 1 cubre la necesidad fundamental de existir online."

    return {
        "tier": tier,
        "name": name,
        "confidence": confidence,
        "justification": justification,
        "monthly_price_range": monthly,
        "setup_fee": setup,
        "user_override": False,
        "_signals": {
            "tier3": {f"signal_{i}": v for i, v in enumerate(tier3_signals)},
            "tier2": {f"signal_{i}": v for i, v in enumerate(tier2_signals)},
            "digital_maturity_score": score,
        },
    }


def _count_services(services: dict) -> int:
    """Cuenta el total de servicios individuales."""
    total = 0
    for cat in services.get("categories", []):
        total += len(cat.get("services", []))
    return total


def _freq_gte_2(freq_str: str) -> bool:
    """Comprueba si la frecuencia de publicación es >= 2/semana."""
    freq_str = freq_str.lower().strip()
    try:
        if "/día" in freq_str or "/dia" in freq_str:
            return float(freq_str.split("/")[0]) * 7 >= 2
        elif "/semana" in freq_str:
            return float(freq_str.split("/")[0]) >= 2
        elif "/mes" in freq_str:
            return float(freq_str.split("/")[0]) / 4 >= 2
    except (ValueError, IndexError):
        pass
    return False


def _build_justification(tier: int, signals: list[bool], labels: list[str]) -> str:
    """Construye texto de justificación basado en las señales activas."""
    active = [label for signal, label in zip(signals, labels) if signal]
    reasons = ", ".join(active)
    return f"Tier {tier} recomendado. Señales detectadas: {reasons}."


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python recommend_tier.py <profile.json>")
        sys.exit(1)

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        profile = json.load(f)

    result = recommend_tier(profile)
    print(json.dumps(result, ensure_ascii=False, indent=2))
