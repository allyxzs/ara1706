
"""Trail notebook core: elevation profiles, difficulty, gear checklist."""
from __future__ import annotations

DEMO = {
    "routes": [
        {"name": "Serra Azul Loop", "distance_km": 18.0, "surface": "singletrack",
         "profile": [900, 1050, 980, 1300, 1450, 1200, 1600, 1500, 1750, 1400, 1100]},
        {"name": "Rio Claro Traverse", "distance_km": 12.5, "surface": "dirt road",
         "profile": [620, 700, 660, 820, 790, 940, 880, 760, 640]},
    ],
    "gear": [
        {"name": "trail shoes", "grams": 580, "essential": True, "packed": True},
        {"name": "hydration vest 1.5L", "grams": 900, "essential": True, "packed": True},
        {"name": "headlamp", "grams": 90, "essential": True, "packed": True},
        {"name": "rain jacket", "grams": 210, "essential": True, "packed": False},
        {"name": "emergency blanket", "grams": 60, "essential": True, "packed": True},
        {"name": "trekking poles", "grams": 420, "essential": False, "packed": True},
        {"name": "camera", "grams": 340, "essential": False, "packed": False},
    ],
}


def route_stats(route: dict) -> dict:
    profile = [float(p) for p in route.get("profile", [])]
    distance = float(route.get("distance_km", 0) or 0)
    gain = sum(max(0.0, b - a) for a, b in zip(profile, profile[1:]))
    loss = sum(max(0.0, a - b) for a, b in zip(profile, profile[1:]))
    segment_km = distance / max(1, len(profile) - 1) if distance else 1.0
    grades = [abs(b - a) / (segment_km * 1000) * 100
              for a, b in zip(profile, profile[1:])]
    steepest = max(grades) if grades else 0.0
    gain_per_km = gain / distance if distance else 0.0
    difficulty = min(10.0, distance / 6 + gain_per_km / 18 + steepest / 9)
    return {
        "name": route.get("name", "route"), "distance_km": distance,
        "gain_m": gain, "loss_m": loss, "steepest_grade_pct": steepest,
        "highest_m": max(profile) if profile else 0.0,
        "difficulty": round(difficulty, 1), "profile": profile,
    }


def analyze(data: dict) -> dict:
    routes = [route_stats(r) for r in data.get("routes", [])]
    gear = data.get("gear", [])
    gear_kg = sum(float(g.get("grams", 0)) for g in gear if g.get("packed")) / 1000
    essentials = [g for g in gear if g.get("essential")]
    packed_ess = [g for g in essentials if g.get("packed")]
    missing = [g["name"] for g in essentials if not g.get("packed")]
    main = max(routes, key=lambda r: r["difficulty"]) if routes else route_stats({})
    return {"routes": routes, "main": main, "gear_kg": round(gear_kg, 2),
            "essentials_packed": len(packed_ess), "essentials_total": len(essentials),
            "missing": missing}


def synthetic(distance_km: float, gain_m: float, gear_kg: float) -> dict:
    """Build a profile/gear set from the page form values."""
    base, steps = 900.0, 10
    profile = [base + gain_m * (i / steps) ** 1.2 * (1 - 0.18 * ((i % 3) == 2))
               for i in range(steps + 1)]
    return {"routes": [{"name": "Custom route", "distance_km": distance_km,
                        "surface": "trail", "profile": profile}],
            "gear": [{"name": "kit", "grams": gear_kg * 1000,
                      "essential": True, "packed": True}]}


def report_json(rep: dict) -> dict:
    m = rep["main"]
    profile = m["profile"] or [0]
    labels = [f"{m['distance_km'] * i / max(1, len(profile) - 1):.0f}k"
              for i in range(len(profile))]
    return {
        "metrics": [
            {"k": "gain", "v": f"{m['gain_m']:.0f}"},
            {"k": "loss", "v": f"{m['loss_m']:.0f}"},
            {"k": "difficulty", "v": f"{m['difficulty']:.1f}"},
            {"k": "gear", "v": f"{rep['gear_kg']:.2f}"},
        ],
        "rows": [
            {"k": "route", "v": m["name"]},
            {"k": "grade", "v": f"{m['steepest_grade_pct']:.1f}%"},
            {"k": "highest", "v": f"{m['highest_m']:.0f}"},
            {"k": "essentials", "v": f"{rep['essentials_packed']}/{rep['essentials_total']}"},
            {"k": "missing", "v": ", ".join(rep["missing"]) or "—"},
            {"k": "routes", "v": str(len(rep["routes"]))},
        ],
        "hero": {"values": [round(p) for p in profile], "labels": labels},
    }


def grafico_svg() -> str:
    rep = analyze(DEMO)
    m = rep["main"]
    profile = m["profile"]
    lo, hi = min(profile), max(profile)
    pts = " ".join(
        f"{44 + i * 672 / (len(profile) - 1):.0f},{340 - (p - lo) / max(1, hi - lo) * 200:.0f}"
        for i, p in enumerate(profile))
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 420">'
        '<rect width="760" height="420" rx="24" fill="#0b0f17"/>'
        '<text x="36" y="52" font-family="sans-serif" font-size="26" font-weight="700" '
        'fill="#ebf0f8">ARA 1706 — Serra Azul Loop profile</text>'
        f'<text x="36" y="92" font-family="sans-serif" font-size="16" fill="#94a3b8">'
        f'18 km · gain {m["gain_m"]:.0f} m · loss {m["loss_m"]:.0f} m · '
        f'difficulty {m["difficulty"]:.1f}/10</text>'
        f'<polygon points="{pts} 716,356 44,356" fill="#fb923c" opacity="0.5"/>'
        f'<polyline points="{pts}" fill="none" stroke="#ffffff" stroke-width="4" '
        'stroke-linejoin="round"/></svg>\n')
