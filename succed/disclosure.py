"""What a buyer may see, and when (fusion of Adquiere's banded cards + seller-approved access and Deale's
code-name listings + in-platform NDA).

Before access: a public card with the alias, sector, country, revenue band, EBITDA-margin band, transaction type and a
"verified" badge. No exact figures, no asking price, no domain, no owner data.
Access: the buyer accepts the NDA (recorded) and requests access; a named person on the seller side approves each buyer
one by one. At most 4 buyers hold active access per company (owner protection). There is no MCP tool to approve.
"""
from __future__ import annotations

from typing import Optional

from . import config
from .clock import utcnow
from .models import CompanyProfile, Thesis
from .store import Store

CFG = "marketplace/deal_fit_v1"
ACTIVE = ("requested", "approved")
NON_HUMAN = {"agent", "claude", "ai", "system", "bot", ""}


class AccessPolicyError(RuntimeError):
    pass


def _band(value: Optional[float], edges: list[float], unit: str = "US$", suffix: str = "M") -> Optional[str]:
    if value is None:
        return None
    lo = 0.0
    for hi in edges:
        if value < hi:
            return f"{unit}{lo:g}{suffix}–{unit}{hi:g}{suffix}" if lo else f"under {unit}{hi:g}{suffix}"
        lo = hi
    return f"over {unit}{edges[-1]:g}{suffix}"


def public_card(c: CompanyProfile) -> dict:
    cfg = config.load(CFG)["disclosure"]
    margin = c.derived()["ebitda_margin_pct"]
    width = cfg["margin_band_width_pts"]
    mband = None
    if margin is not None:
        lo = int(margin // width) * width
        mband = "negative" if margin < 0 else f"{lo}–{lo + width}%"
    return {"alias": c.alias, "sector": c.sector, "country": c.country,
            "revenue_band": _band(c.revenue_usd_m, cfg["revenue_bands_usd_m"]),
            "ebitda_margin_band": mband, "transaction_type": c.transaction_type,
            "verified": c.financials_verified_by in {"tax_authority", "audited", "registry"},
            "verified_by": c.financials_verified_by or None}


def _ensure(store: Store) -> None:
    with store.conn() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS access_requests (id INTEGER PRIMARY KEY AUTOINCREMENT,
                     company_id TEXT, searcher_id TEXT, status TEXT, nda_accepted_at TEXT, requested_at TEXT,
                     decided_by TEXT, decided_at TEXT, reason TEXT)""")


def holders(store: Store, company_id: str, exclude: str = "") -> list[str]:
    _ensure(store)
    with store.conn() as c:
        rows = c.execute("SELECT DISTINCT searcher_id FROM access_requests WHERE company_id=? AND status='approved' "
                         "AND searcher_id!=?", (company_id, exclude)).fetchall()
    return [r[0] for r in rows]


def request_access(store: Store, th: Thesis, company_id: str, nda_accepted: bool) -> dict:
    if not nda_accepted:
        raise AccessPolicyError("The buyer must accept the NDA before requesting access")
    if not th.kyc_verified:
        raise AccessPolicyError("Buyer KYC is not verified: a person must verify identity and source of funds first")
    _ensure(store)
    now = utcnow().isoformat(timespec="seconds")
    with store.conn() as c:
        prev = c.execute("SELECT id, status FROM access_requests WHERE company_id=? AND searcher_id=? AND status IN (?,?)",
                         (company_id, th.searcher_id, *ACTIVE)).fetchone()
        if prev:
            return {"request_id": prev[0], "status": prev[1], "note": "already requested"}
        cur = c.execute("INSERT INTO access_requests (company_id,searcher_id,status,nda_accepted_at,requested_at) "
                        "VALUES (?,?,?,?,?)", (company_id, th.searcher_id, "requested", now, now))
        return {"request_id": cur.lastrowid, "status": "requested",
                "next": "A named person on the seller side approves or declines (CLI: succed grant-access)"}


def decide(store: Store, request_id: int, decision: str, by_whom: str, reason: str = "") -> dict:
    """HUMAN action only (CLI). decision: approved | declined | revoked."""
    if (by_whom or "").strip().lower() in NON_HUMAN:
        raise AccessPolicyError("Access decisions must come from a named person")
    if decision not in {"approved", "declined", "revoked"}:
        raise AccessPolicyError("decision must be approved, declined or revoked")
    _ensure(store)
    cap = config.load(CFG)["access"]["max_active_buyers_per_company"]
    with store.conn() as c:
        r = c.execute("SELECT company_id, searcher_id, status FROM access_requests WHERE id=?", (request_id,)).fetchone()
        if not r:
            raise AccessPolicyError(f"No access request {request_id}")
        if decision == "approved":
            n = c.execute("SELECT COUNT(DISTINCT searcher_id) FROM access_requests WHERE company_id=? AND status='approved' "
                          "AND searcher_id!=?", (r[0], r[1])).fetchone()[0]
            if n >= cap:
                raise AccessPolicyError(f"{n} buyers already hold access to this company (max {cap}): revoke one first")
        c.execute("UPDATE access_requests SET status=?, decided_by=?, decided_at=?, reason=? WHERE id=?",
                  (decision, by_whom, utcnow().isoformat(timespec="seconds"), reason, request_id))
    return {"request_id": request_id, "status": decision, "by": by_whom}


def profile_for(store: Store, c: CompanyProfile, searcher_id: str) -> dict:
    """Full profile only for an approved buyer; otherwise the public card."""
    _ensure(store)
    with store.conn() as conn:
        ok = conn.execute("SELECT 1 FROM access_requests WHERE company_id=? AND searcher_id=? AND status='approved'",
                          (c.company_id, searcher_id)).fetchone()
    if not ok:
        return {"access": "public_card", **public_card(c)}
    return {"access": "approved", **c.model_dump()}
