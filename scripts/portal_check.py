#!/usr/bin/env python3
"""Portal-consistency check: nfsic.org/metrics.json must agree with this repo and package.

Catches the number-drift class of failure (external review, 2026-12-14 round 3, item 5):
the portal renders its numbers from metrics.json (single source), and this CI job asserts
that the portal's numbers still agree with the repo's canonical facts — including the
byte-identity of the audit-chain package. Stdlib only.
"""
import hashlib, json, sys, urllib.request
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parent.parent
METRICS_URL = "https://nfsic.org/metrics.json"

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for c in iter(lambda: fh.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def main():
    m = json.loads(urllib.request.urlopen(METRICS_URL, timeout=60).read().decode("utf-8"))
    errs = []
    expect = {
        "corpus_books_processed": 597,
        "statements_extracted": 619440,
        "medical_cases": 4259,
        "catalog_substances": 102,
        "benchmark_items": 300,
        "models_evaluated": 17,
        "models_main_board": 14,
        "preprints_public": 12,
    }
    for k, v in expect.items():
        got = m.get(k, {}).get("value") if isinstance(m.get(k), dict) else m.get(k)
        if got != v:
            errs.append("portal %s=%r, repo expects %r" % (k, got, v))
    gt = m.get("gt_blind_audit", {})
    if (gt.get("sample_items"), gt.get("agree"), gt.get("disputed"), gt.get("adjudicated")) != (40, 20, 20, 0):
        errs.append("portal gt_blind_audit drifted: %r (expect sample 40 / agree 20 / disputed 20 / adjudicated 0)" % gt)
    top = (m.get("board_top5_content_caliber", {}).get("values") or [{}])[0]
    if top.get("model") != "claude-opus-5" or abs(top.get("avg", 0) - 0.763) > 1e-9:
        errs.append("portal board top drifted: %r (expect claude-opus-5 @ 0.763)" % top)
    # byte identity of the audit-chain package
    zp = ROOT / "data" / m.get("audit_chain_package", {}).get("name", "audit_chain_20261203.zip")
    if not zp.exists():
        errs.append("package missing in repo: %s" % zp)
    else:
        h = sha256(zp)
        if h != m.get("audit_chain_package", {}).get("sha256"):
            errs.append("audit-chain sha256 portal=%s repo=%s — package identity broken"
                        % (m.get("audit_chain_package", {}).get("sha256"), h))
    readme = (ROOT / "README.md").read_text(encoding="utf-8", errors="replace")
    for tok in ("619,440", "300 items", "17 published"):
        if tok not in readme:
            errs.append("README lacks portal-linked token %r" % tok)
    if errs:
        print("PORTAL-CONSISTENCY: FAIL (%d)" % len(errs))
        for e in errs:
            print("  -", e)
        sys.exit(1)
    print("PORTAL-CONSISTENCY: PASS — nfsic.org/metrics.json agrees with repo numbers and package sha256")

main()
