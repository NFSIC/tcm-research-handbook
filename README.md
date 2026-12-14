# TCM Research Handbook — Computational Approaches to Classical Chinese Medicine
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25001320.svg)](https://doi.org/10.5281/zenodo.25001320)

> **NFSIC International Division** · An open, reproducible methods handbook:
> how to build verifiable research infrastructure for classical Chinese medicine.

## Quickstart (5 minutes, CPU only, no Chinese needed)

```bash
git clone https://github.com/NFSIC/tcm-research-handbook.git
cd tcm-research-handbook

# Download the audit-chain package (545 KB: 17 model logs + benchmark + scorer)
curl -LO https://nfsic.org/data/audit_chain/audit_chain_20261203.zip

# Verify all 17 published scores regenerate from raw logs
python3 scripts/verify_all.py --zip audit_chain_20261203.zip \
  --expect-sha 5d4cf0f3abda9d87f2c11981e68debf57e07a8d73933eca6eda2a8bab310d412
```

Expected: `VERDICT: PASS` — 0 score cells differ (of 68 rows × 25 cols), mutation control moves ≥2 cells.

Then read [**Chapter 0: A 30-Minute On-Ramp**](handbook/00b-chapter-0-on-ramp.md) for the full walkthrough:
how to score your own model, how far to trust the numbers, and what you can/cannot verify without Chinese.

**What this project is**: an open benchmark (300 items, rule-generated ground truth) for testing
whether AI models comply with China's food-medicine homology catalog, plus a 597-book corpus of
machine-extracted classical statements (619,440, not verified item-by-item), plus a methods handbook
teaching you how to build the same infrastructure.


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

- Every number in our papers can be re-run from per-paper scripts with fixed seeds.
- All 73 claims carry pre-written falsification conditions; negative results are published equally.
- The companion benchmark's item bank v1.0 (300 items) is fully public:
  [Zenodo — the ShiYao-Bench v2.3 record](https://zenodo.org/records/24654048).

## Related

- Preprint series: [Zenodo — DOI 10.5281/zenodo.24616266 onwards](https://doi.org/10.5281/zenodo.24616266)
- Portal: [nfsic.org](https://nfsic.org/) · FMH International Network
- Benchmark governance: [Benchmark Governance Charter v1.0](https://nfsic.org/benchmark.html)

## License

Code and text released under [CC-BY-4.0](LICENSE).
Cite as: Li T.H.A., Liu K., Chen H., Wen J., Wen W., *TCM Research Handbook*
(FMH International Network), installment releases.
