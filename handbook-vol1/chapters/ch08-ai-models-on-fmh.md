# Ch. — How AI models perform on FMH compliance

> status: DRAFT — compiled from B1; awaiting expert review (owner: domain window; bilingual QA + publication: International Division)

## Locked sources

- B1 / audit-chain package

## Beats (suggested structure)

- Short chapter: what the benchmark measures (catalog compliance/contraindication/indication matching)
- Headline numbers with CI caveat; pointer to Volume 2 for the machinery

Guardrail that applies to every chapter: this volume teaches the domain; audit/benchmark material
appears only where the source asset requires it, labeled as instrumentation.

This chapter describes an instrument, not the subject: it presents ShiYao-Bench v2, a benchmark measuring how large language models (LLMs) handle food–medicine homology (FMH, 食药同源) tasks, and treats it throughout as a measuring tool rather than the domain itself.

## What the benchmark measures

ShiYao-Bench v2 has 300 items in three tracks of 100, generated from a fixed seed (20261111) so the set is reproducible (B1 §2.1, §2.3).

- **T1, catalog compliance**: 61 formulas of 3–6 herbs contain 1–3 herbs outside the catalog (pool of 135 names); 39 are fully in-catalog. Ground truth is the engine's out-of-catalog verdict in "food mode".
- **T2, contraindication recognition**: four options — A none, B shi-ba-fan (十八反, "the eighteen antagonisms"), C shi-jiu-wei (十九畏, "the nineteen fears"), D pregnancy taboo — with 25 per class; ground truth is the engine's category verdict.
- **T3, evidence-registry judgment**: 50 positive substance–symptom pairs from 130 pairs (52 substances) meeting co-occurrence ≥3 cases and lift ≥3, plus 50 negatives.

Design principles (B1 §2.1): item-level ground truth is computed by a rule engine from published tables, with no human item labels (human judgment lives in the rule layer); classes are balanced 25/25/25/25 so the 0.25 random baseline and single-class strategies are unattractive; and anti-gaming rules apply (published scoring, 1.0/0.0 scores recomputed from logged answers, fillers drawn from the 102-item catalog so no surface rule separates the classes). T3 is explicitly a recall-of-curated-evidence task, a proxy for evidence judgment only if that registry is the downstream standard, not a test of raw-case statistics (B1 §2.3).

## What the ground truth is, and what it is not

Ground truth comes from a deterministic rule engine, not human annotation (B1 §2.1, §3.5): catalog membership by exact match over 102 items, contraindications by pair-table lookups, registry membership by a fixed criterion; the rules are a human-curated encoding of 36 shi-ba-fan pairs, 10 shi-jiu-wei pairs and 12 pregnancy-taboo herbs. That the engine "scores 100%" is true by definition — a consistency check, not an empirical accuracy result (B1 §3.5). Empirical facts are narrower: self-test 15/15, median latency 0.05 ms (P95 0.10 ms; one-time load 54 ms), and a published boundary excluding dosage, constitution and unlisted interactions. Stated limits (B1 §4.4): synthetic T2 formulas may be easy via "exotic" herbs; T3 truth rests on a 28-book corpus that expansion could shift; extraction errors propagate into T3; Chinese-language only; five models do not span the landscape.

## Headline findings

Only principal findings are given here; the leaderboard and full machinery are in Volume 2 (B1 §3.2, §3.9).

- No unaided model reached the 0.90 deployability threshold on contraindication recognition; the best was 0.840 (95% CI 0.756–0.899), with true performance at 0.90 not excluded (B1 §3.2, §4.1). The 0.90 threshold is internal, fixed in advance, not externally registered (B1 §2.5).
- Failure is localized: the strongest reasoner scored 25/25 on each actual risk class but its entire deficit was safe formulas (13/25 falsely flagged, 3 unparsable, 9 cleared). Across five models the bottleneck is recognising safety — 15–18 of 25 flagged among base models, 13–21 overall (B1 §3.2, §4.1).
- Six questions defeated all five models, all with ground truth "no contraindication"; three contain zero-record (D-graded) substances (B1 §3.9, §4.1).
- On catalog compliance the reasoning models split: 0.757 with a 3% false-pass rate versus 0.254 with 41 of 100 answers format-noncompliant (29 leaked deliberation, 12 catalog dumps) (B1 §3.2, §4.1).
- On evidence judgment four of five models matched a coin flip; the only nominal lift (0.620, P=.021) failed correction, and just six of 15 Holm tests survived (B1 §3.2, §3.9).

## When models are given the rules

Injected rules made each task in-context lookup with unchanged ground truth (B1 §3.7). Gains were capability-gated: a capable base model reached 0.940/0.960/1.000 on T1/T2/T3, the weakest 0.482 on G-T1; the strongest reasoner hit a perfect 1.000 on contraindication lookup, clearing its safe-formula warnings and format failure (B1 §3.7). The authors propose a "deployment ladder": rule layer as floor and auditor, injection for vetted models, hard gating for the rest (B1 §3.7, §4.2). Grounded explanations still drifted under pushback — 9 of 30 turns in each of two models, concentrated on clean formulas — while an output-level enforcer cut displayed drift to 0/30 without changing the models; labelled preliminary (B1 §3.8, §4.5).

## What this does not say

A benchmark score concerns a fixed, rule-defined task, not traditional medicine itself. Ground truth is a codified rule layer, and rule-layer truth and historical practice differ — a scan of the 4,259-case corpus found 73 cases (1.7%) with a codified pair, while the engine enforces the rules as a conservative food-safety stance (B1 §4.3). Nothing here shows any substance or formula works: the catalog, registry and corpus are rule sources and test inputs, not efficacy evidence (B1 §4.4).
