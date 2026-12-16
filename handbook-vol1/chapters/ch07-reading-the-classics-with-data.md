# Ch. — Reading the classics with data

> status: DRAFT — compiled from P1 + P3 (English editions); awaiting expert review (owner: domain window; bilingual QA + publication: International Division)

## Locked sources

- P1/P3 preprints (Shanghan Lun formal/information-theoretic modeling)

## Beats (suggested structure)

- A reader's companion: what the formal models say a classic line encodes
- How a student can use this without reading classical Chinese

Guardrail that applies to every chapter: this volume teaches the domain; audit/benchmark material
appears only where the source asset requires it, labeled as instrumentation.

## Part 1 — In plain words

*This part needs no mathematics. Part 2 gives the same material with its numbers and sources, for readers who want them.*

**The book and the question.** The *Shanghan Lun* (Treatise on Cold Damage, from about 200 CE) is one of the founding texts of Chinese medicine. It pairs symptom patterns with prescriptions. Two research papers asked whether this pairing can be studied as a measurable object, without either believing or disbelieving in it. They used its 78 formulas, 209 symptoms and 74 herbs, checked one by one against a standard edition of the text.

**First question: how is the system organised?** Think of each formula as a bundle of herbs and a bundle of symptoms. Do formulas that share herbs also share symptoms? Mostly not. Formulas fall into families by their *ingredients*; their *symptom descriptions* overlap widely and do not separate the families cleanly. One traditional sorting principle was also tested: the yin–yang division is not the main axis along which the formulas vary.

**Second question: how much does it take to tell two formulas apart?** If you know only which symptoms are present, ten pairs of formulas look identical. Add information about the stage of illness, and six pairs remain. Add the herbs, and three remain — all three being a basic formula and an enlarged version of itself. The paper notes that these last three can only be told apart by negative evidence or by the response to the prescription, and that the text itself records such a confirmation step.

**Third question: does a "no" answer count?** The papers simulated an asking procedure: at each step, ask the question that is expected to narrow the possibilities most, and stop when one formula is clearly ahead. One version of the procedure used every answer, "yes" and "no". Another used only "yes" answers — the habit of recording what the patient complains of and not what was asked about and denied. On the same simulated patients, the first reached an accuracy of 0.83; the second 0.48, while asking more questions. In the papers' words, completeness of questioning, not the number of symptoms asked about, is what matters.

**How far can this be trusted?** The papers stress-tested the third result. It held when the simulated patients were generated differently from the model's assumptions, and in each of the six traditional channel groupings. But a deliberate test also showed that the size of the gap does **not** depend on the real formula–pattern correspondences: shuffling that structure away leaves a gap of similar size. So the result is a statement about the value of negative answers in general, not evidence that the classical correspondences are special. The papers say this themselves.

**Where the data agrees with tradition, and where it does not.** The five single most informative questions include fever, sweating, diarrhoea and urinary difficulty — which match three of the first four questions in a traditional mnemonic, the Ten Questions Song, from the early nineteenth century. The authors present this as an observation, not a proof.

**What this is and is not.** The patients are simulated, not real. The corpus is a teaching skeleton of 78 formulas, not the whole tradition or clinical practice. Several results wait on a check of how consistently two annotators label the symptoms. Nothing here shows that a formula works, and none of it is medical advice. What it does show is that a classical text can be turned into something countable — and that one of its own maxims, "it is not necessary that all [symptoms] be present", has a precise reading once "no" answers are counted as information.

## Part 2 — For the technical reader

## 1. The question: two papers, one corpus

P1 frames a missing middle layer: existing approaches either reduce the classical framework to molecular pharmacology, bypassing syndrome differentiation, or stay at textual citation, where claims cannot be tested (P1 §1). It asks three questions: what algebraic and geometric structure the formula–syndrome pattern system has; how much information syndrome differentiation requires, and of what types; and whether "insight" (wu) can be captured by a dynamical model (P1 §1). Answering them requires neither accepting nor rejecting the tradition's clinical validity, only a measurable rendering of the text (P1 §1).

P3 asks about interrogation itself: two formal problems remain unsolved — query selection (what to ask next) and the stopping criterion (when one may judge) (P3 §1). The Ten Questions Song and clause 101 of the *Shanghan Lun* both imply that efficient protocols exist, but neither has been formalized. P3 models interrogation as sequential Bayesian hypothesis testing, with negative answers treated as information on the same footing as positive answers (P3 §1, §2.3). Clause 101 — "but see one syndrome pattern and it is sufficient; it is not necessary that all be present" — is a motivational analogy, not a philological conclusion (P1 abstract, §5; P3 abstract).

## 2. The formal corpus in plain words

The two papers share one corpus (P1 §3.1; P3 §2.1). It comprises 78 formulas (Song edition, conventional numbering), 209 symptoms, 74 herbs, 18 formula families (Guizhi family 11, Mahuang family 7, Xiexin family 7, Chaihu family 5, Sini family 6, others), and time-layer annotations for 54 formulas (20 types) (P1 §3.1). Primary and occasional symptoms are separate columns; the "or…" clauses are occasional symptoms, matching clause 101's "not necessary that all be present."

Verification used an independently digitized Song edition (398 clauses) as arbiter (P1 §3.1). Clause citation accuracy was 100% (78/78, including one edition-dependent clause segmentation automatically identified) and composition agreement was 100% (78/78, at the herb level, with edition-variant tolerance rules). Coverage by the Guilin ancient edition is 91%. Symptom columns are a formula–pattern-school synthesis, not clause-by-clause verbatim (soft hit rate 50%, by design — not an error metric). A two-round expert double-annotation protocol has κ to be reported (P1 §3.1); P3 states the κ pilot is preregistered but incomplete, so those results are exploratory until κ is reported (P3 §2.1).

Formal objects are two formal contexts — formulas × symptoms and formulas × herbs — with concept lattices enumerated by the CbO algorithm (P1 §3.2). The emission model assigns a probability of "yes": p₁ = 0.9 for a primary symptom, p_or = 0.5 for an occasional symptom, p₀ = 0.05 for an irrelevant feature, and 0.8 or 0.15 for time-layer features (P1 §3.2; P3 §2.2). This is a specified model, not a claim about how diseases behave.

Under the greedy policy, the model asks the measured feature with maximal expected information gain from a uniform prior over the 78 formulas; each feature is asked at most once; it stops when the posterior reaches 0.9 on any formula or after 40 questions, and predicts the argmax posterior (P1 §3.2). P3 compares *greedy* (both polarities), *greedy_yes_only* (negatives never update the posterior), *random*, and *common* (ordered by prevalence), stopping at posterior ≥ 0.9 or when no positive-gain feature remains (P3 §2.2). P1's three layers answer its three questions: formal concept analysis (structure), sequential Bayesian querying (information), and Markov chains and Hopfield attractors (dynamics) (P1 §3.2).

## 3. The structure of the formula–syndrome system (P1)

### The concept lattice and family structure (P1 §4.1)

The full formal context of 78 formulas × 74 herbs yields 276 concepts with 689 covering relations (P1 §4.1). The min_support = 3 display filter retains 166 concepts (|extent| ≥ 3), and the induced covering graph has 383 edges. The symptom context has 47 concepts with |extent| ≥ 2; the most common lattice-top attributes are fever (16 formulas), diarrhea (10), and sweating (8). Of the 18 formula families, only 2 are symptom-layer concepts, while 5 are herb-layer concepts. Spectral clustering on the Jaccard graph gives an adjusted Rand index (ARI) of 0.40 for herbs, 0.06 for symptoms, and 0.30 combined. Bounded to the 78-formula didactic simulation skeleton, herb composition carries more family-identity signal than symptom language. A negative result is reported: yin–yang is not the dominant spectral axis of the formula–symptom graph (Fiedler AUC 0.53).

### The diagnostic cascade (P1 §4.2)

Pairs are ordered (P1 §4.2). Unidentifiable pairs number 10 with symptoms only; adding the time layer reduces this to 6 (resolving 4, e.g. Mahuang Fuzi Xixin/Mahuang Fuzi Gancao decoctions via disease course and Gancao/Jiegeng, Jiegeng/Zhufu via treatment sequence); adding the herb layer reduces it to 3 (resolving 3, e.g. Gancao/Zhufu at the herb layer and the cross-family Mahuang Lianqiao Chibidou/Zhizi Baopi pair). The residual 3 are all of the "base formula ⊆ augmented formula" additive direction: Gancao Tang ⊆ Jiegeng Tang; Huangqin Tang ⊆ Huangqin Tang plus Banxia; Danggui Sini Tang ⊆ Danggui Sini Tang plus Wuzhuyu. Residual pairs can be separated only by negative evidence or therapeutic response; their incremental information gain is not separately quantified. The source text states the confirmation protocol: clause 311, "if not recovered, give Jiegeng Tang"; clause 172, "if there is vomiting, add Banxia"; clause 352, "long-standing cold within." Annotation-perturbation sensitivity (v106, 2026-11-09) is exploratory pending κ: at 5% unchanged (10/6/3); at 10% symptom and time layers unchanged and residual falls to 1.8; at 15% mild degradation (9.6/5.8/1.5).

### Complete separability and information bounds (P1 §4.4)

Proposition 1 is that the minimal discriminative subset is a set cover, with the Chvátal greedy bound; Proposition 2 is that a formula set is separable if and only if its emission vectors are pairwise distinct (P1 §4.4). The 78 emission vectors are pairwise distinct within the specified corpus and model; P1 cautions that this does not establish identifiability of the clinical system, and that model-internal separability and protocol-level separability are distinct claims because residual pairs require information outside the protocol (negative evidence / therapeutic response). The heuristic cost comparison is 6.3 questions for the noiseless log₂78 reference, 14.1 for a Fano-inspired heuristic lower-bound estimate (log₂78 / maxⱼ Iⱼ = 6.32/0.447), and 20.3 for the verified v102 n=200 headline cost. The 14.1 value is heuristic, not a proven sequential lower bound, and no proposition-level guarantee is claimed; the distinct 300-patient run is secondary for cost (20.4 questions). An interpretive observation, not a proof, is that the top five features by single-question information (fever 0.447, diarrhea 0.331, sweating 0.278, post-purgation 0.217 [a time-layer feature], urinary difficulty 0.209) overlap the first four questions of Chen Xiuyuan's Ten Questions Song.

### The dynamics of insight (P1 §4.5)

P1 models "insight" (wu) — from partial evidence to holistic judgment — with explicit caveats (P1 §4.5). With a modern Hopfield attractor network, the insight curve rises from 0.61 to 0.92 and insight time decreases monotonically with available information, from 6.3 to 4.2 iterations. A phase transition is not observed at the present seed scale; P1 lists it as a hypothesis awaiting expert blind testing. The transmission Markov chain has spectral gap 0.5; Yangming is nearly absorbing, and the three yin channels have no direct transition into Yangming in the observed sparse transition matrix (P = 0; multistep reachability is not tested, and this is a property of the matrix, not a substantive disease claim). 

## 4. Active questioning and the value of "no" (P3)

The central comparison pairs the two greedy strategies on the same simulated patients (common random numbers), reporting the paired difference with bootstrap CI (P3 §2.3, §3.1). With n = 300 simulated patients, updating on both "yes" and "no" reached accuracy 0.83 (MC SE 0.022) in 20.4 questions; positive-only reached 0.48 (MC SE 0.029) in 29.7 questions; random reached 0.25 in 39.6 questions and prevalence-ordered "common" 0.50 in 38.8 questions (P3 §3.1, Table 1). The mean per-patient paired difference is 0.35, bootstrap 95% CI [0.29, 0.41] (2,000 resamples, resampling unit = simulated patient), with McNemar p < 1e-9 in all four sensitivity configurations. Positive-only asks more questions, but negative answers never enter its posterior, so competing formulas cannot be excluded; P3's summary is that completeness of interrogation, not the number of symptoms asked, is the first determinant of differentiation accuracy. The "watershed" is this paired accuracy gap between the two greedy policies. Across four emission-parameter configurations (200 simulated patients each, frozen seed 0), gaps were 0.370, 0.350, 0.315, and 0.235 — between +0.235 and +0.370 — with exact McNemar p < 1e-9 in all four (P3 Table 1b). All of this is exploratory pending annotation κ (P3 abstract, §3.1, §5).

For information cost (P3 §3.2), the noiseless lower bound is 6.3 questions (continuous relaxation of log₂78 ≈ 6.29; integer bound ⌈6.29⌉ = 7) and a noisy Fano-type heuristic lower bound gives 14.1; the measured greedy cost is 20.4.

**Efficiency.** Efficiency is 69% relative to the noisy heuristic (14.1/20.4, a heuristic ratio, not a strict bound) and 31% relative to the noiseless bound (6.3/20.4)

**Terminology note.** Because the 78 emission vectors are pairwise distinct, all 78 formulas are identifiable within the model under the complete protocol; in-model identifiability (an algebraic property) and clinical identifiability (dependent on the real-world validity of the emission model) are distinct layers

The additive-direction pairs become partially separable with negative-evidence and time-layer queries, consistent with the "probing formula" (therapeutic response)

**Claim boundary.** A prespecified claim boundary applies: the watershed is a mechanistic property of "row heterogeneity × bidirectional updating" — the information value of negative evidence — not evidence of structural specificity of the classical-formula correspondence (P3 §2.4, §3.1c)

The zero-model battery cannot attribute the watershed to the correspondence structure; this is non-attribution, not independence.

The structural-layer claims are carried by P1's minimal discriminative subset, cascade, and text-arbitration claim chain, not by the watershed gap.

### Stress tests

**Out-of-source hardening (P3 §3.1b).** To answer the inverse-crime objection — generation and inference sharing assumptions — P3 regenerates patients under mismatched parameters (n = 300). Absolute accuracy declines under misspecification, but the watershed stays positive with CIs excluding 0: a mismatched generator (p₁, p_or, p₀, p_time_yes, p_time_no) = (0.75, 0.40, 0.15, 0.70, 0.25) gave +0.25 [0.19, 0.30]; a heterogeneous baseline p₀ ~ U(0.02, 0.3) gave +0.40 [0.34, 0.46]; a Zipf(1.2) skewed prior gave +0.65 [0.60, 0.71]. Under stopping thresholds 0.7/0.8/0.9/0.95, full accuracy was 0.763/0.807/0.830/0.833, so the conclusion is insensitive to the threshold.

**Zero-model calibration (P3 §2.4, §3.1c).** A four-world battery (each world: 150 patients × 100 permutations, frozen seed) tests whether the mechanism alone manufactures a gap. With row heterogeneity destroyed (homogeneous placebo), Δ = 0.000 (SD 0); degree-preserving bipartite rewiring gave Δ = 0.314 [0.233, 0.417]; within-column symptom permutation gave Δ = 0.320 [0.227, 0.394]. The observed 0.35 is statistically indistinguishable from the destructive nulls, so the battery establishes non-attribution, not independence. P1 reports the same comparison descriptively (observed n=1 versus n=100 permutations) with q025/q975 as descriptive quantiles only and no formal test performed (P1 §4.6).

**Stratification by the Six Channels (P3 §3.1d).** Formulas were stratified by Six Channels (liu jing) attribution and re-run with 200 simulated patients per stratum; the six strata cover the 50 formulas with single-channel attribution, while the remaining 28 contribute only to the full-set row. The watershed is positive in every stratum and all six stratum-level 95% CIs exclude 0; it is largest among the six strata in Shaoyin (Δ 0.265, 95% CI [0.205, 0.33]; full-set Δ 0.365), the largest stratum with 17 formulas. P3 calls this an observational finding, not a causal account, and notes that within-stratum formula counts (3–17) are small.

## 5. Where the data agrees with tradition, and where it does not (P3 §3.3)

By single-question information, the top five features are fever 0.447, diarrhea 0.331, sweating 0.278, post-purgation 0.217 (a time-layer feature), and urinary difficulty 0.209. The Ten Questions Song — "first ask of cold and heat, second ask of sweat, third ask of head and body, fourth ask of stool and urine" — originated in Zhang Jiebin's *Jingyue Quanshu* and reached its widely transmitted form via Chen Xiuyuan's *Yixue Shizaiyi* (Wenzheng shi, the "Wen Zheng" verse; completed c. 1808, earliest extant printing 1831) (P3 §3.3). P1 records the same overlap as an observation, not a proof (P1 §4.4).

The mapping is partial. Fever matches "first ask of cold and heat"; sweating matches "second ask of sweat"; diarrhea and urinary difficulty match "fourth ask of stool and urine": three of the first four questions. "Third ask of head and body" has no top-five counterpart — head-and-body symptoms do not enter the top five — and "post-purgation" belongs to the time layer, not the song. Excluding the time layer, the top five becomes fever/diarrhea/sweating/urinary difficulty/aversion to cold, and the mapping to the three matching questions is unchanged; the agreement does not depend on time-layer contamination. The song's 10 questions fall between the noiseless (6.3) and noisy (14.1) lower bounds — an interpretive observation, not a proof. Where the data does not agree with a traditional axis: P1 reports that yin–yang is not the dominant spectral axis (Fiedler AUC 0.53), and that only 2 of the 18 formula families are symptom-layer concepts (P1 §4.1).

## 6. What this does and does not let a student conclude

Both papers state limits explicitly. For P1 (P1 §6), the corpus is a 78-formula didactic skeleton; extension to clause-level syndrome-pattern annotation of all 398 clauses and 113 formulas is in progress under a fixed double-annotation + κ protocol. Emission-parameter sensitivity covers four configurations, but final calibration should come from clinical interrogation data. No expert human data (insight curves, interrogation sequences) exist yet. Markov transmission weights equal the count of citable clauses, so the three-yin sparseness is an artifact of sparse data. The occasional-symptom column contains a small number of time-semantic entries (merging rules in the code repository). P1 positions the work as basic research, not replacement of physicians: it does not establish consistency or objectivity of the entire classical system, nor clinical diagnostic accuracy (P1 §5).

For P3 (P3 §5), emission parameters are not clinically calibrated; four-configuration sensitivity and mismatch scenarios cover directional robustness only. Annotation consistency (κ) for the primary/occasional-symptom division is missing — the protocol is preregistered and fixed, the κ pilot pending; until κ is reported, core results are exploratory. Validation against recorded clinical interrogations has not been performed. Time-layer contamination is disclosed, and the time-layer-excluded top-five control added. The claim boundary was fixed before analysis: a mechanistic property, not evidence of structural specificity. A separate real-world question–answer corpus of 84,339 pairs appears in P3 §3.4; here it is instrumentation and benchmark material, not the subject, and its provenance, licensing, and screening await verification — the source file carries no provenance or license fields, so reuse rights cannot yet be asserted. The corpus is a first-release set of 78 of 113 formulas; a two-classic 264-formula registry is established (P3 §5).

The takeaway is narrower than a clinical claim. On a formal, text-verified corpus, negative answers are information: a protocol that records them and updates its beliefs performs better in the specified model than one that discards them; the structural analyses describe how formula–syndrome patterns are organized under a stated encoding. P1 stresses that "negative evidence matters" is not new as clinical intuition; what is new is quantifying it within a formal framework with a recomputable robustness boundary (P1 §5). Its clause 101 reading is an algorithm-level reading consistent with the original text — a motivational analogy, not a philological conclusion. This is research on a classical text. It is not medical advice, and nothing here shows that any formula or substance works.
