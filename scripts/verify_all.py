#!/usr/bin/env python3
"""Chapter 0 / W2 verifier for the ShiYao-Bench v2 audit-chain package.

One command that proves the published leaderboard regenerates from the raw answer logs:
  1. fetch the audit-chain zip (URL or local path) and check its SHA-256
  2. run the in-package independent scorer on ALL bare logs
  3. diff the result against the shipped rescore table (semantic cell compare; the
     `log_file` column is provenance and is reported separately; float cells compare
     with tolerance 1e-6 to absorb cross-Python-version CSV serialisation noise)
  4. mutation control: corrupt 10 answers in one log, assert the exact pinned deltas
  5. write verification_report.md + reproduction_status.json

Stdlib only. Works on CPython 3.8+.
Usage:
  python3 verify_all.py --zip audit_chain_20261203.zip [--workdir hb0_run] [--expect-sha <hex>]
"""
import argparse, csv, datetime, hashlib, json, os, platform, shutil, subprocess, sys, urllib.request, zipfile
from pathlib import Path

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def cells(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return [row for row in csv.reader(fh)]

def keymap(rows):
    hdr = rows[0]
    return hdr, {(r[0], r[1]): r for r in rows[1:] if r and r[0]}

def cell_eq(a, b):
    """Float cells compare with tolerance 1e-6; non-numeric cells compare exact."""
    try:
        return abs(float(a) - float(b)) < 1e-6
    except ValueError:
        return (a or "").strip() == (b or "").strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True, help="audit-chain zip: local path or https URL")
    ap.add_argument("--workdir", default="hb0_verify")
    ap.add_argument("--expect-sha", default="", help="expected zip sha256 (hex); if empty, only printed")
    args = ap.parse_args()
    wd = Path(args.workdir)
    wd.mkdir(parents=True, exist_ok=True)

    # 1. fetch
    zp = Path(args.zip) if not args.zip.startswith("http") else wd / "audit_chain.zip"
    if args.zip.startswith("http"):
        print("[1/5] downloading", args.zip)
        urllib.request.urlretrieve(args.zip, zp)
    else:
        print("[1/5] using local zip", zp)
    zsha = sha256(zp)
    print("      zip sha256 =", zsha)
    sha_ok = (not args.expect_sha) or zsha == args.expect_sha
    print("      expected  =", args.expect_sha or "(not given)", "| match:", sha_ok)

    # 2. extract
    print("[2/5] extracting ...")
    pkg = wd / "pkg" / "audit_chain"
    if pkg.exists():
        shutil.rmtree(pkg)
    with zipfile.ZipFile(str(zp)) as z:
        z.extractall(str(wd / "pkg"))

    # 3. score all bare logs
    logs = sorted((pkg / "logs_bare").glob("*.jsonl"))
    print("[3/5] scoring %d models x 300 items (CPU) ..." % len(logs))
    pairs = ["%s=logs_bare/%s" % (l.stem, l.name) for l in logs]
    cmd = [sys.executable, "-I", "-X", "utf8", "tools/independent_scorer.py",
           "bare", "bench/shiyao_bench_v2.csv", "out.csv"] + pairs
    r = subprocess.run(cmd, capture_output=True, cwd=str(pkg), timeout=3600)
    if r.returncode != 0 or not (pkg / "out.csv").exists():
        print("SCORER FAILED rc=%d\n%s\n%s" % (r.returncode, r.stdout[-500:], r.stderr[-500:]))
        sys.exit(2)

    # 4. semantic diff vs shipped table
    print("[4/5] diffing against shipped rescore/rescore_17.csv ...")
    mh, mk = keymap(cells(pkg / "out.csv"))
    sh, sk = keymap(cells(pkg / "rescore" / "rescore_17.csv"))
    if mh != sh or set(mk) != set(sk):
        print("SHAPE MISMATCH: header equal=%s keys equal=%s" % (mh == sh, set(mk) == set(sk)))
        sys.exit(3)
    score_diff = prov_diff = 0
    samples = []
    for k, a in mk.items():
        b = sk[k]
        for i, name in enumerate(mh):
            if not cell_eq(a[i], b[i]):
                if name == "log_file":
                    prov_diff += 1
                else:
                    score_diff += 1
                    if len(samples) < 5:
                        samples.append((k, name, a[i], b[i]))
    print("      score cells differing: %d (of %d rows x %d cols) | provenance(log_file) differing: %d (expected: you ran your own copies)"
          % (score_diff, len(mk), len(mh) - 1, prov_diff))

    # 5. mutation control — assert exact pinned deltas, not just "any movement"
    #    Deterministic by construction: logs[0] (sorted) is claude-opus-5 and exactly its first
    #    10 answers are replaced with a wrong string, which lands in T1. Pinned expectation
    #    (verified 2026-12-14 on the package with sha256 5d4cf0f3…310d412): score_3dp moves on
    #    exactly two rows of that model and nowhere else —
    #      T1 (catalog compliance): 0.442 -> 0.389   (10 first-match hits lost out of 100)
    #      combined (all three tracks): 0.634 -> 0.616
    #    T2/T3 must not move. A scorer yielding any other delta is wrong, not "more sensitive".
    EXPECT_MUT = {"目录合规": (0.442, 0.389), "合计（三赛道合并）": (0.634, 0.616)}
    print("[5/5] mutation control: corrupting 10 answers of one log ...")
    src = logs[0]
    lines = src.read_text(encoding="utf-8").splitlines()
    mdir = pkg / "logs_bare_mut"
    mdir.mkdir(exist_ok=True)
    mut = []
    for i, l in enumerate(lines[:40]):
        rec = json.loads(l)
        if i < 10:
            rec["raw"] = "MUTATION"
        mut.append(json.dumps(rec, ensure_ascii=False))
    (mdir / src.name).write_text("\n".join(mut) + "\n" + "\n".join(lines[40:]), encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", "tools/independent_scorer.py",
                        "bare", "bench/shiyao_bench_v2.csv", "out_mut.csv",
                        "%s=logs_bare_mut/%s" % (src.stem, src.name)], capture_output=True, cwd=str(pkg), timeout=1800)
    mh2, mk2 = keymap(cells(pkg / "out_mut.csv"))
    j3, k3 = mh2.index("score_3dp"), sh.index("score_3dp")
    deltas = {}
    for k, a in mk2.items():
        if k not in sk:
            continue
        try:
            b, m = float(sk[k][k3]), float(a[j3])
        except ValueError:
            continue
        if abs(m - b) > 1e-6:
            deltas[k[1]] = round(m, 3)
    rows_ok = set(deltas) == set(EXPECT_MUT) and all(
        tr in deltas and abs(deltas[tr] - exp[1]) < 5e-4 for tr, exp in EXPECT_MUT.items())
    print("      mutated %s: score_3dp moved on %d row(s), new values %s" % (src.stem, len(deltas), ascii(deltas)))
    print("      pinned expectation: T1 0.442->0.389, combined 0.634->0.616; any other delta = FAIL")
    if not rows_ok:
        print("      MUTATION MISMATCH: observed deltas differ from the pinned expectation.")

    # verdict + artifacts
    ok = sha_ok and score_diff == 0 and rows_ok
    verdict = "PASS" if ok else "FAIL"
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    env = {"os": platform.platform(), "python": sys.version.split()[0], "machine": platform.machine(),
           "date": now, "zip_sha256": zsha, "scorer_sha256": sha256(pkg / "tools" / "independent_scorer.py"),
           "n_models": len(logs), "score_cells_differ": score_diff, "provenance_cells_differ": prov_diff,
           "mutation_model": src.stem, "mutation_pinned_ok": rows_ok, "mutation_rows_moved": deltas,
           "verdict": verdict, "expected_zip_sha": args.expect_sha or "not given", "wd": str(wd)}
    (pkg / "reproduction_status.json").write_text(json.dumps(env, indent=1), encoding="utf-8")
    rep = """# W2 verification report

- Generated: {date}
- OS: {os} · Python: {python} ({machine})
- Package sha256: `{zip_sha256}`
- Scorer sha256: `{scorer_sha256}`
- Command: `python3 verify_all.py --zip <zip> --workdir {wd}`
- Models scored: {n_models} x 300 items
- Score cells differing from the shipped table: **{score_cells_differ}** (provenance column log_file differs on {provenance_cells_differ} rows - that column records which log YOU ran, by design)
- Mutation control: 10 corrupted answers -> exact pinned deltas hit: {mutation_pinned_ok} (rows moved: {mutation_rows_moved})
- **VERDICT: {verdict}**

Interpretation: this verifies that the scorer + released logs regenerate the published table.
It does not validate the rule-generated ground truth (provisional; 20 disputed items pending
adjudication) or the underlying classical sources.
"""
    (pkg / "verification_report.md").write_text(rep.format(**env), encoding="utf-8")
    print("-" * 60)
    print("VERDICT: %s | report: %s" % (verdict, pkg / "verification_report.md"))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
