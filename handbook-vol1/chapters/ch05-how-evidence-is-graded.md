# Ch. — How evidence gets graded

> status: DRAFT — compiled from B2; awaiting expert review (owner: domain window; bilingual QA + publication: International Division)

## Locked sources

- B2 preprint, methods section (incl. uncertainty audit)

## Beats (suggested structure)

- The grading rule set, restated for readers
- The uncertainty audit and what tiers A–D mean — official descriptor translation TO FILL
- Known limits of rule-derived grading

Guardrail that applies to every chapter: this volume teaches the domain; audit/benchmark material
appears only where the source asset requires it, labeled as instrumentation.

## Why grades at all

China's food–medicine homology (食药同源) catalog admits designated substances for food use in three batches: an 87-item base list (2002), six additions (2019), and nine additions (2023), reaching 102 items (B2 §1.1). Catalog admission is a regulatory act, not a statement about how much classical clinical evidence attaches to each substance (B2 §1.1). Checking the easy inference that catalog membership implies historical evidence requires counting how often each substance appears in the historical record, and in what company—which symptoms, which formulas (B2 §1.1).

These A–D letters belong to this project's counting rule. They are not grades of clinical-trial

evidence, and they cannot be turned into treatment recommendations. A grade answers that counting
question. It describes historical documentary frequency only, not safety or efficacy in the modern sense; the study provides no dose, safety, or modern-efficacy information (B2 §4.1). Historical real-world-data grading complements GRADE-type trial grading: it answers at the population-of-cases level what the accumulated clinical record supports, not dose, causality, or modern-safety questions (B2 §4.3). The registry serves evidence stratification and verification-target setting rather than efficacy adjudication; it is a prioritization input, not a verdict (B2 §1.2).

## The four ingredients

All 102 substances were matched across 4,259 cases from 28 classical case books by exact name, processing-suffix matching, and a same-origin alias table, excluding near-relatives (B2 §2.1–§2.2). The four ingredients are (B2 §2.3):

- **Support** is the number of distinct cases matched to a substance, case-level deduplicated (mentioning it twice counts once), so it reflects distinct consultations rather than one case's verbosity.
- **Lift** is lift(s,c) = [co-occurrence(s,c)/support(s)] / baseline(c), where co-occurrence(s,c) counts distinct cases in which substance s and symptom c both appear.
- **Baseline** is baseline(c), the frequency of symptom c across the 101 Shang Han Lun v2 registry formulas; symptoms are normalized to the Shang Han Lun symptom vocabulary of 208 terms.
- **Registry pair**: an association enters the registry when co-occurrence ≥3 cases and lift ≥3.

The criterion is a pre-specified descriptive filter for registry membership, not a significance test; no multiplicity correction was applied across the 102 × 208 association scan, and pairs are curated associations rather than discoveries (B2 §2.3). One structural property is declared: for a near-ubiquitous substance, lift is pulled toward the corpus-to-registry frequency ratio (≈1 where the two agree) by construction, so a B-grade "zero pairs" under ubiquity does not indicate absence of association (B2 §2.3; §3.4).

In plain words: a substance used in a very large share of cases will appear alongside almost any
symptom, so its lift settles near the ratio between the symptom's frequency in this corpus and in
the reference set. Zero pairs for such a substance means "it goes with everything", not "it goes
with nothing".

## The grading rule

The rule has four tiers (B2 §2.4):

- **A — "evidenced fingerprint":** support ≥30 cases and ≥3 registry pairs.
- **B — "preliminary fingerprint":** support ≥10 cases.
- **C — "scarce":** 1–9 cases.
- **D:** zero cases. (The substance ID cards in Chapter 3 label this tier "no record in corpus"; B2 also calls these "zero-record" substances. All three wordings mean the same rule: zero matched cases in this corpus.)

The tier names are B2's own. "Evidenced" here means *seen in the records*, not *shown to work*, and
"fingerprint" means a recognisable, repeated pattern of symptoms. In plain words: A = found in at
least 30 case records, with at least 3 symptom associations that pass the counting rule.

The two dimensions are deliberately independent: support measures breadth of historical use; registry pairs measure concentrated, above-baseline symptom association (B2 §2.4). High support alone does not give tier A: a substance above the support floor with fewer than 3 pairs stays B. In the boundary check, Heizhima (31 cases, 2 pairs), Zisu (29, 2 pairs), and Xiangru (28, 2 pairs) remain B at every support threshold, while Dingxiang (34, 3 pairs) is A at the 25 and 30 support thresholds and drops to B at 35 (B2 §3.6).

## What came out

Of the 102 substances, 21 are grade A, 51 are grade B, 17 are grade C and 13 are grade D. B2
writes this as A21/B51/C17/D13 and breaks it down by the batch in which each substance entered the
list (B2 §3.1):

| Grade | 2002 base (n=87) | 2019 added (n=6) | 2023 added (n=9) | Total |
|---|---|---|---|---|
| A | 20 | 0 | 1 | 21 |
| B | 42 | 4 | 5 | 51 |
| C | 15 | 1 | 1 | 17 |
| D | 10 | 1 | 2 | 13 |

Grades are criterion-conditional: A21 is quoted at lift 3.0 / support 30 / pairs 3; high-support substances are structurally disadvantaged on lift (B2 §3.1; §2.3).

The 21 A-grade substances are headed by Shengjiang (190 cases), Ejiao (178), Ganjiang (177), Taoren (168), Rougui (131), Mugua (109), Maiya (103), and Yuzhu (88) (B2 §3.2). The exemplar is Gegen: 85 cases and 5 registry pairs, topped by lift 22.0 for dry-mouth-thirst; all five pairs are co-annotated in the classical formula registry by Gegen Tang (葛根汤). (The substance card in Chapter 3 lists only four of these five pairs: the ID-card registry stores at most four pairs per substance.) Two of the five are resampling-sensitive: their bootstrap intervals include lift values below the registry threshold (B2 §3.2, Table 2).

Evidence takes two forms (B2 §3.4): "focused" substances concentrate high-lift associations, while "diffuse" substances show high usage with few or no qualifying pairs. Of the 51 B-grade substances, 21 have zero registry pairs despite substantial support—Shanyao (134 cases, 0 pairs), Jinyinhua (165, 0), Tiepishihu (226, 0). At the extreme, Gancao (912 cases) and Fuling (947 cases), the two most-used substances, are both B-grade with only one registry pair each, because a substance used in a very large share of cases tends to show lift close to the ratio
between the symptom's frequency in this corpus and its frequency in the reference set. The distinction is not a ranking of value (B2 §3.4). B2 prints the pinyin of Dendrobium officinale stem as "Tiedishihu"; the catalogue spells it *tiepishihu* (card B11).

Thirteen substances have zero matched cases in the entire 4,259-case corpus: Wushaoshe and Fushe (two snake species), Daidaihua, Yuganzi, Shaji, Luohanguo, Yuxingcao, Zhijuzi, Juju, Huangjiezi, Lingzhi, Duzhong-ye, and Shannai (B2 §3.3). Ten belong to the 2002 base list and three to later additions (Shannai 2019; Lingzhi and Duzhong-ye 2023) (B2 §3.3). Two, Huangjiezi and Duzhong-ye, are declared scope artifacts: catalog and corpus names denote different substances or parts, so zero counts reflect matching scope rather than historical absence (B2 §3.3; §2.2). The substantive zero-record rate rises with batch recency—9/87 vs. 2/15—but all three counting calibers are non-significant (Fisher exact P=.40, .38, and .66; substantive rates 10.3% vs. 13.3%), a directionally consistent but statistically non-demonstrable trend at current batch sizes (B2 §3.3). In plain words: of the 87 substances listed in 2002, 9 left no trace in the case books; of the 15 added later, 2 did. Newer additions being less well recorded would make sense, but with numbers this small the difference could easily be chance, and the authors do not claim it.

B2 asks for a responsible reading of these negative results (B2 §4.2). A D-grade substance may be genuinely absent from period practice (most likely for modern-popular items); present under vocabulary outside the corpus normalization (addressable by alias expansion; the alias table is deliberately conservative); or present in books outside the 28-book corpus (addressable by corpus expansion). Two paths were tested: an alias probe of 24 additional historically documented aliases yielded one case (Zhijuzi via jijuzi), far below the ≥3-case reversal threshold, and all eleven substantive D items held; a cross-corpus probe against the 42-book annotation corpus (13,940 entries; semi-independent only, because the two corpora partly overlap in source books) found zero of the 13 D substances gain ≥3 entries there, reproducing support ranking at Spearman ρ=0.831 (B2 §4.2). The D list is a concrete verification target for corpus expansion, not a value judgment; zero classical records is a fact about the corpus period, not a verdict on the substances (B2 §4.2; §3.3).

## How sturdy the grades are

**Threshold scan.** Nine parameter combinations were scanned: lift ∈ {2.5, 3.0, 3.5} × (support-A, support-B) ∈ {(25,8), (30,10), (35,12)}, with the pairs-A floor fixed at 3; the pairs lever was not scanned (B2 §2.5). A priori robustness criteria were D-set Jaccard ≥0.8 and A-set Jaccard ≥0.7 against the base combination (B2 §2.5). The D set is invariant across all nine combinations, but this is by construction—D means zero matched cases and matching is threshold-free—so it is a consistency check, not a sensitivity finding (B2 §3.5). The A set is the substantive result: at fixed lift 3.0, support thresholds 25/30/35 give A-sizes 21/21/20 (Jaccard vs. base 1.000/1.000/0.952); across lift 2.5→3.5 it ranges 28→16 (minimum Jaccard 0.714), and a ±0.5 lift change swings A-set size by 43% (16–28). B2 states plainly that the headline A21 is a statement at the specified criterion (lift 3.0), stable to support perturbation, and that the lift criterion—not the data—determines where the A/B boundary falls (B2 §3.5; §4.3).

**Replication.** An independent re-implementation of the full matching pipeline—not a re-run of the original script—reproduced support counts for 102/102 substances exactly (agreement rate 100%) (B2 §2.5; §3.5).

**Uncertainty audit.** The audit returned one failed hypothesis and three measured properties:

*In plain words, before the technical statements:* the study shuffled which symptoms belonged to
which cases and ran the rule 200 times. The shuffled data still produced lists 36–46 percent as long
as the real one, against a target of 10 percent, so this check is reported as failed. The study also
re-drew the cases at random 200 times: 8 substances changed grade in more than half of the
re-draws and 31 in more than 30 percent, while no D grade changed.

- **H1, permutation-null false discovery—not supported under either null.** Cases' matched-substance sets are held fixed while the case→symptom-set assignment is permuted across the corpus (200 permutations), recomputing the registry per permutation; empirical FDR = mean(null-entry count)/observed count, with a pre-specified 10% threshold (B2 §2.6). Under the whole-corpus null, the criterion would be expected to admit 46.2 null entries by chance (spread across permutations: SD 8.6, with the middle 95% of permutations lying between 28 and 65). The observed registry has 130 entries. The resulting empirical FDR is 0.36 (interval 0.22–0.50). Stricter book-stratified null (post-review extension, flagged): expectation 59.2 (42–78), FDR 0.46 (0.32–0.60) (B2 §3.7). Overall, the criterion is expected to generate null entries equivalent to 36–46% of observed registry size (a mean null-entry fraction, not a per-pair q-value) (B2 §3.7). The support-stratum decomposition (post-review extension) gives FDR 0.34–0.45 for high-support (≥50 cases) and 0.44–0.51 for mid-support, similar across strata (descriptive; no between-stratum test), so reliability is not rescued by restricting to its strongest members (B2 §3.7). Consequence: registry pairs are descriptive curations and hypothesis-screening candidates, not validated discoveries.
- **A1, bootstrap grade stability.** Case-level bootstrap of the whole corpus (B=200) gave per-substance grade flip probabilities (reporting rule flags flip >0.3): 8 substances have grade-flip probability >0.5 and 31 >0.3. The A/B and B/C boundaries carry quantified uncertainty, while the D set never flips (B2 §2.6; §3.7).
- **A2, dual-baseline sensitivity.** A corpus-internal symptom baseline yields 200 entries versus 130 external, overlapping at Jaccard 0.25 (A sets 31 vs. 21). The baseline choice materially shapes the registry; B2 retains the external Shang Han Lun baseline and discloses the internal registry in full (B2 §3.7).
- **A3, extraction-error perturbation.** Herb tokens corrupted at random at the audited 2.7% error rate (10 repetitions) flip on average 2.6/102 grades (2.5%)—robust under the pre-specified ≤5% band (fragile band >20%). Symptom-token error (6.6%) was not perturbed, so this is a lower bound on total extraction-error sensitivity (B2 §2.6; §3.7).

## The "internally locked, untimestamped" caveat

Before any analysis, the plan was fixed in an internally locked document dated 2026-11-12, deposited with the supplement (B2 §2.6). B2 states what that carries: no independent third-party timestamp; an attestation, not proof; all "a priori / pre-specified" statements should be read as internal documentation, not registration evidence (B2 §2.6). External timestamped registration (OSF) is pending an account, at which point the wording may be upgraded; "preregistered" is not used until a verifiable OSF timestamp exists (B2 title note; §2.6). For a reader, the plan's locked status—and the pre-specified character of thresholds, scan criteria, and analysis choices—rests on the authors' internal record, not an independent, publicly verifiable timestamp (B2 §2.6; Data and Code Availability).

The locked part comprised H1, A1, A2, A3 and their thresholds; the book-stratified permutation null and support-stratum FDR decomposition were a post-review extension, added after external review and flagged in the deposited plan, with results labeled wherever reported (B2 §2.6). The authors attest that no post-hoc parameter tuning occurred and that the primary hypothesis—which failed—is reported as failed (B2 §2.6).

## Known limits

Extraction error was audited at 2.7% (herb tokens) and 6.6% (symptom tokens), with 82% of cases error-free (B2 §2.1). B2 lists these known limits (B2 §4.4):

- Corpus period and school weighting (Jiangzhe–Ye-school predominance).
- Symptom vocabulary bounded by the 208-term Shang Han Lun domain, a known cross-domain vocabulary gap in the sister literature.
- Conservative alias admission may undercount (bias direction: toward D/C).
- Registry entries carry an expected 36–46% permutation-null fraction across whole-corpus and book-stratified nulls, similar across support strata (descriptive; no between-stratum test).
- Grade assignments are robust to herb-token extraction error (2.5% churn at the audited 2.7% token-error rate)—a lower bound, since symptom-token error (6.6%) and case-segmentation error were not perturbed—but carry bootstrap uncertainty at the A/B and B/C boundaries (31 substances with flip probability >0.3).
- Baseline dependence: external vs. corpus-internal overlap Jaccard 0.25 (both published).
- Permutation audit limited to 200 permutations per null; reported FDR ranges are 2.5–97.5th percentile intervals, not confidence intervals (precision ±0.04–0.05).
- Unmodeled: the Gegen exemplar's five-pair co-annotation by Gegen Tang shares Shang Han Lun provenance between vocabulary and formula registry and may partly reflect a common annotation source rather than fully independent clinical concentration (B2 §3.2).

B2's position is explicit: nothing in this registry constitutes a therapeutic claim; grades describe historical documentary frequency only (B2 §4.1).

