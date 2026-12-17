"""Process aids from the buyer skills: risk register and contact follow-ups."""
from __future__ import annotations

from datetime import date, timedelta
from typing import Optional

from .. import config

CFG = "buyer_kit/kit_v1"


# ------------------------------------------------------------------ registro-de-riesgos
def risk_register(findings: list[dict], *, price: Optional[float] = None, entry_multiple: Optional[float] = None) -> dict:
    """findings: [{title, probability 1-5, impact 1-5, outcome, recurring: bool, annual_amount?, one_off_amount?, document?}].

    Recurring problems lower EBITDA (and so price at the entry multiple); one-off problems lower price or go to escrow."""
    cfg = config.load(CFG)["risks"]
    seen, rows, errors = set(), [], []
    for f in findings:
        key = f.get("title", "").strip().lower()
        if key in seen:
            continue
        seen.add(key)
        if f.get("outcome") not in cfg["outcomes"]:
            errors.append(f"'{f.get('title')}': salida no válida; elige una de {cfg['outcomes']}")
            continue
        p, i = f.get("probability"), f.get("impact")
        if p is None or i is None or not (1 <= p <= 5 and 1 <= i <= 5):
            errors.append(f"'{f.get('title')}': probabilidad e importe van de 1 a 5")
            continue
        effect = 0.0
        if f["outcome"] in {"bajar_precio", "retener_dinero"}:
            if f.get("recurring"):
                if f.get("annual_amount") is None or entry_multiple is None:
                    errors.append(f"'{f['title']}': recurrente sin importe anual o sin múltiplo de entrada")
                    continue
                effect = f["annual_amount"] * entry_multiple
            else:
                if f.get("one_off_amount") is None:
                    errors.append(f"'{f['title']}': puntual sin importe")
                    continue
                effect = f["one_off_amount"]
        rows.append({"title": f["title"], "score": p * i, "outcome": f["outcome"], "recurring": bool(f.get("recurring")),
                     "price_effect": round(effect, 2), "document": f.get("document")})
    if errors:
        return {"errors": errors}
    rows.sort(key=lambda r: -r["score"])
    stop = [r["title"] for r in rows if r["outcome"] == "parar"]
    reneg = [r for r in rows if r["outcome"] in {"bajar_precio", "retener_dinero", "garantia_vendedor"}]
    out = {"register": rows, "stop_items": stop,
           "renegotiate_top": reneg[:cfg["max_renegotiation_points"]],
           "dropped_from_renegotiation": [r["title"] for r in reneg[cfg["max_renegotiation_points"]:]],
           "price_cut": round(sum(r["price_effect"] for r in rows if r["outcome"] == "bajar_precio"), 2),
           "escrow": round(sum(r["price_effect"] for r in rows if r["outcome"] == "retener_dinero"), 2)}
    if price is not None:
        out["revised_price"] = round(price - out["price_cut"], 2)
    if stop:
        out["recommendation"] = f"PARAR: {', '.join(stop)}"
    return out


# ------------------------------------------------------------------ seguimiento-de-contactos
def followups(contacts: list[dict], today: str) -> dict:
    """contacts: [{company, person, channel, last_date (YYYY-MM-DD), status, last_note?, do_not_contact?,
    unanswered?, first_contact_date?}]. Never sends anything: it lists who is due and why."""
    cfg = config.load(CFG)["followups"]
    t0 = date.fromisoformat(today)
    due, resting, closed, funnel = [], [], [], {s: 0 for s in cfg["statuses"]}
    for c in contacts:
        status = c.get("status")
        if c.get("do_not_contact"):
            status = "cerrado"
        if status not in cfg["statuses"]:
            return {"error": f"{c.get('company')}: estado '{status}' no válido; usa {cfg['statuses']}"}
        funnel[status] += 1
        if status == "cerrado":
            closed.append(c.get("company"))
            continue
        last = date.fromisoformat(c["last_date"])
        if (c.get("unanswered") or 0) >= cfg["max_unanswered"]:
            resting.append({"company": c.get("company"),
                            "until": (last + timedelta(days=30 * cfg["rest_months"])).isoformat()})
            continue
        steps = cfg["days"].get(status)
        if not steps:
            continue
        if status == "sin_contestar":
            anchor = date.fromisoformat(c.get("first_contact_date") or c["last_date"])
            idx = (c.get("unanswered") or 1) - 1          # 1 message sent -> reminder at day 10; 2 -> day 25
            nxt = steps[idx] if idx < len(steps) else None
            when = anchor + timedelta(days=nxt) if nxt else None
        else:
            when = last + timedelta(days=steps[0])
        if when and when <= t0:
            due.append({"company": c.get("company"), "person": c.get("person"), "channel": c.get("channel"),
                        "status": status, "due": when.isoformat(), "hook": c.get("last_note") or "sin dato"})
    due.sort(key=lambda d: d["due"])
    return {"due_today": due, "resting": resting, "closed_never_contact": closed, "funnel": funnel,
            "rule": "Enseña los mensajes; no se envía nada sin una persona. Quien pidió que no le llamen no vuelve a salir"}
