# Words used in this book, and questions readers ask

## Part 1 — Words

Each entry gives the plain meaning first, then the common mistake. The guide "How to read the
numbers" gives fuller definitions of the statistical terms; this list covers the words of the
subject as well.

### The subject

- **food–medicine homology (食药同源)** — substances that serve both as food and as medicine; also used, in this book, for the official
  Chinese list of such substances, which admits them for food use. Currently 102 entries.
  *Mistake:* thinking that being on the list is a statement about evidence. It is a regulatory act.
- **the catalog** — the same list. It was built in three batches: 87 items in 2002, 6 added in
  2019, 9 added in 2023.
- **case book (医案)** — a physician's own record of consultations.
- **case** — one consultation, reduced to six columns: book, symptoms, pulse, pattern, formula,
  herbs.
- **corpus** — the set of records being counted. Two appear in this book: the **28-book, 4,259-case
  corpus**, on which the grades are built, and a **597-book corpus of 619,440 statements**.
  *Mistake:* mixing the two counts. They count different things.
- **statement** — the unit of the larger corpus: one line of text from a book that says what a
  formula or herb is used for, with labels recording where it came from. A case is a consultation;
  a statement is a line of evidence.
- **formula (方劑)** — a named prescription, usually ending in a word for its form: *tang*
  (decoction), *san* (powder), *wan* (pill), *yin* (drink). "With additions" (加味) means an
  ingredient was added to a base formula.
- **herb (藥味)** — one ingredient of a formula. Some are animal or mineral.
- **pattern (證型, *zheng*)** — a traditional diagnostic description, such as "wind-heat" or
  "liver qi stagnation". *Mistake:* reading it as a modern disease name. It is a way of
  classifying a presentation.
- **alias** — another name for the same substance, often a processed form. Records using an alias
  are counted under the same card.

### The grades

- **grade, or tier (A, B, C, D)** — a band describing how often and how concentratedly a substance
  appears in the written record. A: 30+ cases and 3+ pairs. B: 10+ cases without meeting both. C:
  1–9 cases. D: 0 cases.
  *Mistake:* reading the letters as a ranking of value, usefulness or safety. They are not.
- **support** — the number of distinct cases naming a substance. Measures how *widely* it was used.
- **co-occurrence** — the number of distinct cases naming both a substance and a particular
  symptom.
- **baseline** — the reference rate for a symptom, taken from a fixed reference set (the Shang Han
  Lun formula registry) rather than from the case corpus itself.
- **lift** — how much more often a symptom appears with a substance than the baseline would lead
  one to expect. 3 means three times the reference rate. It is a ratio.
  *Mistake:* reading a high lift as strong evidence. A substance used in a very large share of
  cases has its lift pulled towards the ratio between the symptom's frequency in this corpus and in
  the reference set (near 1 where the two agree), and a high lift on a few cases means little.
- **registry pair** — a substance–symptom association that passes the rule: at least 3 cases
  together and a lift of at least 3. *Mistake:* reading pairs as discoveries. They are curated
  associations.
- **threshold** — a cut-off fixed in advance. Results are stated *at* their thresholds.
- **focused / diffuse** — two forms evidence takes. Focused substances concentrate high-lift
  associations. Diffuse substances are widely used with few or no qualifying pairs.
- **zero-record substance** — one of the 13 substances with no matched cases.
  *Mistake:* reading "zero-record" as "never used". It means not found in these records.
- **batch** — the administrative group a substance entered the list in (2002, 2019 or 2023).

### How sure the numbers are

- **extraction** — the process by which a language model turned book text into six-column rows.
- **back-check** — a rule that requires every extracted herb and symptom to appear in the original
  text. It catches invented items.
- **permutation null** — a "no real association" copy of the data made by shuffling. What the rule
  finds there is what it would find by chance.
- **empirical false discovery rate (FDR)** — the expected number of chance entries divided by the
  number of entries observed. Here 0.36 (0.46 under a stricter check).
  *Mistake:* reading it as "36 percent of pairs are false". It is an average for the whole list and
  does not say which pairs.
- **bootstrap** — re-sampling the cases many times to see how much a result moves.
- **grade-flip probability** — the share of re-samples in which a substance's grade changes. High
  means the grade sits near a boundary.
- **percentile interval** — the range covered by the middle of the re-samples.
  *Mistake:* reading it as a confidence interval. It is not one.
- **Jaccard index** — a similarity between two lists, from 0 (nothing in common) to 1 (identical).
- **pre-specified** — fixed before the analysis. Here the plan was locked in an internal document
  with **no independent timestamp**. *Mistake:* calling the study "preregistered". The authors do
  not.
- **recomputable** — every grade can be recalculated from released scripts and seeds. An
  independent re-implementation reproduced all 102 support counts.

### Regulation

- **GRAS** — "Generally Recognized as Safe", a US food status.
- **DSHEA** — the US law under which dietary supplements are regulated.
- **BOTH / FMH-only** — in the comparison with US rules: BOTH means a substance also has a US
  food-use pathway; FMH-only means it is on the Chinese list without one in that mapping.
- **preprint** — a paper posted openly before journal peer review. The five papers cited most in this
  book are preprints by the same group as this volume.

### Markers in the text

- ⚠ — an English name awaiting confirmation.
- \* — a proposed translation with no published source.
- **Draft translation** — machine-rendered text, not checked by an expert.

## Part 2 — Questions readers ask

**Does grade A mean the substance works?**
No. Grade A means at least 30 case records name the substance and at least 3 symptom associations
pass a counting rule. The records contain no doses and no outcomes.

**Then why grade at all?**
Because the list itself says nothing about evidence. A grade gives each of 102 substances a place:
widely used with a distinctive symptom pattern; widely used without one; rarely recorded; or not
recorded. It also shows which substances are worth investigating first.

**Licorice appears in 912 cases. Why is it grade B and not A?**
Because it appears in so many cases. For such a substance, lift settles near the ratio between
the symptom's frequency in this corpus and in the reference set, so few of its symptom
associations become distinctive enough to pass the rule. Licorice and poria (947 cases)
are the two most-used substances in the corpus, and both are grade B with one registry pair each.
This is arithmetic, not a judgement about either substance.

**Thirteen substances have no records, yet they are on the official list. Does that mean they were never used?**
No. The study gives three possible reasons: the substance was genuinely absent from the period's
practice (most likely for items popular today); it was used under a name the matching did not
recognise; or it appears in books outside the 28-book corpus. Two of the thirteen are declared
scope artifacts, where the list and the corpus name different substances or parts.

**Are the substance–symptom pairs real?**
They are associations in the record that pass a stated rule. By the study's own check, a list of
the same size would be expected to contain chance entries equal to 36–46 percent of its length.
The study set a target of 10 percent and reports that it failed. The pairs are things to
investigate.

**Is the study preregistered?**
No. The plan was locked in an internal document before analysis, but it has no independent
timestamp. The authors call it an attestation, not proof, and do not use the word "preregistered".

**Were the old records checked by hand?**
Not one by one. A language model extracted the rows, and a rule-based check required every herb
and symptom to appear in the original text. In the audit, 82 percent of cases were free of
extraction error; the error rates are 2.7 percent for herb words and 6.6 percent for symptom
words. Every number computed from the case rows inherits these rates.

**Can I check the numbers myself?**
Yes. The grades are recomputable from released scripts and seeds, and the corpus file is packaged
with the study's supplement. Appendix A lists the files and how to cite them.

**Why does the text say kudzu root has five pairs, but its card shows four?**
The card registry stores at most four pairs per substance. The study's table has five for kudzu
root. The book notes this where it occurs.

**Why does the number of grade A substances change in different chapters?**
It does not change, but its stability is tested. At the chosen lift cut-off there are 21 grade A
substances. Across the lift cut-offs the study scanned, the count ranges from 16 to 28. The
headline "21" holds at the stated rule.

**Are the records trustworthy?**
Partly. A second, independent implementation of the matching reproduced all 102 support counts
exactly. But the corpus is weighted toward certain periods and schools, the records hold
prescriptions without doses or outcomes, and the extraction has measured error.

**What is the difference between 4,259 cases and 619,440 statements?**
They are counts in different units. A case is one consultation with six columns. A statement is a
line of text saying what a formula or herb is used for. The larger corpus has been read by machine
and is not verified item by item. The grades in this book are built only on the 4,259 cases.

**Does US food status agree with the grades?**
Loosely. Of 21 grade A substances, 20 also have a US food-use pathway. Of 13 grade D substances, 6
do. The study calls this descriptive and non-causal, and notes it is imperfect in both directions.

**Why are many formulas and patterns left in Chinese?**
So that a reader can copy them into a dictionary or search engine and find the original. Where an
English rendering is given, it is a reading aid. Draft translations have not been checked by an
expert.

**Why does the book include a benchmark for AI models?**
As an instrument, not as the subject. It is placed in an appendix and labelled as instrumentation.

**Is any of this medical advice?**
No. Nothing in this book recommends taking, avoiding, buying or prescribing anything.

### Used only in Chapter 6, Part 2 (skippable)

The guide "How to read the numbers" does not define these. Nothing in the rest of the book depends
on them. Each is given in one sentence so that a reader who wanders into Part 2 is not left guessing.

- **prior** — a belief assumed before evidence is added.
- **diagnostic cascade** — the step-by-step adding of information layers, which reduces the number of formula pairs that cannot be told apart.
- **extent / covering relation** — in a concept lattice, the items that share a combination; and the link from a general group to a more specific one.
- **CbO algorithm** — a procedure for listing every group of a concept lattice.
- **bipartite** — a network with two kinds of item (here formulas and symptoms), linked only across kinds.
- **spectral clustering / spectral axis** — a way of finding groups in a network from its overall structure; the "spectral axis" is the main direction along which the items differ.
- **Fiedler AUC** — a score for whether a proposed two-way split (here yin versus yang) is the main dividing line of a network. 0.5 means no better than chance.
- **set cover / Chvátal greedy bound** — a classic problem of covering everything with as few items as possible; the bound is a limit on how well the simple one-step-at-a-time rule can do.
- **Fano-type bound** — a heuristic estimate, from information theory, of a floor on the questions needed; not a proven bound.
- **Zipf prior** — an assumed pattern in which a few answers are very common and most are rare.
- **degree-preserving rewiring** — randomly reconnecting a network while keeping each item's number of links.
- **Hopfield network** — a simple model in which a stored pattern is completed from partial cues; used here as a model of a judgement settling.
- **quantile** — a value below which a given share of results falls.
- **watershed** — the authors' name for the measured accuracy gap between the two questioning policies (with and without "no" answers).
- **phase transition** — a sudden change in behaviour as a quantity crosses a threshold. Here it is a hypothesis awaiting testing, not an observation.
