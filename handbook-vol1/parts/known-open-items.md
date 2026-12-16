# Corrections, versions and known open items

This book's whole case is that its claims can be checked. A reader who starts checking will find
the things listed on this page within an hour. They are listed here so that finding them is not a
discovery but a confirmation.

## How to report an error

Open an issue at the repository of the series: `github.com/NFSIC/tcm-research-handbook`.
Give the edition you are reading and the passage. Wrong English names, mistranslated symptoms and
numbers that do not match the data file are exactly the reports that are wanted.

**A dedicated corrections e-mail address has not been set up yet.** It will be added to this page
when the first public edition is released. The authors cannot answer questions about what to take
or avoid.

## Versions

This text is a **draft for review**, compiled on 2026-12-17. Every grade in it can be recomputed
from released scripts and seeds (Chapter 2). The source documents and their identifiers are listed
under "Sources and citations" and in Appendix A. Volume 1 itself does not yet have a DOI.

## Known open items

### Translations not yet reviewed by an expert

| Item | Where | Status |
|---|---|---|
| 7 English substance names | Reference catalogue, marked ⚠ | Awaiting confirmation |
| 11 proposed symptom translations | Symptom gloss at the start of the Reference catalogue, marked * | No published source; awaiting sign-off |
| The three sample case records | Chapter 4 | Machine drafts; the Chinese row is the record of reference |
| One real case record | Walkthrough, Step 6 | Draft translation by the editors |
| Formula names, patterns, aliases and short "basis" sentences | Reference catalogue | Machine-rendered; about 120 strings were translated late and are marked "English draft" |
| The patient, carer and health-professional pages | Front matter | Not yet read by a clinician |

### Registry data that need cleaning upstream

- **The "top formulas" field is noisy.** Many of its entries are not formulas: they are herb
  lists without separators, treatment principles, dose instructions, or a placeholder. About 20
  strings in the catalogue are marked as possibly garbled or truncated.
- **The origin of the "basis" sentences is not documented.** A sentence saying that a substance
  "is used to treat" a symptom may be a quotation from a book, a model-generated explanation, or
  another annotation. Until that is documented, read them as stored data, not as findings.
- **Some aliases appear under more than one substance** (for example the same name under two
  cards). Which count, if either, is affected has not been determined.
- **Cards do not show each substance's grade-stability result.** Chapter 2 gives the aggregate.
- **Sample cases 2 and 3 in Chapter 4 carry a number (书396, 书399) instead of a book title**, so
  they cannot yet be traced to a named text.

### Figures that do not yet agree with each other

| What | The figures | Where |
|---|---|---|
| Number of formulas in the *Shanghan Lun* | 78 (the teaching set) / 101 (the registry used as baseline) / 113 (all formulas of the text) | Chapters 2 and 6 |
| Number of symptom terms | 208 / 209 | Chapters 2 and 6 |
| Columns of a case record | book, symptoms, pulse, pattern, formula, herbs — and a different six listed on the website's data dictionary | Chapters 4 and 5, Appendix A |
| Questions needed in the questioning procedure | 20.3 in one run / 20.4 in others | Chapter 6, Part 2 |
| Registered research claims | 67 in the parent handbook's text / 73 in the repository's README | Chapter 5 |
| Registry pairs for kudzu root | 5 in the study's table / 4 shown on the card (the registry stores at most four) | Chapter 2, Reference |
| Dried ginger in the case file | 186 rows contain the two characters / support is 177 | Walkthrough |
| Pinyin of Dendrobium officinale stem | Tiedishihu in the study / tiepishihu in the registry | Chapter 2, card B11 |

The two pairs of extraction-error figures are not a disagreement: 1.3% and 4.6% count invented
words, 2.7% and 6.6% also count words missed or split wrongly (Chapter 4).

The 78 / 101 / 113 figures may describe three legitimately different objects. The book has not
been able to establish which, and says so rather than choosing.

### A calculation a checking reader cannot yet complete

On the dried-ginger card, vomiting has lift 8.37 with n 19 against a support of 177. That implies
a reference rate of about 1.28%. The reference set has 101 formulas, and 1.28% of 101 is not a
whole number. Either an unstated weighting is used, or the card's n is counted differently from
the lift. The reference table is needed to settle it.

### Stated limits of the project itself

- The analysis plan was locked internally but has **no independent timestamp** (Chapter 2).
- B8's per-substance judgment-basis table (Supplementary Table S1) was still being completed when
  B8 was posted (Chapter 1).
- Several results in Chapter 6 await a check of how consistently two annotators label the
  symptoms (Chapter 6).
- The source does not state a licence for the per-preprint evidence bundles (Appendix A).
- The provenance, licensing and screening of the question–answer corpus behind the benchmark await
  verification (Appendix B).
- The ground truth of the benchmark is provisional (Appendix B).
