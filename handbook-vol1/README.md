# Handbook Vol. 1 — Food–Medicine Homology: An Evidence-Graded Introduction for International Readers

**Status: IN PREPARATION.** Volume 1 of the *TCM, Made Scientific — International Handbooks* series
(中医科学化·国际手册系列). Audience: international readers/students who want to **learn the domain** —
not how we audit ourselves (that is Volume 2, the parent repository).

This directory is the **compilation scaffold**: chapter skeletons with locked sources and embedded
guardrails. Content compilation is owned by the domain/main-line windows; the International Division
window owns bilingual QA, format, and publication (site + Zenodo).

## Workflow

1. Sources are locked per chapter (see each chapter file + `data/substances.json`). Do not introduce
   claims that are not backed by the listed asset.
2. Guardrails are non-negotiable (each chapter file carries them): no clinical/medical advice; provisional
   ground truth labeled; machine-extracted corpus labeled "not hand-verified"; no treatment recommendations.
3. `data/substances.json` holds all 102 substances extracted from the FMH Digital Identity Cards registry
   (21 A / 51 B / 17 C / 13 D). Fields marked `TO FILL` (name_en, pinyin, tier_txt_en) belong to the
   domain window; do not machine-translate the deep classical citations.
4. Every chapter is English-first with Chinese terms in parentheses on first use.

## Files

- `outline.md` — the locked chapter outline with per-chapter source pointers
- `chapters/ch0*.md` — one file per chapter (skeleton)
- `data/substances.json` — 102-substance structured registry (extracted from the ID-card app)
