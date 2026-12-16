# Handbook Vol. 1 — Food–Medicine Homology: An Evidence-Graded Introduction for International Readers

**Status: IN PREPARATION.** Volume 1 of the *TCM, Made Scientific — International Handbooks* series
(中医科学化·国际手册系列). Audience: international readers/students who want to **learn the domain** —
not how we audit ourselves (that is Volume 2, the parent repository).

This directory holds the **compiled draft** of Volume 1: every chapter and the appendix exist as
a draft compiled from locked sources and are **awaiting expert review** — nothing here is a
final text. Compilation was done by a free-tier model under source-locked briefs and verified by
the International Division window against the sources; expert sign-off (English names, symptom
glosses, sample-case translations, academic read-through) and external review have not yet
taken place. The International Division window owns bilingual QA, format, and publication
(site + Zenodo).

Known limits of the draft (see Chapter 3 for details): the card registry stores at most four
symptom pairs per substance; formula names, patterns, aliases, notes and cautions are given in
Chinese only; proposed English renderings are marked "review" or with a ⚠.

## Workflow

1. Sources are locked per chapter (see each chapter file + `data/substances.json`). Do not introduce
   claims that are not backed by the listed asset.
2. Guardrails are non-negotiable (each chapter file carries them): no clinical/medical advice; provisional
   ground truth labeled; machine-extracted corpus labeled "not hand-verified"; no treatment recommendations.
3. `data/substances.json` holds all 102 substances extracted from the FMH Digital Identity Cards registry
   (21 A / 51 B / 17 C / 13 D). `name_en`, `pinyin` and `tier_txt_en` are filled as drafts; entries
   carrying `"confidence": "review"` await expert confirmation. Do not machine-translate the deep
   classical citations without marking the result as a draft.
4. Every chapter is English-first with Chinese terms in parentheses on first use.

## Files

- `outline.md` — the locked chapter outline with per-chapter source pointers and current status
- `chapters/ch0*.md` — one draft file per chapter (ch04's sample translations are machine drafts)
- `data/substances.json` — 102-substance structured registry (extracted from the ID-card app)
- `data/symptom_glossary.json` — English glosses for the 16 registry symptom terms (5 published, 11 proposed)
