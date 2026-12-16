# Ch. — The corpus: 597 books, 619,440 statements

> status: DRAFT — compiled from parent handbook Ch.2–6; awaiting expert review (owner: domain window; bilingual QA + publication: International Division)

## Locked sources

- Parent repo handbook Ch.6 S5.3 (393-line draft, English)

## Beats (suggested structure)

- Scale and pipeline summary
- Why 'not hand-verified' matters — and what the corpus is good for (NLP, history of medicine)
- Access routes

Guardrail that applies to every chapter: this volume teaches the domain; audit/benchmark material
appears only where the source asset requires it, labeled as instrumentation.

## What one "statement" is

*In plain words:* this volume uses more than one dataset. The evidence grades rest on consultation
rows with six fields (4,259 cases). The larger corpus described below is counted in **statements**,
which have a different structure. Their totals cannot be added to, or substituted for, one another.

Every analysis in the parent handbook (Volume 2 of this series) works on the same atomic record: a six-column structure (Handbook §2.1). The columns are not arbitrary; they correspond to six information channels that a TCM practitioner uses in a clinical encounter (Handbook §2.1):

- **book** — provenance: which text, which era, which school.
- **symptoms** — what the patient reports (主觀症狀).
- **pulse** — what the practitioner feels (脈象).
- **pattern** — the practitioner's synthesis (證型).
- **formula** — the intervention (方劑).
- **herbs** — the material basis (藥味).

The rows just described are **cases**: one row per consultation, with the symptoms the patient reported, the pulse the practitioner felt, the pattern the practitioner synthesized, the formula prescribed and the herbs composing it (Handbook §2.1). The 4,259-case corpus behind the evidence grades (Chapters 2–5) is built from such rows (Handbook §5.1; B2 §2.1).

The 597-book corpus described below is counted in a different unit, the **statement**: one source-keyed claim of formula and herb indications, with fields for the statement text, formula, symptoms, herbs, claim type, source book, source chunk and registry-match flags (Data dictionary, section 1). A case is a consultation; a statement is a line of evidence keyed to the source text. Counts in one unit are not counts in the other (Handbook §5.3). In plain words: a statement is a short passage from a book saying what a formula or herb is used for, together with a record of which book and passage it came from. It is not a patient's consultation.

## From four books to 28 — and the 597-book pipeline

The corpus began with 4 books and 1,019 cases. It was expanded to 28 books (4,259 cases) by adding public-domain digitizations (Handbook §5.1). The expansion was not random: it reflects the availability of structured digitizations for Ming–Qing and early Republican case books, with a Jiangzhe (江浙) medical school weighting disclosed as a coverage limitation (Handbook §5.1).

In plain words: an earlier test asked which formulas at least 80% of the books agree on. When
the number of books rose from 24 to 42, the answer fell from 12 formulas to 6, and nothing new
joined the list. That is expected, because 80% of 42 books is a harder test than 80% of 24. The
underlying point held: different case books overlap very little in which formulas they use.

Expansion changes what consensus sets contain. Separately from the 28-book case corpus, a comparison across an expansion from 24 to 42 books (the source does not say which books this used) found that the 80%-threshold consensus set narrowed from 12 to 6 formulas—a single-direction narrowing with zero new entrants (Handbook §5.2). The source describes this dilution as expected when the threshold scales with the denominator; the substantive finding—that cross-book Jaccard remains low—was unchanged (Handbook §5.2).

The corpus-wide extraction pipeline (v158) has ingested 597 source books, up from the original 28; the count is of books ingested, not publications (Handbook §5.3). In plain words: a computer process has now read 597 books, not just 28; the number counts books read, not separate publications. As of 2026-12-12, 597 of them have been processed, yielding 619,440 structured statements of formula and herb indications, machine-extracted and not verified item by item by hand (Handbook §5.3). The source names three uses the expanded corpus will enable: higher statistical power for cross-book robustness tests; coverage of schools beyond the Jiangzhe tradition; and detection of rare herb pairs currently below the co-occurrence threshold (Handbook §5.3).

## How the records are checked, and why "not hand-verified" matters

Extraction runs in three stages (Handbook §2.2). In segmentation, text is split into candidate case segments using attribute markers (「屬性：」) and formula-name detection; multi-case adhesion within a single segment is a known limitation that produces a lower bound on case count (Handbook §2.2). In structured extraction, each segment is sent to a large language model (GLM-flash) with a format-stable prompt, and the model outputs patient context, symptoms, pulse, pattern, formula name, and herb list as structured fields (Handbook §2.2). In rule-based back-checking, every extracted herb and symptom must appear as a substring in the original text; this zero-LLM audit is designed to catch hallucinations (Handbook §2.2).

The back-check found an herb unseen rate of 1.3% and a symptom unseen rate of 4.6%, with 82% of cases free of extraction error (Handbook §2.2). The quality table reports the same audit under its own headings: herb extraction error 2.7% and symptom extraction error 6.6% (these also count missed and mis-split tokens), the same 82%, and the herb figure again as "hallucination rate <1.3%" (Handbook §2.3). The source calls these numbers the quality contract: every downstream number inherits these error rates, and the perturbation experiments in Volume 2, Chapter 9—audit instrumentation, not the subject of this volume—quantify their impact on final grades (Handbook §2.3).

Human review sits alongside machine checking as a gate. After extraction, a random sample of flagged cases undergoes human review, in which the reviewer checks whether the structured extraction matches the source text; the review is single-reviewer, disclosed as a limitation, with a dual-expert κ upgrade path reserved (Handbook §3.1). The deterministic audit engine (v87.3) encodes a 102-item FMH catalog (exact match), 36 shi-ba-fan pairs (十八反, "the eighteen antagonisms", as counted in the official pharmacopoeia), 10 shi-jiu-wei pairs (十九畏, "the nineteen incompatibilities"), 12 pregnancy-taboo herbs, and false-friend exclusions such as 香附子 (xiangfuzi, Cyperus rhizome) ≠ 附子 (fuzi, aconite), where one herb's name contains the other's as a substring (Handbook §3.2, Ch.4 §4.3). Its self-test reports 15/15 assertions passing and a median latency of 0.05 ms per audit (Handbook §3.2). The falsification registry registers research claims (67 in the parent handbook's chapter text, 73 in the repository's current README) with pre-written death conditions: each specifies the assertion, the threshold that would kill it, and the script that tests it (Handbook §3.3). These engines are instrumentation for checking the record, not evidence that any substance or formula works.

The phrase "not hand-verified" matters because the 619,440 statements are machine-extracted and not verified item by item by hand (Handbook §5.3). Human review covers a random sample of flagged cases, not every record (Handbook §3.1). Machine extraction is not line-by-line human verification, and the error rates above should travel with any use of the numbers (Handbook §2.3).

## What the corpus is good for, and what it is not

The source states four limits. **Temporal and regional bias:** the corpus centers on Ming–Qing and early Republican clinical practice, with Jiangzhe school predominance; herbs popular in other schools or regions may be underrepresented, the historical window does not cover pre-Ming practice, and zero-record findings are facts about the corpus period, not about the substances (Handbook §6.1). **The vocabulary domain gap:** the symptom normalization vocabulary is the Shanghan Lun domain (208 terms), while Ming–Qing case records use colloquial symptom descriptions that do not map to this classical vocabulary; only 30% of the 1,429 unique symptom words in the corpus can be mapped to the 208-term vocabulary, and the source calls this a lexical gap—a domain-level non-overlap, not a synonym variation problem (Handbook §6.2). This counts distinct word forms: about 3 in 10 of the 1,429 different symptom expressions could be matched to the 208-term list. It is not a statement about the share of symptom mentions, which the source does not give. **No dose data:** the corpus does not capture dosage information, so two prescriptions with the same herb list but different doses are indistinguishable, and individualized dosing practice is invisible to the schema (Handbook §6.3). **No outcome data:** the corpus records what was prescribed, not what happened; treatment-to-outcome mapping requires the 转归 (outcome) column, which is not systematically present in classical case books, and the N-of-1 design (Volume 2, Chapter 14) is the response, generating outcome data prospectively (Handbook §6.4).

The uses the source names for the expanded corpus are higher statistical power for cross-book robustness tests, coverage of schools beyond the Jiangzhe tradition, and detection of rare herb pairs currently below the co-occurrence threshold (Handbook §5.3). The corpus is not evidence that any substance or formula works: zero-record findings are facts about the corpus period, not about the substances (Handbook §6.1), and the record captures prescriptions without dose or outcome data (Handbook §6.3–§6.4).

## Access

Downloads, the data dictionary and licences are listed in the volume's Appendix.

