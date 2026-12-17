"""Which connector, engine tool, agent and country note serve each buyer skill (config-driven)."""
from __future__ import annotations

from typing import Optional

from . import config


def skills_map() -> dict:
    return config.load("buyer_kit/skills_map")


def for_skill(skill: str, country: Optional[str] = None) -> dict:
    m = skills_map()["skills"].get(skill)
    if not m:
        return {"error": f"Skill '{skill}' no está en config/buyer_kit/skills_map.yaml"}
    caps = config.load("connectors")["capabilities"]
    out = {"skill": skill, "layer": m["layer"], "layer_name": skills_map()["layers"][m["layer"]], "agent": m["agent"],
           "engine_tools": m["tools"],
           "connectors": [{"capability": c, **caps[c]} for c in m.get("connectors", [])]}
    topic = m.get("country")
    if topic:
        t = config.load("buyer_kit/countries")["topics"][topic]
        out["country_note"] = {"topic": topic, "local": t.get(country.upper()) if country else t,
                               "caveat": "Pista para el comprador y sus asesores; confirmar con un asesor local"}
    return out
