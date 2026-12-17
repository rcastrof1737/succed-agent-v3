"""Install the "skills-para-comprar" into .claude/skills and wire them to Succed.

python scripts/install_buyer_skills.py <folder with one sub-folder per skill>

- Each skill's own text is copied unchanged.
- A section between <!-- succed:start --> and <!-- succed:end --> is appended (or refreshed): layer, agent,
  engine tools that compute the numbers, connectors with their guardrails, and the country note.
- docs/buyer-kit/README.md is rebuilt from config/buyer_kit/skills_map.yaml.
Running it again only refreshes the Succed section.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from succed import config  # noqa: E402

START, END = "<!-- succed:start -->", "<!-- succed:end -->"
COUNTRIES = ("ES", "CL", "MX", "CO", "US")


def section(name: str) -> str:
    sm = config.load("buyer_kit/skills_map")
    m = sm["skills"][name]
    caps = config.load("connectors")["capabilities"]
    lines = [START, "", "## En Succed", "",
             f"- **Capa:** {m['layer']} · {sm['layers'][m['layer']]}",
             f"- **Agente:** `{m['agent']}`"]
    if m["tools"]:
        lines.append("- **Herramientas del motor** (servidor MCP `succed`): " + ", ".join(f"`{t}`" for t in m["tools"]))
        lines.append("  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado "
                     "con su desglose y sus avisos. No hagas la cuenta de memoria.")
    else:
        lines.append("- **Herramientas del motor:** ninguna. Esta skill ordena y redacta; no calcula precios ni puntuaciones.")
    if m.get("connectors"):
        lines.append("- **Conectores:**")
        for c in m["connectors"]:
            lines.append(f"  - {c}: {', '.join(caps[c]['connectors'])}. {caps[c]['guardrail']}")
    topic = m.get("country")
    if topic:
        t = config.load("buyer_kit/countries")["topics"][topic]
        lines.append("- **Si la empresa no está en España**, busca el equivalente local (confírmalo con un asesor del país):")
        for cc in COUNTRIES:
            lines.append(f"  - {cc}: {t[cc]}")
    lines += ["- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la "
              "plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).",
              "", END, ""]
    return "\n".join(lines)


def install(src: Path) -> list[str]:
    dest_root = ROOT / ".claude" / "skills"
    names = sorted(config.load("buyer_kit/skills_map")["skills"])
    done = []
    for name in names:
        s = src / name / "SKILL.md"
        if not s.exists():
            raise SystemExit(f"Missing skill in source folder: {name}")
        text = s.read_text(encoding="utf-8")
        text = re.sub(rf"\n?{re.escape(START)}.*?{re.escape(END)}\n?", "\n", text, flags=re.S).rstrip() + "\n\n"
        d = dest_root / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "SKILL.md").write_text(text + section(name), encoding="utf-8")
        done.append(name)
    return done


def docs() -> Path:
    sm = config.load("buyer_kit/skills_map")
    out = ["# Kit del comprador: las 42 skills dentro de Succed", "",
           "Generado por `scripts/install_buyer_skills.py` desde `config/buyer_kit/skills_map.yaml`.", "",
           "Cada skill conserva su texto original. Succed añade quién la usa, qué herramienta del motor hace las "
           "cuentas y qué conector trae los datos.", ""]
    for layer, lname in sm["layers"].items():
        rows = [(n, m) for n, m in sm["skills"].items() if m["layer"] == layer]
        if not rows:
            continue
        out += [f"## Capa {layer}: {lname}", "", "| Skill | Agente | Herramientas del motor | Conectores |", "|---|---|---|---|"]
        for n, m in rows:
            out.append(f"| `{n}` | `{m['agent']}` | {', '.join(f'`{t}`' for t in m['tools']) or '—'} | "
                       f"{', '.join(m.get('connectors', [])) or '—'} |")
        out.append("")
    p = ROOT / "docs" / "buyer-kit" / "README.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(out), encoding="utf-8")
    return p


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    names = install(Path(sys.argv[1]))
    print(f"installed {len(names)} skills; docs -> {docs()}")
