# W2 verification report

- Generated: 2026-12-16 15:15 UTC
- OS: Windows-2025Server-10.0.26100-SP0 · Python: 3.12.10 (AMD64)
- Package sha256: `5d4cf0f3abda9d87f2c11981e68debf57e07a8d73933eca6eda2a8bab310d412`
- Scorer sha256: `412c1d69d8cfa1b9b03cbb597845de36573fc09b3dbe8e863b932b40ad87f024`
- Command: `python3 verify_all.py --zip <zip> --workdir hb0_verify`
- Models scored: 17 x 300 items
- Score cells differing from the shipped table: **0** (provenance column log_file differs on 68 rows - that column records which log YOU ran, by design)
- Mutation control: 10 corrupted answers -> exact pinned deltas hit: True (rows moved: {'目录合规': 0.389, '合计（三赛道合并）': 0.616})
- **VERDICT: PASS**

Interpretation: this verifies that the scorer + released logs regenerate the published table.
It does not validate the rule-generated ground truth (provisional; 20 disputed items pending
adjudication) or the underlying classical sources.
