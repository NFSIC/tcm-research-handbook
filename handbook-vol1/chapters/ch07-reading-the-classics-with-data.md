# Ch. — Reading the classics with data

> status: DRAFT — compiled from P3 (English edition); awaiting expert review (owner: domain window; bilingual QA + publication: International Division)

## Locked sources

- P1/P3 preprints (Shanghan Lun formal/information-theoretic modeling)

## Beats (suggested structure)

- A reader's companion: what the formal models say a classic line encodes
- How a student can use this without reading classical Chinese

Guardrail that applies to every chapter: this volume teaches the domain; audit/benchmark material
appears only where the source asset requires it, labeled as instrumentation.

## 1. The question: what to ask, and when to stop

Interrogation is the first information channel of syndrome differentiation (bian-zheng), yet the source opens by noting that two formal problems remain unsolved: query selection — what to ask next — and the stopping criterion — when one may judge (P3 §1). Traditional Chinese medicine practice, represented by the Ten Questions Song, and clause 101 of the *Shanghan Lun* both imply that efficient interrogation protocols exist, but neither had been formalized. Clause 101 — "but see one syndrome pattern and it is sufficient" — is the paper's motivating line.

The quantity the study sets out to measure is the necessity of negative evidence: the *absence* of a symptom. The question is whether a "no" answer carries information on the same footing as a "yes". Everyday interrogation habits often record only positive complaints; P3 models what is lost when the negative answers are not fed back into the reasoning.

## 2. The formal corpus in plain words

The study rests on a formal corpus established in a companion study by the same authors and reused here (P3 §2.1). It contains 78 formulas, 209 symptoms, and 74 herbs, plus 20 time-layer types. "Formulas" are the classical prescriptions of the treatise; "symptoms" are the manifestations a practitioner could ask about; "time-layer types" are features tied to the stage or timing of illness. Composition and clause citations were hard-verified against the full 398-clause text of the Song edition, both at 100% (P3 §2.1). Primary and occasional symptoms are separated by a fixed two-pass annotation protocol with text-arbitration tie-breaking. The double-annotation κ pilot is preregistered but not yet complete; until κ is reported, the results of §3.1 are treated as exploratory.

Questions are represented as yes/no queries about one feature at a time. For each formula, the model gives the probability of a "yes" answer: a primary symptom p₁ = 0.9, an occasional symptom p_or = 0.5, an irrelevant feature p₀ = 0.05, and for time-layer features p_time_yes = 0.8 while p_time_no = 0.15 (P3 §2.2). Four strategies are compared (P3 §2.2): *greedy*, which asks the feature with maximal expected information gain; *greedy_yes_only*, in which negative answers do not update the posterior — modelling the habit of recording only positive complaints; *random*; and *common*, ordered by prevalence. Interrogation stops when the posterior reaches 0.9 or when no positive-gain feature remains. "Posterior" here simply means the model's current belief about which formula is the answer.

## 3. The watershed result

The central comparison pairs the two greedy strategies on the same simulated patients (common random numbers, P3 §2.3). With 300 simulated patients, the strategy that updates on both "yes" and "no" answers reached accuracy 0.83 (Monte Carlo standard error 0.022) in 20.4 questions, while the positive-only strategy reached 0.48 (MC SE 0.029) in 29.7 questions (Table 1). Random ordering reached 0.25 and prevalence-ordered "common" reached 0.50. The mean per-patient paired difference is 0.35, with a bootstrap 95% CI [0.29, 0.41] (B = 2,000, resampling unit = simulated patient), and McNemar p < 1e-9 in all four sensitivity configurations.

The positive-only strategy asks more questions but its negative answers never enter the posterior, so competing formulas cannot be excluded; the posterior stays diffuse at stopping and accuracy remains 0.48 (P3 §3.1). The source's summary is that completeness of interrogation, not the number of symptoms asked, is the first determinant of differentiation accuracy. This paired gap between the two greedy policies is what P3 calls the "watershed", and it is reported as exploratory pending annotation κ.

A second result concerns information cost (P3 §3.2). The noiseless lower bound is 6.3 questions (the continuous relaxation of log₂78 ≈ 6.29; the integer bound is 7). A noisy Fano-type heuristic lower bound gives 14.1 questions. The measured greedy cost of 20.4 questions corresponds to efficiency of about 69% relative to the noisy bound and about 31% relative to the noiseless bound. Because the emission vectors of the 78 formulas are pairwise distinct, all 78 formulas are identifiable within the model under the complete protocol. P3 carefully separates in-model identifiability, an algebraic property, from clinical identifiability, which depends on the real-world validity of the emission model.

One qualifier must travel with all of this. A claim boundary fixed before analysis states that the watershed is a mechanistic property of "row heterogeneity × bidirectional updating", not evidence of formula–syndrome structural specificity (P3 §2.4, §3.1). The source's abstract calls the core results exploratory pending annotation κ (§5); a reader should keep that label attached.

## 4. How the result was stress-tested

**Out-of-source hardening.** The main worry was that generation and inference could share assumptions — the "inverse crime". P3 regenerated patients under mismatched parameters (P3 §3.1b). Baseline gave +0.35 [0.29, 0.41]; a mismatched generator (p₁, p_or, p₀, p_time_yes, p_time_no) = (0.75, 0.40, 0.15, 0.70, 0.25) gave +0.25 [0.19, 0.30]; a heterogeneous baseline p₀ ~ U(0.02, 0.3) gave +0.40 [0.34, 0.46]; and a Zipf(1.2) skewed prior gave +0.65 [0.60, 0.71]. The watershed stayed positive in every scenario, with confidence intervals excluding 0. Across stopping thresholds 0.7/0.8/0.9/0.95, full accuracy was 0.763/0.807/0.830/0.833, so the conclusion did not depend on the threshold.

**Zero-model calibration.** A four-world zero-model battery, each with 150 patients × 100 permutations and a frozen seed, tested whether the mechanism alone could manufacture a gap (P3 §2.4, §3.1c). In the homogeneous-placebo world, where row heterogeneity is destroyed, Δ = 0.000 (SD 0). Two destructive models — degree-preserving bipartite rewiring (Δ = 0.314 [0.233, 0.417]) and within-column symptom permutation (Δ = 0.320 [0.227, 0.394]) — produced gaps statistically indistinguishable from the observed 0.35. The interpretation is a limit, not a boast: the battery cannot attribute the watershed to the specific formula–syndrome correspondence; it establishes non-attribution, not independence.

**Stratification.** The 78 formulas were stratified by their Six Channels (liu jing) attribution and re-run with 200 simulated patients per stratum (P3 §3.1d). The watershed was present in every stratum, and all six stratum-level 95% CIs excluded 0. It was largest among the six strata in Shaoyin (Δ 0.265, 95% CI [0.205, 0.33]; full-set Δ 0.365). P3 calls this an observational finding, not a causal account, and warns that within-stratum formula counts (3–17) are small.

## 5. Where the data agrees with tradition, and where it does not

By single-question information, the top five features were fever 0.447, diarrhea 0.331, sweating 0.278, post-purgation 0.217 (a time-layer feature), and urinary difficulty 0.209 (P3 §3.3). The Ten Questions Song — "first ask of cold and heat, second ask of sweat, third ask of head and body, fourth ask of stool and urine" — originated in Zhang Jiebin's *Jingyue Quanshu* and reached its widely transmitted form through Chen Xiuyuan's *Yixue Shizaiyi*, completed c. 1808, with the earliest extant printing in 1831.

The mapping is partial. Fever matches "first ask of cold and heat"; sweating matches "second ask of sweat"; diarrhea and urinary difficulty match "fourth ask of stool and urine". Three of the first four questions therefore have a counterpart. "Third ask of head and body" has none in the top five, and "post-purgation" belongs to the time layer rather than the song. After the time layer is excluded, the top five becomes fever/diarrhea/sweating/urinary difficulty/aversion to cold, and the three matching questions are unchanged (P3 §3.3). The song's 10 questions fall precisely between the noiseless (6.3) and noisy (14.1) lower bounds, which P3 offers as an interpretive observation, not a proof.

## 6. What this does and does not let a student conclude

The limitations are explicit (P3 §5). The emission parameters are not clinically calibrated. Annotation consistency (κ) for the primary/occasional-symptom division is missing, so the core results are exploratory until the κ pilot reports. Validation against recorded clinical interrogations has not been performed. Time-layer annotation is disclosed as potentially contaminated by occasional symptoms. The claim boundary was fixed before analysis by the zero models. A separate real-world question–answer corpus of 84,339 pairs appears in P3 §3.4; in this chapter it is instrumentation and benchmark material, not the subject, and its provenance and licensing await verification.

The structural layer — the claim that the classical formula–syndrome correspondences have a particular geometry — is carried by a companion paper, P1. P1 has been published only in Chinese, so it is not part of this chapter's source pack, and this chapter reports none of its content. What a student can take from P3 is narrower: on a formal corpus, negative answers are information, and a protocol that discards them performs worse than one that records them.

This is research on a classical text. It is not medical advice, and nothing here shows that any formula or substance works.

