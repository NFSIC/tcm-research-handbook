# Ch. — How to read the numbers

> status: DRAFT — written by the International Division window as a reader's aid; awaiting expert review (owner: domain window; bilingual QA + publication: International Division)

## Locked sources

- Standard statistical meanings, restated in plain words; contains no project numbers

## Beats (suggested structure)

- One page defining every statistical term used in Chapters 5–8, in the order a reader meets them
- A short note on the difference between "describes this corpus" and "proves something"

Guardrail that applies to every chapter: this volume teaches the domain; audit/benchmark material
appears only where the source asset requires it, labeled as instrumentation.

This page defines the terms used in Chapters 1 to 5 and in the plain-words part of Chapter 6.
Part 2 of Chapter 6 uses further mathematical terms that are not defined here; it is written
for readers who already have them, and nothing in the rest of the book depends on it. Each definition says what the term means in
plain words and, where it matters, what it does **not** mean. No number in the volume depends on
understanding the mathematics; a reader who knows what the words mean can follow every argument.

## Counting

- **support** — the number of distinct cases in which a substance appears. A case that mentions
  the substance twice counts once. Support measures how *widely* a substance was used. "Widely" means within these records: it does
  not measure use across China or across all periods.
- **co-occurrence** — the number of distinct cases in which a substance and a particular symptom
  appear together.
- **baseline** — the yardstick a symptom is measured against: how often that symptom appears
  in a fixed reference set. In this study the reference set is not the case records but the 101
  formulas of a classical text, the *Shang Han Lun*, with symptoms normalised to 208 terms. An
  outside yardstick avoids measuring the records against themselves, but it imports whatever
  that text emphasises; Chapter 2 shows what happens when a different yardstick is used.
- **lift** — how much more often a symptom appears with a substance than the baseline would lead
  one to expect. A lift of 3 means "three times the baseline rate". Lift is a *ratio*, not a
  probability and not a test. For a substance that appears in a very large share of all cases, the comparison settles
  towards one number: how common the symptom is in this corpus divided by how common it is in the
  reference set. That ratio is close to 1 where the two agree, so such a substance tends to show
  lift near 1 whatever its symptoms. That is arithmetic, not a finding about the substance.
- **registry pair** — a substance–symptom association that passes a fixed rule (enough
  co-occurrences and enough lift). Pairs are curated associations, **not** discoveries or
  evidence of effect.
- **threshold** — a cut-off value fixed in advance. Results are always stated *at* the stated
  thresholds; moving a threshold can move a result.

## Overlap and similarity

- **Jaccard index (J)** — a similarity between two lists, from 0 (nothing in common) to 1
  (identical). It is computed as shared items divided by all items in either list.
- **adjusted Rand index (ARI)** — a similarity between two groupings of the same objects,
  corrected for agreement that would happen by chance. Near 0 means the two groupings are
  roughly unrelated.
- **Spearman's ρ (rank correlation)** — whether two rankings put the same items near the same
  positions. Near 1 means the orders agree; it says nothing about the actual values.
- **AUC** — a score from 0.5 (no better than chance) to 1 (perfect) for how well a quantity
  separates two groups.

## Uncertainty

- **confidence interval (CI)** — a range around an estimate. A 95% interval is built so that,
  if the study were repeated many times, about 95% of such ranges would contain the true value.
  A wide interval means the estimate is imprecise.
- **percentile interval** — a range taken from the middle of a set of simulations. It describes
  how the simulations varied; it is **not** a confidence interval and should not be read as one.
- **bootstrap** — estimating uncertainty by re-sampling the data many times, each time drawing
  the same number of cases *with replacement*, and watching how much a result moves.
- **grade-flip probability** — in the bootstrap, the share of re-samples in which a substance's
  grade comes out different from the published one. High means the grade sits near a boundary.
- **Monte Carlo standard error (MC SE)** — how much a result from a simulation would wobble if
  the simulation were run again with different random numbers.
- **permutation null** — a "no real association" world built by shuffling the data at random
  many times, keeping some structure fixed. Whatever the rule finds in that world is what it
  would find *by chance*.
- **empirical false discovery rate (FDR)** — here, the expected number of chance entries
  divided by the observed number of entries. It is an average over the whole registry; it does
  **not** say which particular pairs are the chance ones, and it is not a per-pair probability.
  Concretely: the published list has 130 entries. Shuffling the records and re-running the rule
  produced lists averaging 46.2 or 59.2 entries, depending on the shuffle, which is 36 or 46
  percent of 130.
- **p-value** — how surprising a test result would be under a stated "no difference" or "no
  association" model. A small p-value is evidence against that model; it is not the probability
  that a finding is true, and not evidence that a treatment works.
- **multiple comparisons / Holm correction** — when many tests are run, some will look
  "significant" by luck. A correction raises the bar so that the *family* of tests keeps its
  error rate. A result that does not survive the correction is reported as preliminary.
- **McNemar's test** — a test for two methods tried on the same items: it looks only at the
  items they got right and wrong differently.
- **Fisher's exact test** — a test for whether two small counts differ more than chance would
  explain.
- **kappa (κ)** — how much two independent annotators agree, beyond the agreement chance would
  produce. A result described as "pending κ" is waiting for that agreement check and is
  therefore labelled exploratory.

## Models and simulation

- **emission model** — the assumed probability that a feature gives a "yes" answer under a given
  formula. It is a stipulated model, not a measurement of patients.
- **greedy strategy** — at each step, ask the question that gives the largest expected
  information gain right now. It is a reasonable rule, not a provably optimal one.
- **posterior** — the model's current belief about which formula is the answer, after the
  answers so far.
- **simulated patients** — cases generated from the model, not real people. Results from them
  describe the model.
- **zero model (null model)** — a deliberately altered copy of the data in which the thing being
  studied has been destroyed. If the result still appears there, the result cannot be attributed
  to that thing. Showing this is a *limit* on a claim, not support for it.
- **concept lattice** — a way of listing which combinations of features are shared by which
  formulas, organised from the most general to the most specific.
- **attractor** — a stable state toward which a dynamic system settles; used here as a model of
  how a judgement stabilises as evidence accumulates.

## Describing versus proving

A useful habit throughout: ask whether a sentence **describes this corpus** or **claims something
general**. "This substance appears in N cases" is a description. "This substance is
well evidenced" or "works" would be a general claim, and the corpus cannot support it: it holds
no doses and no outcomes, its records were extracted by machine, and its coverage is weighted
toward certain periods and schools. The volumes state their numbers so that the first kind of
sentence can be checked; they do not make the second kind.
