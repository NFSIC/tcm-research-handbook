# TCM Research Handbook — Computational Approaches to Classical Chinese Medicine
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25001320.svg)](https://doi.org/10.5281/zenodo.25001320)

> **NFSIC International Division** · An open, reproducible methods handbook:
> how to build verifiable research infrastructure for classical Chinese medicine.
>
> Part of the **TCM, Made Scientific — International Handbooks** series (中医科学化·国际手册系列),
> **Volume 2** — for researchers and developers building verifiable TCM data & evaluation
> infrastructure. **Volume 1** (*Food–Medicine Homology: An Evidence-Graded Introduction for
> International Readers*, for general international readers) is in preparation — outline in
> [SERIES.md](SERIES.md).

## Quickstart (5 minutes, CPU only, no Chinese needed)

```bash
git clone https://github.com/NFSIC/tcm-research-handbook.git
cd tcm-research-handbook

# The audit-chain package (545 KB: 17 model logs + benchmark + scorer) ships in data/ — the
# canonical copy, no download needed. Mirror: https://nfsic.org/data/audit_chain/audit_chain_20261203.zip
# (both endpoints verified byte-identical, sha256 below, 2026-12-14; if they ever differ, the repo copy wins)

# Verify all 17 published scores regenerate from raw logs
python3 scripts/verify_all.py --zip data/audit_chain_20261203.zip \
  --expect-sha 5d4cf0f3abda9d87f2c11981e68debf57e07a8d73933eca6eda2a8bab310d412
```

Expected: `VERDICT: PASS` — 0 score cells differ.
Grid semantics: 68 rows = 17 models × 4 tracks (T1 catalog compliance / T2 contraindication
recognition / T3 substance–indication matching / combined); 25 compared columns per row (the
26th, `log_file`, is provenance — it records which log YOU ran, and is reported separately).
Mutation control corrupts 10 answers in one log and must hit exactly the two pinned cells —
T1 score 0.442→0.389, combined score 0.634→0.616 — any other delta fails the run.

Then read [**Chapter 0: A 30-Minute On-Ramp**](handbook/00b-chapter-0-on-ramp.md) for the full walkthrough:
how to score your own model, how far to trust the numbers, and what you can/cannot verify without Chinese.

**Anonymous access**: CI runs this verifier on every push; the latest machine-generated report
is served without any login at
[verification_report.md on GitHub Pages](https://nfsic.github.io/tcm-research-handbook/verification/latest/verification_report.md).

**What this project is**: an open benchmark (300 items, rule-generated ground truth) for testing
whether AI models comply with China's food-medicine homology catalog, plus a 597-book corpus of
machine-extracted classical statements (619,440, not verified item-by-item), plus a methods handbook
teaching you how to build the same infrastructure.

> **What this benchmark does NOT test**
> 1. Clinical efficacy or human safety of any formula — no claims are made about either.
> 2. Knowledge of, or reasoning about, classical Chinese medicine — ground truth is rule-generated
>    lookup/compliance against one published catalog and a contraindication rule set.
> 3. Expert consensus — labels are provisional; 20 disputed items await practitioner adjudication
>    (details: [Chapter 0 §0.4](handbook/00b-chapter-0-on-ramp.md#04-how-far-to-trust-the-numbers)).


## Authors & Affiliations

*Corresponding: **Tak Ho Alex Li** (alexli@nfsic.org)*

1. **Tak Ho Alex Li** — Hong Kong Baptist University; Zhuhai (Hengqin) Food Safety Research Institute; Guangdong-Hong Kong-Macao ESG and New Quality Productivity Research Institute, Guangdong Polytechnic Normal University. ORCID: [0009-0008-6797-1481](https://orcid.org/0009-0008-6797-1481)
2. **Kaijie Liu** — Guangdong-Hong Kong-Macao ESG and New Quality Productivity Research Institute, Guangdong Polytechnic Normal University
3. **Hui Chen** — Universiti Tun Abdul Razak, Malaysia
4. **Jian Wen** — Zhuhai (Hengqin) Food Safety Research Institute
5. **Weicong Wen** — Zhuhai (Hengqin) Food Safety Research Institute

## Status

| Part | Chapters | Status |
|---|---|---|
| Part 1 | Outline + Chapters 2–6 (extraction pipeline, quality gates, alias table, scaling) | **Draft released (this repo)** |
| Part 2 | Chapters 7–12 (falsification ledger, zero-model, hardening) | **Draft released (this repo)** |
| Part 3 | Chapters 13–18 (benchmark design, deployment ladder) | **Draft released (this repo)** |
| Part 4 | Chapters 19–24 (negative results) | **Draft released (this repo)** |
| Part 5 | Chapters 25–30 (toolchain, compliance) | **Draft released (this repo)** |
| Proposal | Book proposal (FMH EN) | In repo (`proposal.md`) |

## Why open

- Every number in our papers can be re-run: the preprints' Zenodo records ship per-paper
  supplement packages (scripts, fixed seeds); the series starts at
  [DOI 10.5281/zenodo.24616266](https://doi.org/10.5281/zenodo.24616266), and the leaderboard
  has the one-command recomputation package shown in the Quickstart above.
- All 73 claims carry pre-written falsification conditions; negative results are published equally.
- The companion benchmark is fully public: ShiYao-Bench v2 manuscript (current v2.4) + supplement
  package — [Zenodo DOI 10.5281/zenodo.24750598](https://doi.org/10.5281/zenodo.24750598).

## Related

- Preprint series: [Zenodo — DOI 10.5281/zenodo.24616266 onwards](https://doi.org/10.5281/zenodo.24616266)
- Portal: [nfsic.org](https://nfsic.org/) · FMH International Network
- Governance: [Benchmark Governance Charter](https://nfsic.org/governance.html) (v1.0, 2026-12-02;
  amendments logged on the site's News page) · [Ground-truth adjudication rules](https://nfsic.org/docs/gt-adjudication.html)

## License

Code and text released under [CC-BY-4.0](LICENSE).
Cite as: Li T.H.A., Liu K., Chen H., Wen J., Wen W., *TCM Research Handbook*
(FMH International Network), installment releases.
