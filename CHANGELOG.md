# Changelog

## v0.2.3 (2026-12-15)

- Joined the **TCM, Made Scientific — International Handbooks** series (中医科学化·国际手册系列)
  as **Volume 2** (audience: researchers & developers). Title unchanged — DOI/citations unaffected.
- Added SERIES.md: series definition and the outline of Volume 1 (*Food–Medicine Homology: An
  Evidence-Graded Introduction for International Readers*, in preparation — compiled from the
  102 bilingual substance ID cards, the 4,259-case registry, and the B2 grading method).
- README: series banner + audience line; CITATION.cff: series keywords, version bump.

## v0.2.1 (2026-12-14)

External-review hardening round (all changes machine-verified on this machine the same day):

- Fixed: quickstart zip path — `--zip data/audit_chain_20261203.zip` (previous text pointed at
  the repo root and would error on first run).
- Verified: repo `data/` zip and the nfsic.org mirror are byte-identical (sha256
  `5d4cf0f3…310d412`; anonymous download HTTP 200, 545,312 bytes). README now states the repo
  copy is canonical and the mirror is secondary. One path, one hash.
- Hardened: mutation control now asserts the exact pinned deltas (claude-opus-5, T1
  0.442→0.389, combined 0.634→0.616) instead of "≥1 cell moved"; a scorer producing any other
  delta fails the run.
- Documented: grid semantics in the README (68 rows = 17 models × 4 tracks; 25 compared
  columns/row; `log_file` provenance reported separately) and a "What this benchmark does NOT
  test" box.
- Fixed: benchmark version label — ShiYao-Bench v2 manuscript, current v2.4, Zenodo DOI
  24750598 (the earlier "item bank v1.0" label appears nowhere in the published record).
- Fixed: governance link points at the actual charter page (nfsic.org/governance.html);
  added ground-truth adjudication rules link.
- Pointed: per-paper scripts → each preprint's Zenodo supplement package (series DOI
  24616266 onwards).
- Added: CI (`.github/workflows/verify.yml`) running the quickstart verifier on every push/PR
  and weekly (Windows strict; Ubuntu informational — documented cross-platform float noise).
- CITATION.cff: url moved to the NFSIC org; version v0.2.1.

## v0.2.0 (2026-12-12)

- Added: Chapter 0 — A 30-Minute On-Ramp for AI Practitioners (00b-chapter-0-on-ramp.md).
  Reproduce all 17 published scores in one command; mutation control; verification report.
- Added: scripts/verify_all.py — stdlib-only verifier (sha256 + score + diff + mutation).
- Updated: corpus count 619,440 (2026-12-12, after gap-fill round 2).

## v0.1.0-part2.1 (2026-12-12)

- Updated: corpus count in Chapter 6 (S5.3) - 597/597 source books processed, 619,440 structured statements as of 2026-12-12 (after gap-fill round 2; previously 619,437 as of 2026-12-10). Machine-extracted; not verified item by item.

## v0.1.0-part2 (2026-12-09)

- Added: Chapters 7–12 draft (02) — falsification ledger (73 entries), zero-model calibration, statistical hardening.
- Added: Chapters 13–18 draft (03) — ShiYao-Bench v2 design, three tracks, deployment ladder. Leaderboard sample rows aligned to the public main board (content caliber, 2026-12-03 correction).
- Added: Chapters 19–24 draft (04) — negative results. Added: Chapters 25–30 draft (05) — toolchain and compliance.
- Fixed: Chapter 7 registry count aligned to the verifiable ledger (73 entries, v36_claims_ledger).
- Fixed: center name in README (full English name; NICFS abbreviation retired).
- Updated: author affiliation order (HKBU; Zhuhai Hengqin FSRI; GDUPT ESG institute) in README and CITATION.cff.


## v0.1.0-part1 (2026-11-30)

- Initial public installment (Part 1).
- Added: handbook outline + Chapter 1 note (00-outline-and-chapter-1.md).
- Added: Chapters 2–6 draft (01-chapters-2-6-draft.md) — extraction pipeline, quality gates, alias table, scaling strategy.
- Added: FMH book proposal (proposal.md).
- License: CC-BY-4.0.

## Upcoming (staged installments)

- Part 2: Chapters 7–12 draft.
- Part 3: Chapters 13–18 draft.
- Part 4: Chapters 19–24 draft.
- Part 5: Chapters 25–30 draft.
- Per-part alignment notes with the open preprint series (Zenodo DOI chain).
