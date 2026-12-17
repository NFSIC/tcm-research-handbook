---
**TCM, Made Scientific — International Handbooks, Volume 1**
Food–Medicine Homology: An Evidence-Graded Introduction for International Readers
READER'S EDITION — DRAFT FOR REVIEW

Compiled 2026-12-16 from the chapter drafts in `handbook-vol1/`. Not reviewed by an expert; not for quotation.
---

## Contents

- About this volume
- What this book can and cannot tell you
- How to use this book
- For patients and carers: what the grades do not tell you
- For health professionals: what this registry is, and what it is not
- A short guide to pronunciation and names
- Sources and citations: the five source documents
- **1** What is food–medicine homology?
- **Guide** How to read the numbers
- **2** How evidence gets graded
- **3** How to read a substance ID card
- **4** Classical cases: what the 4,259 structured records look like
- **Walkthrough** One substance, end to end: dried ginger
- **5** The larger corpus: 597 books, 619,440 statements
- **6** Reading the classics with data
- **Recap** What each chapter showed
- **Word list** Words used in this book, and questions readers ask
- **Open items** Corrections, versions and known open items
- **Reference** The 102 substances
- **Appendix A** The data files, licences, and how to cite
- **Appendix B** A benchmark for AI models (an instrument, not the subject)

---

# About this volume

This is Volume 1 of *TCM, Made Scientific — International Handbooks*, a series written for
readers who do not read Chinese. Volume 1 is called *Food–Medicine Homology: An
Evidence-Graded Introduction for International Readers*.

### What the book is about

"Food–medicine homology" (食药同源, *shí yào tóng yuán*) is the name of an official Chinese list
of substances that may be sold and used both as food and as medicine. The list currently has 102
entries: ginger, cinnamon, goji berries, jujube, licorice, and also less familiar items such as
donkey-hide gelatin and two kinds of snake.

Being on the list says that a government has admitted a substance for food use. It does not say
how much recorded clinical experience stands behind it. This book is about a project that
measured that second question: it read 4,259 case records from 28 classical Chinese case books,
counted how often each of the 102 substances appears and with which symptoms, and gave every
substance an evidence grade from A to D — while stating plainly what such a grade can and cannot
mean.

### What the book is not

- **It is not medical advice.** Nothing here recommends taking, avoiding, buying or prescribing
  anything. Historical prescriptions are shown as records of what physicians wrote.
- **It is not a claim that any substance works.** The case records have no dose or outcome
  fields: dose and outcome were not extracted or analysed. A grade describes how often and how concentratedly a substance appears in the
  written record.
- **It is not a statement about traditional medicine as a whole.** One list and one corpus are
  studied; the tradition is far larger.

### Why the grades matter to a learner

A list of 102 substances is hard to hold in mind. A grade gives each entry a place: widely used
with a distinctive symptom pattern; widely used without one, or with too few cases for A; rarely recorded; or not recorded at
all. Some results are sobering. cases. (For two of the thirteen, the list and the case books use one word for different
things, so the figure worth remembering is eleven genuine absences plus two name mismatches.) The two substances that appear most often of all, poria (947 cases) and licorice (912
cases), come out B rather than A. That is not a demotion: it follows from the arithmetic of
the measure. The book explains why.

### The spirit of the series

The series' aim is to make Chinese medicine *studyable*: to turn its texts and records into
forms whose contents can be checked, counted, criticised and corrected. That means showing the
uncertainties alongside the results, including the checks that did not come out as hoped. Volume
2, the *TCM Research Handbook*, gives the computational machinery. This volume teaches the
subject.

### Status of this text

This is a **draft for review**. It was compiled from published project papers and documents; the
English renderings of Chinese names, terms and sample records are machine or editorial drafts
and have **not yet been reviewed by an expert**. Items still awaiting confirmation are marked
where they occur. The text should not be quoted as an authority until expert review and external
review are complete.

### A note on the Chinese

Chinese characters appear throughout, always with a romanisation (pinyin) and, where the term
matters, an English rendering. Two scripts appear because the underlying records use both:
substance names are stored in simplified characters, and the registry's own descriptors and
symptom terms in traditional characters. Both are kept as stored, so a reader can copy a term
into a search engine or dictionary and find it. A short guide to pronunciation follows.


---

# What this book can and cannot tell you

*Read this page first. Every chapter depends on it.*

#### The short version

This book counts things in old written records. It does not test treatments.

- **A grade is a count.** It says how often a substance appears in 4,259 case records from 28 old Chinese case books, and how concentrated its symptom pattern is.
- **A grade is not proof.** The records have no dose or outcome fields. Nothing here shows that any substance works, is safe, or is right for anyone.
- **"Not recorded" is not "never used".** Thirteen of the 102 substances do not appear in these records at all. (For two of them, the list and the case books use one word for different things.) That is a fact about these records, not a verdict on the substances.

#### Can and cannot

| This book **can** tell you | This book **cannot** tell you |
|---|---|
| How many of the 4,259 case records name a substance | Whether it treats anything |
| Which symptoms it appears together with, more often than a fixed reference would lead one to expect | What dose, for how long, for whom |
| Which formulas and case books to look in next | Whether it is safe, or safe with your medicines |
| How sturdy each grade is, including the checks that did not come out as hoped | What happened to the patient |
| Where every number comes from, so it can be checked or challenged | Anything about traditional medicine as a whole |

#### What the four letters mean — and do not mean

| Letter | The rule | It means | It does **not** mean |
|---|---|---|---|
| **A** | 30 or more cases **and** 3 or more "registry pairs" | Widely recorded, with a concentrated symptom pattern | Proven, strong, or best |
| **B** | 10 or more cases, without meeting both A conditions | 10 or more cases, but not both A conditions met (too few cases for A, or fewer than 3 pairs) | Weaker or less important than A |
| **C** | 1 to 9 cases | Rarely recorded in these books | Rarely used in history |
| **D** | 0 cases | Not found in these records | Never used, or useless |

Where some substances fall (numbers from Chapter 2 and the cards):

| Substance | Cases | Registry pairs | Grade |
|---|---|---|---|
| Poria (茯苓, *fuling*) | 947 | 1 | B |
| Licorice root (甘草, *gancao*) | 912 | 1 | B |
| Honeysuckle flower (金银花, *jinyinhua*) | 165 | 0 | B |
| Chinese yam (山药, *shanyao*) | 134 | 0 | B |
| Fresh ginger (生姜, *shengjiang*) | 190 | 3 or more | A |
| Dried ginger (干姜, *ganjiang*) | 177 | 4 shown on the card | A |
| Kudzu root (葛根, *gegen*) | 85 | 5 | A |
| Clove (丁香, *dingxiang*) | 34 | 3 | A (it drops to B if the case cut-off is raised from 30 to 35) |
| Black sesame seed (黑芝麻, *heizhima*) | 31 | 2 | B |

Two things surprise most readers, and the book explains both:

- **The two most-used substances in the whole corpus, poria (947 cases) and licorice (912 cases), come out B rather than A.** That is not a demotion. For a substance used in a very large share of cases, lift settles near the ratio between how
common the symptom is in this corpus and how common it is in the reference set — close to 1 where
the two agree. So the most-used substances can rarely produce a distinctive pair. The same arithmetic does not make a high lift impossible for a substance that is merely frequent; it pulls its lift towards one number. That is
arithmetic, not a judgement.
- **The line between A and B is a chosen cut-off.** Change the cut-off and the number of A substances moves (between 16 and 28 in the checks the study ran). Grade A means "passes this rule", nothing more.

#### Three questions to ask of any number in this book

1. **In these records?** Every count is a count inside one corpus, weighted toward certain periods and schools.
2. **How many cases stand behind it?** A striking score resting on a handful of cases is a lead, not a conclusion.
3. **Could it be chance?** By the study's own check, shuffling the records and re-running the rule still produced a list 36 to 46 percent as long as the real one. The pairs are things to investigate, not discoveries.

#### If you only want one thing from this book

Here it is: Chinese medicine keeps records detailed enough to be counted, graded and criticised. This book shows that being done, limits and all — including where the method is weak. Whether any of it works is a different question, which these records cannot answer.


---

# How to use this book

### Reading paths

The chapters are in a teaching order, and the catalogue is at the back for lookup.

| If you are… | Read |
|---|---|
| **A general reader** | About this volume → Chapter 1 → the guide to numbers → Chapter 2 (how grades work) → Chapter 6 (what the data agrees and disagrees with about tradition). Skim the rest. |
| **A student or teacher** | The whole book in order. Chapters 2 to 5 build the method step by step; the Reference catalogue is something you return to. |
| **A researcher or developer** | Chapter 2, then Appendix B, then Volume 2 for the machinery. |
| **Someone looking up one substance** | Go straight to the alphabetical index at the end of the Reference catalogue and follow the card label. |
| **A patient or carer** | What this book can and cannot tell you → For patients and carers → About this volume → the Walkthrough (one substance, end to end). The technical parts can be skipped. |\n| **A health professional** | What this book can and cannot tell you → For health professionals → Chapter 2 (how grades work) → Chapter 4 (case records) → Appendix A. |\n
### What each part does

1. **Chapter 1** explains the list, its history and scope, and why being listed is not the same as being evidenced.
2. **Chapter 2** explains how evidence was graded: the four ingredients, the A–D rule, and how sturdy the grades are.
3. **Chapter 3** shows how to read one substance's "ID card".
4. **Chapter 4** shows what a classical case record looks like, with three translated examples.
5. **Chapter 5** describes the larger corpus of 597 books.
6. **Chapter 6** is a reader's companion to two studies that read a classical text with formal methods. Its first part is in plain words; a second part gives the numbers for technical readers.
- **Reference catalogue** lists all 102 substances, with an alphabetical index.
- **Appendix A** covers the data files, licences and how to cite.
- **Appendix B** describes a benchmark used to test AI models. It is an instrument, not part of the subject.

Three front pages need no chapter first: **What this book can and cannot tell you**, **For patients
and carers**, and **For health professionals**. After Chapter 4, a **Walkthrough** follows one
substance from its card to a real case record. After Chapter 6, a **Recap** summarises each chapter
and a **Word list** defines the book's terms and answers common questions.

The short guide **"How to read the numbers"** defines the terms used in Chapters 1 to 5 and in the plain-words part of Chapter 6. It
contains no results; read it once, or look terms up as you meet them. Part 2 of Chapter 6 uses
further mathematical terms that are not defined there.

### Three habits worth keeping

- **Read a grade together with its numbers.** A tier letter alone hides how many cases and how
  many associations lie behind it.
- **Ask "in this corpus?"** Every count in this book is a count within one set of records, with
  known gaps. A zero means "not found in these records", not "never used".
- **Notice the markers.** ⚠ marks an English name awaiting confirmation. An asterisk (*) marks a
  proposed translation. "Draft translation" marks machine-rendered text.

### A note on the order of the catalogue

The Reference catalogue groups substances by evidence tier (A, B, C, D). The tier is a band
describing the written record; it is **not** a ranking of value, usefulness or safety. Within a
tier the order is the registry's own and carries no meaning. To find a substance, use the index.


---

# For patients and carers: what the grades do not tell you

> **Draft page.** It has not been reviewed by a clinician. It must be read by one before this
> book is published. It is not medical advice.

#### If you came here to decide whether to take something

This book cannot answer that question, and it was not written to. It is a study of old written
records. It has no information about doses, about what happened to the patients in those records,
or about anyone alive today.

#### What a grade does not tell you

Seeing a card marked **A** does not mean a substance is safe, effective, or suitable for you. It
means the substance was named in at least 30 of 4,259 old case records, with at least three
symptom associations that pass a counting rule.

Seeing a card marked **D** does not mean a substance is bad. It means the substance was not found
in these records.

The case records in this book contain no doses and no outcomes. "No outcomes" means the records, as extracted,
hold what was prescribed, not whether the patient improved.

#### Four things in the records are worth knowing

- **Some substances in the historical records are known to be harmful.** Chapter 4 reproduces one
  record that names aristolochia fruit. Plants of that group contain aristolochic acid, which is
  known to be harmful. It is shown because the record contains it, not as a recommendation.
- **A formula can be changed by adding or removing ingredients.** The records show names such as
  "with additions" and "without ginger". Two prescriptions with the same herbs and
  different doses are indistinguishable in the data.
- **The records were read by machine.** About 82 percent of cases were free of extraction error in
  the audit; the rest were not. A translation marked "draft" has not been checked by an expert.
- **A traditional "pattern" is not a modern diagnosis.** It is a way of classifying a
  presentation, such as "wind-heat". Do not match your own symptoms to the records in this book.

#### Questions worth taking to a qualified health professional

These are questions this book raises but cannot answer:

1. What was the outcome for the patients in these records, and is any modern evidence available?
2. What dose and what preparation were used, and how does that compare with what is sold today?
3. Is it safe for me, with my conditions and the medicines I take?
4. Who is checking the quality of the product, and under what rules is it sold?

Chapter 1 explains that being on a government list of substances admitted for food use is a
regulatory decision. It is not a statement about how much clinical experience stands behind a
substance, and it is not a recommendation to take it.

#### In one sentence

This book is for learning how Chinese medicine's records can be studied. For decisions about
your own health, talk to a qualified health professional.


---

# For health professionals: what this registry is, and what it is not

> **Draft page.** It has not been reviewed by a clinician or pharmacist. It must be read by one
> before this book is published. It is not medical advice.

#### What kind of evidence this is

The registry is built from **historical real-world data**: physicians' own records of
consultations, symptoms, patterns and prescriptions, from 28 Chinese case books spanning the
Ming and Qing periods to the early Republican era. It is observed practice, not a designed
experiment. It complements trial-based grading; it does not replace it.

The study itself states its purpose: to sort 102 listed substances by how concentrated their
historical record is, and to identify which ones are worth targeted laboratory or clinical
follow-up. It is a prioritisation input, not a verdict on safety or efficacy.

#### What the registry gives you, and what it does not

| It gives you | It does not give you |
|---|---|
| How many of 4,259 cases name each substance ("support") | Dose or duration (processed forms appear only as alias names) |
| Substance–symptom associations that pass a fixed counting rule ("registry pairs") | Outcomes, adverse effects, or causal inference |
| A grade A–D under a stated rule | Any measure of clinical effectiveness |
| Stated uncertainty for the main results (not for each substance's grade) | Safety data, or interactions |
| Recomputable numbers (an independent re-implementation reproduced all 102 support counts) | Information about modern products |

#### Four numbers to keep in mind when reading any result

1. **Extraction error.** The case rows were extracted by machine. The audited token-error rates
   are 2.7 percent for herbs and 6.6 percent for symptoms; 82 percent of cases were free of
   extraction error. Every number computed from the case rows inherits these error rates.
2. **Expected chance findings.** By the study's own permutation check, a list of the same size
   would be expected to contain chance entries equal to 36–46 percent of its length (FDR 0.36,
   range 0.22–0.50, under the whole-corpus null; 0.46, range 0.32–0.60, under a stricter
   book-by-book null). This is an average for the whole list. It does not identify which pairs
   are the chance ones, and it is not a per-pair probability. The study's pre-set target was 10
   percent; the check **failed** and is reported as failed.
3. **Boundary uncertainty.** In a bootstrap, 8 substances changed grade in more than half of the
   re-samples and 31 in more than 30 percent. The D set never changed.
4. **Dependence on the reference.** The symptom baseline is external to the corpus (the Shang
   Han Lun formula registry of 101 formulas; symptoms are normalised to 208 terms). A corpus-internal baseline gives a list that overlaps
   it at Jaccard 0.25. Both are published.

#### How to read a "registry pair"

A pair enters the registry when a substance and a symptom appear together in at least 3 cases
with a lift of at least 3. The rule is a descriptive filter fixed in advance, not a significance
test; no correction for multiple comparisons was applied across the 102 × 208 associations.
Pairs are described by the authors as curated associations and candidates for investigation.

Always read lift with the count of cases behind it. A high lift on a small number of cases is a
lead, not a conclusion.

#### Structural properties that are easy to misread

- **Support and pairs are independent by design.** Poria (947 cases) and licorice (912 cases)
  are grade B with one registry pair each. For a substance used in such a large share of cases,
  lift is pulled towards the ratio of the symptom's frequency in the corpus to its frequency in the
  reference set (close to 1 where the two agree). A B grade with zero pairs therefore does not
  indicate absence of association.
- **The A/B boundary is a criterion choice.** At the chosen lift cut-off there are 21 grade A
  substances; across the lift cut-offs scanned, the count ranges from 16 to 28.
- **Grade D has more than one possible cause.** Genuine absence from the period's practice;
  presence under a name outside the normalisation; or presence in books outside the 28-book
  corpus. Two D substances are declared scope artifacts, where the list and the corpus name
  different substances or parts.

#### Limits the authors state

- The corpus is weighted toward the Jiangzhe (Jiangsu–Zhejiang) school and the Ming–Qing to
  early Republican period. Pre-Ming practice is not covered.
- The symptom vocabulary is bounded by 208 Shang Han Lun terms. Only 30 percent of the 1,429
  symptom words in the case corpus can be mapped to it.
- The alias table is deliberately conservative, which may undercount (the bias runs toward C and D).
- The analysis plan was locked internally before analysis, but carries **no independent
  timestamp**. The authors do not use the word "preregistered".
- The records hold prescriptions, not doses and not outcomes.

#### A data caveat

The project website's data dictionary describes the case record's columns differently from the
preprint (B2). Appendix A sets out both lists. The two have not yet been reconciled. Use the
preprint's description when checking the grades in this book.

#### In one sentence

This is a transparent, reproducible description of historical prescribing patterns with its
uncertainties quantified. It is not evidence of effectiveness, and it should not be used to
support a therapeutic decision.


---

# A short guide to pronunciation and names

### Pinyin

Chinese names in this book are written in **pinyin**, the standard romanisation of Mandarin, in
italics on first use (for example *shí yào tóng yuán*). On the substance cards pinyin is given
without tone marks and with the syllables run together, as the registry stores it (for example
`ganjiang`). Both refer to the same syllables.

Pinyin is not pronounced like English. The sounds that trip up most English readers:

| Written | Sounds like | Example |
|---|---|---|
| **c** | *ts* as in "cats" | *cang* ≈ "tsahng" |
| **q** | *ch* as in "cheese" (softer) | *qi* ≈ "chee" |
| **x** | a thin *sh* | *xiang* ≈ "shyahng" |
| **zh** | *j* as in "judge" | *zhang* |
| **z** | *ds* | *zi* ≈ "dzih" |
| **j** | *j* as in "jeep" (softer) | *jiang* |
| **ao** | *ow* as in "cow" | *hao* ≈ "how" |
| **ou** | *oh* | *gou* ≈ "goh" |
| **ei** | *ay* as in "say" | *bei* |
| **ui** | *way* | *gui* ≈ "gway" |
| **ü** (written *u* after j, q, x) | French *u* | *yu* |

Tones exist in spoken Mandarin (four tones, plus a neutral one) but are not marked on the cards.
Readers who need to say a name aloud should check a dictionary with audio.

### How names are built

- A **substance** is named for its plant (or animal) part: *ganjiang* is "dried ginger",
  *gouqizi* is "goji berry". The cards give the English name, the pinyin and the characters. An alias is usually the same name with a processing word in front: 蜜炙干姜 (*mi zhi gan jiang*) is 蜜 honey + 炙 roasted + 干姜 dried ginger.
- A **formula** is a named prescription, most often ending in a word for its form: *tang*
  (decoction), *san* (powder), *wan* (pill), *yin* (drink), *san/ji* and so on. Formula names are
  often pictures: "Six Gentlemen Decoction", "True Warrior Decoction", "Jade Maiden Decoction".
- A **pattern** (*zheng*) is a traditional diagnostic description, such as "wind-heat" or "liver
  qi stagnation". It is a way of classifying a presentation, not a disease name in the modern
  sense.

### Why two scripts appear

Simplified characters are used in mainland China; traditional characters in Hong Kong, Taiwan
and most older texts. The substance names in this book are stored in simplified form (生姜);
the registry's own tier descriptors and symptom terms are stored in traditional form (嘔吐,
實證指紋). The book keeps each as stored. If a search fails in one script, try the other.


---

# Sources and citations: the five source documents

Every statement in this volume is taken from one of the documents below. In the text they are
cited by short codes. All are open documents by the same research group.

| Code used in this book | Document | Identifier |
|---|---|---|
| **B2** | *Evidence Grading of 102 Food–Medicine Homology Substances From 4,259 Classical Cases: A Reproducible Registry With an Internally Locked, Untimestamped Uncertainty Audit* (preprint, posted 27 Nov 2026) | OSF Preprints, DOI 10.31219/osf.io/s5gj8_v1 |
| **B8** | *Regulatory Alignment of Food-Medicine Homology Substances: Cross-Analysis of China's FMH Catalog with US Food Regulatory Status* (preprint, posted 27 Nov 2026) | OSF Preprints, DOI 10.31219/osf.io/yhvws_v1 |
| **B1** | *ShiYao-Bench v2: A Rule-Ground-Truth Benchmark for Evaluating Large Language Models on Food–Medicine Homology Compliance, Contraindication Recognition, and Evidence Assessment* (preprint, posted 27 Nov 2026) | OSF Preprints, DOI 10.31219/osf.io/aks2h_v1 |
| **P1** | *An Information-Theoretic Anatomy of the Formula–Syndrome Pattern System in the Shanghan Lun: Concept Lattice, Diagnostic Cascade, and Pairwise Separability Under a Specified Emission Model* (preprint) | Zenodo, DOI 10.5281/zenodo.24616353 |
| **P3** | *Active Interrogation for Syndrome Differentiation: The Information-Theoretic Watershed of Negative Evidence* (preprint, posted 27 Nov 2026) | OSF Preprints, DOI 10.31219/osf.io/wje9r_v1 |
| **Volume 2** | *TCM Research Handbook — Computational Approaches to Classical Chinese Medicine* (a living document, version 0.2.x) | Zenodo, DOI 10.5281/zenodo.25001320 (all versions); repository github.com/NFSIC/tcm-research-handbook |
| **Data dictionary** | The project website's data dictionary (nfsic.org) | https://nfsic.org |
| **Case corpus** | `v65_yian_alllib.csv`, the file of record for the 4,259 structured cases | packaged with B2's supplement |

### How citations read

- "B2 §2.4" means section 2.4 of document B2.
- "Handbook §5.3" or "Volume 2, Chapter 5" means that chapter of the *TCM Research Handbook*.
- "P1 §4.2" and "P3 §3.1" are sections of the two Shanghan Lun studies.

### What the reader should know about these sources

- They are **preprints**: they have been posted openly, and have not (except where a document
  says otherwise) completed journal peer review.
- They are by the **same group** as this volume. Where one is cited to support another, the
  documents say so themselves and call it a self-citation risk.
- Where the sources disagree with each other, this book says so rather than choosing silently
  (for example, the website's data dictionary describes the case record's columns differently
  from B2; see Appendix A).


---

# 1  What is food–medicine homology?

### What "food–medicine homology" means

*In plain words:* some things are both food and medicine. Ginger goes into a soup and also into a
prescription: fresh ginger is named in 190 of the case records studied in this book. In China,
the government keeps an
official list of them; it has 102 entries, ginger and cinnamon among them. This chapter explains the
list, and why being on it does not say how much recorded experience stands behind a substance. The
wording of the source studies follows.

Food–medicine homology (FMH, 食药同源) concerns substances that serve both food and medicinal purposes, at the intersection of food law and pharmaceutical regulation (B8 §1). Two prominent frameworks are China's FMH catalog, administered by the National Health Commission, and the US FDA's Generally Recognized as Safe (GRAS) system (B8 §1). The FMH catalog is a list of designated substances admitted for food use (B2 §1.1). In its current form it lists 102 substances, compiled from official announcements of the National Health Commission with batch labels for 2002, 2019, and 2023 (B8 §1; §2.1). Each item in the catalog carries a Chinese name, a category (食药同源 "food–medicine homology", 配伍禁忌 "incompatibility contraindications" or 妊娠禁忌 "pregnancy taboos"), and a batch note (B8 §2.1).

### History and scope of the catalog

The catalog was built up in three administrative batches: an 87-item base list in 2002, six additions in 2019, and nine additions in 2023, reaching 102 items (B2 §1.1; B8 §1). The official announcements behind the catalog are cited in B8 together with those batch labels; the tabulated form is packaged with B8's supplement (B8 §2.1). The 102 items are the whole set of cataloged substances for which B2 grades the classical evidence (B2 §1.1). Both preprints work at the substance level, and B8 classifies at whole-substance level (B8 §4.4; B2 §1.3).

### What catalog membership says—and what it does not

Catalog admission is a regulatory act; it is not, and does not claim to be, a statement about how much classical clinical evidence attaches to each substance (B2 §1.1). B2 names the inference that is easy to make and hard to check: reading the catalog as meaning that a substance is historically well-evidenced as food therapy (B2 §1.1). Catalog membership and classical evidence are two different things (B2 Abstract). B2's grades describe historical documentary frequency only; they are not a therapeutic claim and provide no dose, safety, or modern-efficacy information (B2 §4.1). On the regulatory side, B8 notes that a substance may be GRAS as a whole herb while its concentrated extract requires a separate notification, and that its own mapping is based on publicly available data and established classification criteria, not on a formal legal opinion or direct consultation with the US FDA (B8 §4.4).

### The catalog seen from outside China

*In plain words:* a separate study compared the Chinese list with US food rules. Of the 102
substances, 86 also have a route to food use in the US; 16 do not in that mapping. Of the 86, about 40 are named directly in US food rules, 2 (goji and monk fruit) have a formal notice to the US food authority, and about 44 count as food because they have long been eaten in the US. The comparison
is descriptive, not a ranking of either system. The study's own wording follows.

B8 cross-analyses all 102 cataloged substances against US food regulatory status (B8 Abstract). In its mapping, 86 substances (84.3%) have a US food-use pathway (classified as BOTH), while 16 substances (15.7%) are FMH-only (B8 §3.1; §4.2). Of the 86 BOTH substances, approximately 40 are explicitly listed as GRAS in 21 CFR §182 or §184, 2 have verified GRAS Notices (goji via GRAS Notice GRN 312 and monk fruit via GRAS Notice GRN 477), and approximately 44 are considered to have food status through a long, documented history of common food use in the US (B8 §3.1; Abstract). B8 labels these counts approximate pending its per-substance judgment-basis table (Supplementary Table S1, being finalized), and reports that no inferential test was performed on the classification (B8 §3.1).

The 16 FMH-only substances comprise 13 botanical or fungal substances with US Dietary Supplement Health and Education Act (DSHEA) dietary-supplement status plus 3 animal-derived substances—ejiao and two snake substances (乌梢蛇, *Zaocys dhumnades*; 蝮蛇, *Gloydius brevicaudus*)—with no established US pathway in B8's mapping (B8 §3.1; §4.2). B8 reads this as a predictable pattern rather than an arbitrary exclusion: the 13 entered the FMH catalog through the "medicine" pathway of traditional pharmacopoeia recognition rather than through food history, and in the US are regulated as DSHEA dietary supplements, a parallel compliance track under the DSHEA framework (whose own safety assessments apply) that restricts them from unqualified food use (B8 §4.2). DSHEA dietary-supplement status does not count toward the BOTH classification in B8's criteria (B8 §2.2).

B8 also reports a descriptive association between classical evidence grade and US food status: 20 of 21 A-grade substances have a US food-use pathway (the sole exception being ejiao), whereas 6 of 13 D-grade substances are BOTH—95% of A-grade versus 46% of D-grade substances (B8 §3.3; §4.3). B8 stresses that the association is descriptive and non-causal and imperfect in both directions: 6 zero-record substances are nonetheless BOTH, and one A-grade substance (ejiao) is FMH-only, so neither system determines the other. Regulatory status is set by modern food safety assessment (GRAS) or traditional pharmacopoeia (FMH), each serving its own legitimate purpose, and both statuses plausibly share a common driver in long culinary documentation (B8 §4.3). The 84% overlap is substantially higher than the first-pass automated estimate (35 BOTH from name matching alone); B8 attributes the overlap to both FMH selection and GRAS recognition drawing from the global pool of substances with long histories of safe culinary use (B8 §4.1).

B8 keeps several caveats around these numbers. Listing overlap does not imply regulatory equivalence: differences in permitted use levels, preparation forms, and purity standards would require detailed negotiation (B8 §5). Self-affirmed GRAS not notified to FDA is not captured, so the true overlap is potentially higher and the 15.7% FMH-only share should be read as an upper-bound estimate (B8 §4.4). Matching is at substance level, not extract level; classification is at whole-substance level, and extracts and concentrates may have different regulatory status from the parent herb (B8 §4.4). Matching for the EU (Novel Food, Reg 2015/2283), Japan (FOSHU), and Canada was deferred as future work (B8 §4.4). This section is a descriptive comparison of two systems' food-use categories, not a ranking of the systems.

### Why a graded evidence registry

*In plain words:* the grades sort the historical record and suggest which substances are worth
studying first. They do not decide whether a substance works.

Because catalog membership itself conveys no information about the depth or concentration of historical clinical evidence behind each substance (B2 Abstract), B2 turns to the historical clinical record and builds a graded evidence registry covering all 102 cataloged substances (B2 §1.1–1.3). Its raw material is the medical case (医案) literature: physicians' own records of consultations, symptoms, patterns, and prescriptions (B2 §1.2). A corpus of structured case records is treated as historical real-world data (RWD)—observed practice, not designed experiment (B2 §1.2). B2 works from 4,259 cases in 28 classical case books, spanning Ming–Qing to early Republican practice, matched against all 102 FMH substances (B2 Abstract; §2.1).

B2 states that this registry serves evidence stratification and verification-target setting rather than efficacy adjudication: it identifies which cataloged substances carry concentrated classical symptom-association structure worth targeted phytochemical or clinical follow-up, and which carry only diffuse or absent historical footprints—prioritization inputs, not verdicts (B2 §1.2). It publishes negative results with equal rigor, including 13 substances with zero corpus records and a two-form taxonomy of positive evidence (focused versus diffuse), and it states that every grade is recomputable from released scripts and seeds (B2 §1.3). The registry cannot answer dose, causality, or modern-safety questions, and its grades are not verdicts on safety or efficacy (B2 §4.1; §4.3). The next chapter takes up how that registry is built and read.


---

# Guide  How to read the numbers

This page defines the terms used in Chapters 1 to 5 and in the plain-words part of Chapter 6.
Part 2 of Chapter 6 uses further mathematical terms that are not defined here; it is written
for readers who already have them, and nothing in the rest of the book depends on it. Each definition says what the term means in
plain words and, where it matters, what it does **not** mean. No number in the volume depends on
understanding the mathematics; a reader who knows what the words mean can follow every argument.

### Counting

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

### Overlap and similarity

- **Jaccard index (J)** — a similarity between two lists, from 0 (nothing in common) to 1
  (identical). It is computed as shared items divided by all items in either list.
- **adjusted Rand index (ARI)** — a similarity between two groupings of the same objects,
  corrected for agreement that would happen by chance. Near 0 means the two groupings are
  roughly unrelated.
- **Spearman's ρ (rank correlation)** — whether two rankings put the same items near the same
  positions. Near 1 means the orders agree; it says nothing about the actual values.
- **AUC** — a score from 0.5 (no better than chance) to 1 (perfect) for how well a quantity
  separates two groups.

### Uncertainty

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

### Models and simulation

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

### Describing versus proving

A useful habit throughout: ask whether a sentence **describes this corpus** or **claims something
general**. "This substance appears in N cases" is a description. "This substance is
well evidenced" or "works" would be a general claim, and the corpus cannot support it: it holds
no doses and no outcomes, its records were extracted by machine, and its coverage is weighted
toward certain periods and schools. The volumes state their numbers so that the first kind of
sentence can be checked; they do not make the second kind.


---

# 2  How evidence gets graded

### Why grades at all

China's food–medicine homology (食药同源) catalog admits designated substances for food use in three batches: an 87-item base list (2002), six additions (2019), and nine additions (2023), reaching 102 items (B2 §1.1). Catalog admission is a regulatory act, not a statement about how much classical clinical evidence attaches to each substance (B2 §1.1). Checking the easy inference that catalog membership implies historical evidence requires counting how often each substance appears in the historical record, and in what company—which symptoms, which formulas (B2 §1.1).

These A–D letters belong to this project's counting rule. They are not grades of clinical-trial

evidence, and they cannot be turned into treatment recommendations. A grade answers that counting
question. It describes historical documentary frequency only, not safety or efficacy in the modern sense; the study provides no dose, safety, or modern-efficacy information (B2 §4.1). Historical real-world-data grading complements GRADE-type trial grading: it answers at the population-of-cases level what the accumulated clinical record supports, not dose, causality, or modern-safety questions (B2 §4.3). The registry serves evidence stratification and verification-target setting rather than efficacy adjudication; it is a prioritization input, not a verdict (B2 §1.2).

### The four ingredients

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

### The grading rule

The rule has four tiers (B2 §2.4):

- **A — "evidenced fingerprint":** support ≥30 cases and ≥3 registry pairs.
- **B — "preliminary fingerprint":** support ≥10 cases.
- **C — "scarce":** 1–9 cases.
- **D:** zero cases. (The substance ID cards in the Reference catalogue label this tier "no record in corpus"; B2 also calls these "zero-record" substances. All three wordings mean the same rule: zero matched cases in this corpus.)

The tier names are B2's own. "Evidenced" here means *seen in the records*, not *shown to work*, and
"fingerprint" means a recognisable, repeated pattern of symptoms. In plain words: A = found in at
least 30 case records, with at least 3 symptom associations that pass the counting rule.

The two dimensions are deliberately independent: support measures breadth of historical use; registry pairs measure concentrated, above-baseline symptom association (B2 §2.4). High support alone does not give tier A: a substance above the support floor with fewer than 3 pairs stays B. In the boundary check, Heizhima (黑芝麻, black sesame seed) (31 cases, 2 pairs), Zisu (紫苏, perilla leaf) (29, 2 pairs), and Xiangru (香薷, mosla herb) (28, 2 pairs) remain B at every support threshold, while Dingxiang (丁香, clove) (34, 3 pairs) is A at the 25 and 30 support thresholds and drops to B at 35 (B2 §3.6).

### What came out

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

The 21 A-grade substances are headed by Shengjiang (生姜, fresh ginger) (190 cases), Ejiao (阿胶, donkey-hide gelatin) (178), Ganjiang (干姜, dried ginger) (177), Taoren (桃仁, peach kernel) (168), Rougui (肉桂, cinnamon bark) (131), Mugua (木瓜, Chinese flowering quince fruit) (109), Maiya (麦芽, germinated barley) (103), and Yuzhu (玉竹, fragrant Solomon's seal rhizome) (88) (B2 §3.2). The exemplar is Gegen (葛根, kudzu root): 85 cases and 5 registry pairs, topped by lift 22.0 for dry-mouth-thirst; all five pairs are co-annotated in the classical formula registry by Gegen Tang (葛根汤). (The substance card in the Reference catalogue lists only four of these five pairs: the ID-card registry stores at most four pairs per substance.) Two of the five are resampling-sensitive: their bootstrap intervals include lift values below the registry threshold (B2 §3.2, Table 2).

Evidence takes two forms (B2 §3.4): "focused" substances concentrate high-lift associations, while "diffuse" substances show high usage with few or no qualifying pairs. Of the 51 B-grade substances, 21 have zero registry pairs despite substantial support—Shanyao (山药, Chinese yam) (134 cases, 0 pairs), Jinyinhua (金银花, honeysuckle flower) (165, 0), Tiepishihu (铁皮石斛, Dendrobium officinale stem) (226, 0). At the extreme, Gancao (甘草, licorice root) (912 cases) and Fuling (茯苓, poria) (947 cases), the two most-used substances, are both B-grade with only one registry pair each, because a substance used in a very large share of cases tends to show lift close to the ratio
between the symptom's frequency in this corpus and its frequency in the reference set. The distinction is not a ranking of value (B2 §3.4). B2 prints the pinyin of Dendrobium officinale stem as "Tiedishihu"; the catalogue spells it *tiepishihu* (card B11).

Thirteen substances have zero matched cases in the entire 4,259-case corpus: Wushaoshe (乌梢蛇, black-striped snake) and Fushe (蝮蛇, pit viper) (two snake species), Daidaihua (代代花, bitter orange flower), Yuganzi (余甘子, emblic leafflower fruit), Shaji (沙棘, sea buckthorn), Luohanguo (罗汉果, monk fruit), Yuxingcao (鱼腥草, houttuynia herb), Zhijuzi (枳椇子, raisin tree seed), Juju (菊苣, chicory), Huangjiezi (黄芥子, yellow mustard seed), Lingzhi (灵芝, reishi mushroom), Duzhong-ye (杜仲叶, eucommia leaf), and Shannai (山柰, sand ginger rhizome) (B2 §3.3). Ten belong to the 2002 base list and three to later additions (Shannai 2019; Lingzhi and Duzhong-ye 2023) (B2 §3.3). Two, Huangjiezi and Duzhong-ye, are declared scope artifacts: catalog and corpus names denote different substances or parts, so zero counts reflect matching scope rather than historical absence (B2 §3.3; §2.2). The substantive zero-record rate rises with batch recency—9/87 vs. 2/15—but all three counting calibers are non-significant (Fisher exact P=.40, .38, and .66; substantive rates 10.3% vs. 13.3%), a directionally consistent but statistically non-demonstrable trend at current batch sizes (B2 §3.3). In plain words: of the 87 substances listed in 2002, 9 left no trace in the case books; of the 15 added later, 2 did. Newer additions being less well recorded would make sense, but with numbers this small the difference could easily be chance, and the authors do not claim it.

B2 asks for a responsible reading of these negative results (B2 §4.2). A D-grade substance may be genuinely absent from period practice (most likely for modern-popular items); present under vocabulary outside the corpus normalization (addressable by alias expansion; the alias table is deliberately conservative); or present in books outside the 28-book corpus (addressable by corpus expansion). Two paths were tested: an alias probe of 24 additional historically documented aliases yielded one case (Zhijuzi via jijuzi), far below the ≥3-case reversal threshold, and all eleven substantive D items held; a cross-corpus probe against the 42-book annotation corpus (13,940 entries; semi-independent only, because the two corpora partly overlap in source books) found zero of the 13 D substances gain ≥3 entries there, reproducing support ranking at Spearman ρ=0.831 (B2 §4.2). The D list is a concrete verification target for corpus expansion, not a value judgment; zero classical records is a fact about the corpus period, not a verdict on the substances (B2 §4.2; §3.3).

### How sturdy the grades are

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

### The "internally locked, untimestamped" caveat

Before any analysis, the plan was fixed in an internally locked document dated 2026-11-12, deposited with the supplement (B2 §2.6). B2 states what that carries: no independent third-party timestamp; an attestation, not proof; all "a priori / pre-specified" statements should be read as internal documentation, not registration evidence (B2 §2.6). External timestamped registration (OSF) is pending an account, at which point the wording may be upgraded; "preregistered" is not used until a verifiable OSF timestamp exists (B2 title note; §2.6). For a reader, the plan's locked status—and the pre-specified character of thresholds, scan criteria, and analysis choices—rests on the authors' internal record, not an independent, publicly verifiable timestamp (B2 §2.6; Data and Code Availability).

The locked part comprised H1, A1, A2, A3 and their thresholds; the book-stratified permutation null and support-stratum FDR decomposition were a post-review extension, added after external review and flagged in the deposited plan, with results labeled wherever reported (B2 §2.6). The authors attest that no post-hoc parameter tuning occurred and that the primary hypothesis—which failed—is reported as failed (B2 §2.6).

### Known limits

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


---

# 3  How to read a substance ID card

### What this chapter does and does not do

- Educational description of a research corpus only. This chapter contains **no clinical or medical
  advice and no treatment recommendations**.
- The ground truth and data shown here are **provisional**.
- Corpus statements reproduced from the registry are **not hand-verified**; they are quoted as data
  fields, not endorsed as fact.

### What an ID card is

A substance ID card in the FMH Digital Identity Cards registry is a compact, structured summary of
one substance's footprint in the machine-extracted corpus. It does not tell a reader what to take or
how to treat anything. It tells a reader **what the registry recorded**, how much support was found,
and which associations are worth inspecting in the underlying cases.

This chapter reads one card — dried ginger (干姜, *ganjiang*) — field by field. Every value below is
taken verbatim from `data/substances.json`, where dried ginger is entry 3 in the array.

### Worked example: dried ginger (干姜)

#### 1. Identity fields

| Field | Value | What it means |
|---|---|---|
| `item_zh` | 干姜 | The Chinese headword used as the registry key. |
| `name_en` | dried ginger | The English common name filled for international readers. |
| `pinyin` | ganjiang | Hanyu pinyin without tone marks. |

The headword is the anchor: aliases, symptom pairs, formulas, and patterns are all attached to this
one entry. Sibling entries are kept separate where the registry treats them as distinct substances —
for example, fresh ginger (生姜, *shengjiang*, Tier A) is its own card, not merged into dried ginger.

#### 2. Evidence tier and descriptor

Card fields: `tier` = `A`, `tier_txt_zh` = 實證指紋, `tier_txt_en` = evidenced fingerprint.

The tier is the card's headline evidence grade. The rule below is the registry's published grading
rule (preprint B2, §2.4 "Grading"); the English tier names for A, B and C are B2's own:

- **Tier A — evidenced fingerprint (實證指紋):** support ≥30 cases **and** ≥3 registry pairs.
- **Tier B — preliminary fingerprint (初步指紋):** support ≥10 cases, without meeting both Tier A
  conditions.
- **Tier C — scarce (記錄稀缺):** 1–9 cases.
- **Tier D — no record in corpus (全庫無記錄):** zero cases. (The English is quoted from the
  card's own `tier_txt_en` field; B2 gives no separate English label for D and writes only
  "zero cases".)

The two ingredients are deliberately independent. In B2's words: "support measures breadth of
historical use; registry pairs measure concentrated, above-baseline symptom association." The tiers
are therefore **not** a ladder of support, and a Tier B substance can rest on far more cases than a
Tier A one. In this registry poria (茯苓, *fuling*) is Tier B with 947 cases and clove (丁香,
*dingxiang*) is Tier A with 34: what separates them is the number of registry pairs, not the number
of cases. B2 also states that the A/B boundary is a criterion choice, not an empirical fact — it
moves when the thresholds move.

A "registry pair" is a substance–symptom association that entered the registry under B2's criterion:
co-occurrence in ≥3 cases with lift ≥3 (B2 §2.3). That criterion is a descriptive filter for registry
membership, not a significance test.

Grades describe historical documentary frequency only. In B2's words: "Nothing in this registry
constitutes a therapeutic claim." Read the tier together with `support_n` and the fields below.

#### 3. `support_n` — how much support

Value: **177**.

`support_n` is the number of distinct classical cases in which the substance appears. B2 calls it
"support" and defines it as "the number of distinct cases matched to s" — a case that names the
substance twice counts once.
For context, dried ginger sits in Tier A with 177 supporting records; fresh ginger (生姜, *shengjiang*)
has 190, and poria (茯苓, *fuling*, Tier B) has 947. Support count and tier are related but not
identical: the tier is a graded footprint, while `support_n` is the raw count. A high number means
more corpus material to inspect, not stronger clinical proof.

#### 4. `alias_names_zh` — aliases and processed forms

Dried ginger has ten recorded aliases:

干姜 (gan jiang); 泡淡生干姜 (pao dan sheng gan jiang); 淡干姜 (dan gan jiang); 炒干姜 (chao gan jiang); 炒淡干姜 (chao dan gan jiang); 炒黄干姜 (chao huang gan jiang); 炮干姜 (pao gan jiang); 生干姜 (sheng gan jiang); 生淡干姜 (sheng dan gan jiang); 蜜炙干姜 (mi zhi gan jiang).

Aliases matter because the corpus uses many historical and processing-specific names. The registry
groups those aliases under one card so that records naming 炒干姜 or 炮干姜 still count toward dried
ginger. The accompanying `note_zh` field records a grouping decision: the 2002 catalogue entry
「生薑（或乾薑）」 lists dried ginger separately, and processed ginger (炮薑) and ginger charcoal
(薑炭) were not merged in. Notes like this are the audit trail for what was and was not combined.

#### 5. `top_symptom_pairs` — symptoms, lift, and n

Each card lists its top symptom pairs. Each pair carries the symptom term (`symptom_zh`), an
association score (`lift`), a supporting count (`n`), and optionally a formula (`formula_zh`) with a
short basis sentence (`basis_zh`). For dried ginger the four pairs are:

| Symptom (`symptom_zh`, with English gloss) | `lift` | `n` | `formula_zh` | `basis_zh` (verbatim, not hand-verified) |
|---|---|---|---|---|
| 嘔吐 (vomiting) | 8.37 | 19 | 理中丸 (li zhong wan, "Center-Regulating Pill") | 理中丸中干姜能温中散寒，止呕止泻，用于治疗呕吐。 — English (draft translation of the registry sentence, not advice): "In Li Zhong Wan, Gan Jiang can warm the middle and disperse cold, stop vomiting and stop diarrhea, and is used to treat vomiting." |
| 腹痛 (abdominal pain) | 5.51 | 25 | 四逆汤 (si ni tang, "Four Reversal Decoction") | 四逆汤中干姜温中散寒，以治腹痛 — English (draft translation of the registry sentence, not advice): "In Si Ni Tang, Gan Jiang warms the middle and disperses cold, to treat abdominal pain" |
| 不得臥 (cannot lie down to sleep)* | 3.97 | 9 | 干姜人参汤 (gan jiang ren shen tang, "Dried Ginger and Ginseng Decoction") | 干姜味辛，性温，能温中止呕，散寒止痛，故可用于治疗不得卧。 — English (draft translation of the registry sentence, not advice): "Gan Jiang is pungent in flavor and warm in nature, can warm the middle and stop vomiting, disperse cold and stop pain; therefore it can be used to treat inability to lie down." |
| 不欲飲食 (poor appetite) | 3.08 | 7 | — | — |

The English glosses in parentheses are reading aids, not clinical terminology. Where B2 has a
published rendering, the gloss in the table is B2's own; a gloss marked * is a proposed
translation with no published source and awaits expert sign-off. The full glossary for the
registry's sixteen symptom terms is given at the start of the Reference catalogue.

How to read the columns:

- **`lift`** compares how often the symptom appears in this substance's cases against a baseline
  frequency for that symptom. In B2 the baseline is the symptom's frequency across a curated Shang
  Han Lun formula registry, not its frequency in this corpus (B2 §2.3). Higher lift means a more
  distinctive association. Dried ginger's 嘔吐 (vomiting) pair
  (lift 8.37, n 19) is stronger than its 不欲飲食 (poor appetite) pair (lift 3.08, n 7).
- **`n`** is the co-occurrence count: the number of distinct cases in which the substance and the
  symptom appear together. Always read `lift` and `n` together:
  a dramatic lift resting on a tiny `n` is a lead, not a conclusion. Here 腹痛 (abdominal pain) has the largest count
  (n 25) while 嘔吐 (vomiting) has the highest lift.
- **`formula_zh`** and **`basis_zh`** are optional. Where present, they name a formula the corpus
  associates with the pair and give the machine-extracted rationale. Where absent (as with
  不欲飲食, poor appetite), the card leaves them blank. The rationale sentences are **corpus statements, not
  hand-verified**, and are reproduced here as data, not as medical guidance.

#### 6. `top_formulas_zh` — associated formulas

Dried ginger's card lists four top formulas: 生姜泻心汤 (sheng jiang xie xin tang, "Fresh Ginger Heart-Draining Decoction"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 都气丸 (du qi wan, "Qi-Holding Pill"); 香砂枳术丸 (xiang sha zhi zhu wan, "Costusroot, Amomum, Immature Orange and Atractylodes Pill").

These are the formulas most frequently associated with the substance in the extracted records. The
list is a reading aid: it points to the formulas and cases a learner can examine next. It is raw
frequency-style summary data, not a prescribing list.

#### 7. `top_patterns_zh` — associated patterns

The card lists: 证型 (zheng xing, "pattern type"); 痰饮内阻 (tan yin nei zu, "internal obstruction of phlegm-rheum"); 阳气欲尽，浊阴冲逆 (yang qi yu jin zhuo yin chong ni, "yang qi about to be exhausted, turbid yin rushing upward"); 肝胃同治 (gan wei tong zhi, "liver and stomach treated together").

Pattern fields summarize the pattern labels attached to associated cases. Some entries are generic
placeholders produced during extraction (for example, 证型 or 证型未提及 rather than a named
pattern); others carry a specific phrase from the source record. A reader should expect this mixture
in a machine-extracted corpus and treat each phrase as an unverified pointer back to the source case.

#### 8. `caution_zh`, `note_zh`, and `source`

- For dried ginger, `caution_zh` is empty: the card records no caution string for this entry.
- `note_zh` is present and documents the catalogue/merging decision described in section 4.
- `source` stamps provenance: `FMH Digital Identity Cards v1 embedded registry (site apps/idcards),
  extracted 2026-12-16`.

Caution strings, where a card carries them, are registry annotations reproduced for completeness.
They are **not** medical advice or dosing guidance.

### Reading checklist

1. Read `item_zh`, `name_en`, and `pinyin` to fix the substance's identity.
2. Read `tier` with its bilingual descriptor to place the evidence band.
3. Read `support_n` to see how much corpus material stands behind the card.
4. Inspect `alias_names_zh` and `note_zh` to see what was merged or excluded.
5. Read `top_symptom_pairs` as (symptom, lift, n) triples; check `formula_zh` and `basis_zh` where present.
6. Read `top_formulas_zh` and `top_patterns_zh` as pointers into the cases.
7. Keep the labels in view: provisional data, **not hand-verified** corpus statements, and no
   clinical or treatment advice.


---

# 4  Classical cases: what the 4,259 structured records look like

### From a case record to a structured row

A case book is a doctor's record of patients. In this corpus each consultation has been turned
into a row with six parts, and the evidence grades of Chapters 2 and 3 and of the Reference catalogue are counts over those columns (Handbook Ch.2 §2.1):

- **book** — provenance: which text the case comes from;
- **symptoms** (主觀症狀) — what the patient reports;
- **pulse** (脈象) — what the practitioner feels;
- **pattern** (證型) — the practitioner's synthesis of the presentation;
- **formula** (方劑) — the prescription as the text names it;
- **herbs** (藥味) — the substances the prescription is built from.

Symptoms and herbs are separated inside their fields by the Chinese enumeration comma `、`
(source pack).

In plain words: first a program divides a book into passages that may each describe a
consultation (where several stick together, the case count is a lower bound); next a language model
sorts each passage into the six fields; finally a rule checks that every extracted herb and symptom
actually occurs in the passage. The technical description follows. The text was turned into rows in three stages (Handbook Ch.2 §2.2). The first, **segmentation**,
splits a book into candidate case segments using attribute markers and formula-name detection;
where several cases stick together in one segment, the case count is a lower bound. The second,
**structured extraction**, sends each segment to a language model (GLM-flash) with a
format-stable prompt, which returns the six fields. The third, **rule-based back-checking**,
requires every extracted herb and symptom string to appear in the original text; this zero-LLM
audit catches hallucination, with an herb unseen rate of 1.3%, a symptom unseen rate of 4.6%,
and 82% of cases free of extraction error (Handbook Ch.2 §2.2).

The rows are machine-extracted from public-domain digitizations of Ming–Qing to early Republican
case books and are not verified item by item by hand (source pack; B2 §2.1). The audited
token-error rates are 2.7% for herbs and 6.6% for symptoms (Handbook Ch.2 §2.3; B2 §2.1). Read
the sample rows below with those two numbers in mind.

Two kinds of mistake were counted. The first pair (1.3%, 4.6%) counts invented words: herb or
symptom names produced by the model that do not occur in the original text. The second pair (2.7%,
6.6%) is wider: it also counts words that were missed or split in the wrong place (Handbook Ch.2
§2.3).

### The corpus at a glance

All the numbers about the 4,259 cases in this book come from one data file. The corpus analysed
in this volume is the file of record `results/v65_yian_alllib.csv`: 4,259
cases from 28 books in six columns (source pack; B2 §2.1).

| Statistic | Value |
|---|---|
| Cases (rows) | 4,259 |
| Source books | 28 |
| Columns | 6: book, symptoms, pulse, pattern, formula, herbs |
| Cases with a symptoms entry | 4,227 |
| Cases with a pulse entry | 1,996 |
| Cases with a pattern entry | 2,751 |
| Cases with a formula entry | 2,094 |
| Cases with an herbs entry | 3,668 |
| Cases with all six fields filled | 965 |

Two readings of the table are worth keeping in mind. First, most cases carry a symptoms entry
(4,227) and an herbs entry (3,668), but a pulse entry appears in only 1,996 of the 4,259 cases,
and a pattern entry in 2,751. Second, only 965 cases have all six fields filled at once, so a
large share of rows are partly empty (source pack). The table counts filled fields in the extracted dataset. A blank may mean that the book did not
record the information, or that the extraction did not capture it; the table cannot tell the two
apart.

### Three sample cases, translated

The three rows below are reproduced verbatim from the source pack, field by field: book,
symptoms, pulse, pattern, formula, herbs. The English after each row is a literal rendering, not
a diagnosis. Every herb is given with its Chinese name, its pinyin and a standard English
name; every formula with its Chinese name, pinyin and a literal name.

Translations below are machine drafts and have not yet been reviewed by an expert; the Chinese
row is the record of reference.

#### Sample 1

```
book: 临证指南
symptoms: 脉左浮弦数、痰多、脘中不爽、烦则火升眩晕、静坐神识稍安
pulse: 脉左浮弦数
pattern: 少阳阳明同治法（痰火）
formula: 羚羊角 连翘 香豆豉 广皮白 半夏曲 黑山栀
herbs: 羚羊角、连翘、香豉、皮白、半夏曲、黑山栀
```

- **book**: 临证指南 (Linzheng Zhinan, a case book).
- **symptoms**: the pulse on the left is floating, wiry (taut, like a stretched string) and rapid
  (脉左浮弦数); abundant phlegm (痰多); discomfort in the epigastric region (脘中不爽); when irritated, fire rises and there
  is dizziness (烦则火升眩晕); sitting quietly, the spirit is a little calmer (静坐神识稍安).
- **pulse**: the pulse on the left is floating, wiry and rapid (脉左浮弦数).
- **pattern**: method of treating Shaoyang and Yangming together (少阳阳明同治法), phlegm-fire
  (痰火). These are traditional categories; the row does not translate them into a modern diagnosis.
- **formula**: 羚羊角 连翘 香豆豉 广皮白 半夏曲 黑山栀 — pinyin: Lingyangjiao, Lianqiao, Xiang Douchi,
  Guang Pi Bai, Banxia Qu, Hei Shanzhi. This row's formula field lists ingredients rather than
  a named formula, and is kept as recorded.
- **herbs**: 羚羊角 (Lingyangjiao, antelope horn); 连翘 (Lianqiao, forsythia fruit); 香豉 (Xiangchi, fermented soybean; the formula field writes 香豆豉); 皮白 (Pi Bai, as recorded; the formula field writes 广皮白 — identification needs expert confirmation); 半夏曲 (Banxia Qu, fermented pinellia); 黑山栀 (Hei Shanzhi, charred gardenia fruit).

#### Sample 2

```
book: 书396
symptoms: 发热、头痛、口渴、大便秘结、脉洪大、夜出臭汗、次日清爽、额上仍热、发热咳嗽、口渴殊甚、恶心、四肢皆冷、语言懒倦、咳嗽
pulse: 脉洪大
pattern: 阳明少阳二经之症
formula: 白虎汤
herbs: 石膏、知母、甘草、粳米、葛根、天花粉
```

- **book**: 书396 (Shu 396, a book identifier).
- **symptoms**: fever (发热); headache (头痛); thirst (口渴); constipation (大便秘结); pulse
  surging and large (脉洪大); foul-smelling sweat at night (夜出臭汗); feeling clear-headed the next
  day (次日清爽); forehead still hot (额上仍热); fever with cough (发热咳嗽); thirst
  especially severe (口渴殊甚); nausea (恶心); coldness in all four limbs (四肢皆冷); tired and languid in speech (语言懒倦); cough (咳嗽).
- **pulse**: surging and large (脉洪大).
- **pattern**: a disorder of the Yangming and Shaoyang channels (阳明少阳二经之症).
- **formula**: 白虎汤 (Baihu Tang, literally "White Tiger Decoction"), a named classical
  formula; the literal name is given here for learners only.
- **herbs**: 石膏 (Shigao, gypsum); 知母 (Zhimu, anemarrhena rhizome); 甘草 (Gancao, licorice root); 粳米 (Jingmi, japonica rice); 葛根 (Gegen, kudzu root); 天花粉 (Tianhuafen, trichosanthes root).

#### Sample 3

```
book: 书399
symptoms: 身热咳嗽、左胁作痛、神昏不宁、迷昧、气升痰嘶、痰色稠黄、齿垢颧红、自汗、渴饮、痰中屡屡见红
pulse: 脉数浮弦
pattern: 风温
formula: 竹叶石膏汤加味
herbs: 麦冬、石膏、桑白皮、天花粉、梨肉、制半夏、北沙参、马兜铃、淡竹叶
```

- **book**: 书399 (Shu 399, a book identifier).
- **symptoms**: body heat with cough (身热咳嗽); pain in the left rib-side (左胁作痛); clouded spirit with restlessness (神昏不宁); muddled (迷昧); qi rising with phlegm and hoarseness
  (气升痰嘶); phlegm thick and yellow (痰色稠黄); tooth grime and flushed cheeks
  (齿垢颧红); spontaneous sweating (自汗); thirst with desire to drink (渴饮); repeatedly blood-streaked
  phlegm (痰中屡屡见红).
- **pulse**: rapid, floating and wiry (脉数浮弦).
- **pattern**: wind-warmth (风温).
- **formula**: 竹叶石膏汤加味 (Zhuye Shigao Tang Jiawei, literally "Bamboo Leaf and Gypsum
  Decoction with additions"; 加味 means that ingredients were added to the base formula).
- **herbs**: 麦冬 (Maidong, ophiopogon tuber); 石膏 (Shigao, gypsum); 桑白皮 (Sang Baipi, mulberry root bark); 天花粉 (Tianhuafen, trichosanthes root); 梨肉 (Lirou, pear flesh); 制半夏 (Zhi Banxia, prepared pinellia tuber); 北沙参 (Bei Shashen, glehnia root); 马兜铃 (Madouling, aristolochia fruit — see the note below); 淡竹叶 (danzhuye, lophatherum herb, the same rendering as in the 102-substance registry).

  *Aristolochia fruit is named here only because the historical record contains it. Plants of this group contain aristolochic acid, which is known to be harmful; nothing in this chapter is a recommendation to use any substance.*

### What "support" counts, and what it does not

For a given substance, its **support** is the number of distinct cases matched to it (B2 §2.3).
Case-level deduplication applies: a case that mentions the same substance twice counts once, so
support measures distinct consultations rather than how verbose any single case is (B2 §2.3). A
support count is therefore a statement about the written record — how often a substance occurs
in matched cases — and not a statement about effect.

Support also cannot reach past the columns it is built from. The corpus records herb lists but
not dosage, so two prescriptions with the same herbs and different doses are indistinguishable
(Handbook Ch.6 §6.3). It records what was prescribed, not what happened, because the outcome
column (转归) is not systematically present in classical case books (Handbook Ch.6 §6.4).

### Closing caution

These cases are historical records of what was prescribed. They are not evidence that any
treatment worked, and nothing in this chapter is medical advice. The corpus records
prescriptions but not dosage (Handbook Ch.6 §6.3), and what was prescribed but not what happened
(Handbook Ch.6 §6.4); a count of cases is a count of records, and should be read that way.


---

# Walkthrough  One substance, end to end: dried ginger

*This walkthrough uses only what is already in this book, plus one real case record from the
corpus file. Nothing in it is medical advice.*

This page follows one substance from the list, to its grade, to its card, to one case record, and
ends with what you can and cannot conclude. The card itself is read field by field in Chapter 3.

#### Step 1 — The list

Dried ginger (干姜, *ganjiang*) is one of the 102 substances on China's food–medicine homology
list. Fresh ginger (生姜, *shengjiang*) is a separate entry with its own card. Being on the list
means the substance is admitted for food use. It says nothing about how much recorded experience
stands behind it.

#### Step 2 — The grade

Dried ginger is **grade A**. The rule for A is: at least 30 cases **and** at least 3 "registry
pairs". Dried ginger has 177 cases and 4 pairs shown on its card, so it passes both conditions
with room to spare.

Check that against the grade's meaning. "A" does not mean dried ginger works, or is safe, or is
more valuable than another substance. It means: widely recorded, with a concentrated symptom
pattern.

#### Step 3 — The count behind the grade

**Support: 177.** This is the number of distinct case records, out of 4,259, in which dried ginger
is named. A record naming it twice counts once.

The registry merges historical and processed names under one card — ten aliases in all, such as
炒干姜 (chao ganjiang, stir-fried dried ginger) and 炮干姜 (pao ganjiang, blast-fried dried ginger) —
so that records using those names still count.

For comparison: fresh ginger has 190 cases and poria (茯苓, *fuling*) has 947 and is grade B. More cases does not mean grade A.

#### Step 4 — The symptom pairs

The card lists four pairs. Each gives a symptom, a **lift**, and **n** (the number of cases in
which the substance and the symptom appear together):

| Symptom | Lift | n |
|---|---|---|
| 嘔吐 vomiting | 8.37 | 19 |
| 腹痛 abdominal pain | 5.51 | 25 |
| 不得臥 cannot lie down to sleep * | 3.97 | 9 |
| 不欲飲食 poor appetite | 3.08 | 7 |

\* a proposed translation, not yet confirmed by an expert.

- **Lift** is how much more often the symptom appears in dried ginger's cases than a fixed
  reference rate would lead one to expect. A lift of 3 means "three times the reference rate".
- **n** is how many cases that rests on.

Read the two together. Vomiting has the highest lift (8.37) and rests on 19 cases. Abdominal pain
has a lower lift (5.51) but the largest count (25). Poor appetite has a lift of 3.08 on 7 cases:
it passes the rule, but only just, and on few cases. That is a lead, not a conclusion.

A pair enters the list when the two appear together in at least 3 cases with a lift of at least
3. The rule is a filter, not a test. By the study's own check, about 36 to 46 percent of the pairs
on the full registry would be expected from chance alone, and the check does not say which ones.

#### Step 5 — The formulas and patterns

The card's field for the formulas most often associated with dried ginger lists four: 生姜泻心汤 (*Sheng Jiang Xie Xin Tang*, "Fresh Ginger Heart-Draining Decoction"), 温胆汤 (*Wen Dan Tang*, "Gallbladder-Warming Decoction"), 都气丸 (*Du Qi Wan*, "Qi-Holding Pill") and 香砂枳术丸 (*Xiang Sha Zhi Zhu Wan*, "Costusroot, Amomum, Immature Orange and Atractylodes Pill"). Separately, the symptom-pair table attaches a formula to two of its four pairs: 理中丸 (*Li Zhong Wan*, "Center-Regulating Pill") with vomiting, and 四逆汤 (*Si Ni Tang*, "Four Reversal Decoction") with abdominal pain. The card also lists the traditional patterns attached to those cases.

These are pointers. They tell a learner where to look next. They are not a prescribing list, and
some entries are placeholders left by the extraction program rather than real patterns.

#### Step 6 — One real case record

The following row is copied verbatim from the corpus file of record (`results/v65_yian_alllib.csv`).
It names dried ginger, its formula belongs to the 理中 family that the card attaches to the vomiting pair, and its symptoms
include vomiting.

```
book: 书365
symptoms: 疟痢并作、月余不愈、饮食全减、形羸瘦、身体沉重、手足寒逆、时复麻木、皮肤痂疥如疠之状、无力以动、心腹痞满、呕逆不止
pulse: 脉弦而微如蛛丝
pattern: 寒湿为病，久淹，真气衰弱，形气不足，病气亦不足
formula: 理中汤加附子，养脏汤加附子
herbs: 附子、人参、白术、干姜、甘草、肉桂
```

English (draft translation, not reviewed by an expert; the Chinese row is the record of
reference):

- **book**: 书365 (Shu 365, a book identifier).
- **symptoms**: intermittent fever and dysentery occurring together (疟痢并作); not recovering
  after more than a month (月余不愈); food intake much reduced (饮食全减); body emaciated (形羸瘦);
  body feels heavy (身体沉重); hands and feet cold (手足寒逆); occasional numbness (时复麻木); skin
  sores and scabs like a chronic skin ailment (皮肤痂疥如疠之状); too weak to move (无力以动);
  fullness and blockage in chest and abdomen (心腹痞满); vomiting that does not stop (呕逆不止).
- **pulse**: wiry and faint, thin as a spider's thread (脉弦而微如蛛丝).
- **pattern**: cold-damp disease, long-standing, with the body's vital qi weakened, constitution
  and qi insufficient, and the "disease qi" also insufficient (寒湿为病，久淹，真气衰弱，形气不足，病气亦不足).
  This is a traditional description, not a modern diagnosis.
- **formula**: 理中汤加附子 (*Li Zhong Tang Jia Fuzi*, "Center-Regulating Decoction with Added
  Aconite") together with 养脏汤加附子 (*Yang Zang Tang Jia Fuzi*, "Viscera-Nourishing Decoction
  with Added Aconite"); 加 means that an ingredient was added to a base formula.
- **herbs**: 附子 (*fuzi*, aconite root); 人参 (*renshen*, ginseng root); 白术 (*baizhu*,
  atractylodes rhizome); 干姜 (*ganjiang*, dried ginger); 甘草 (*gancao*, licorice root); 肉桂
  (*rougui*, cinnamon bark).

*Aconite is named here only because the historical record contains it. This book carries no safety information about any substance, and nothing on this page is a recommendation to use any substance.*

#### Step 7 — What is not in the record

Look at what the row does **not** contain:

- **No dose.** Six herbs are named; the amounts are not.
- **No outcome.** The record says what was prescribed, not what happened to the patient.
- **No confirmation by hand.** The row was extracted by machine. In the audit, about 82 percent of
  cases were free of extraction error; this row has not been individually checked against the book
  it came from.

#### Step 8 — What you can and cannot conclude

**You can conclude:**

- Dried ginger was recorded often, in 177 of 4,259 cases, and its symptom pattern is concentrated
  enough to meet the grade A rule.
- It was recorded together with vomiting, abdominal pain and other symptoms more often than the
  reference rate would lead one to expect.
- One real record shows it prescribed alongside aconite, ginseng, atractylodes, licorice and
  cinnamon bark, in a case described with traditional terms.

**You cannot conclude:**

- That dried ginger treats vomiting, or anything else.
- What dose was used, or whether the patient recovered.
- That the vomiting association is more than chance. It is one of the registry pairs, and the
  registry as a whole carries an expected chance fraction of 36 to 46 percent.
- That dried ginger, or any ingredient in that record, is safe or suitable for anyone today.

#### One loose end, reported as found

A plain text search of the corpus file for the two characters 干姜 finds **186** rows. The
registry's support for dried ginger is **177**. The difference is expected to come from the
matching rules (which names and processed forms are counted or merged — see the card's note), but
it has **not** been traced row by row. It is recorded here because a reader who counts will find
it, and an unexplained gap is worse than a stated one.

#### Try it yourself

- Open the card of another grade A substance in the Reference catalogue. Find its support count
  and its pairs. Which pair has the largest count behind it? Which has the highest lift? Are they
  the same one?
- Licorice (甘草, *gancao*) is named in 912 cases and is grade B. Using Step 4 and the guide to
  numbers, explain why.
- Pick a grade D substance. From Chapter 2, what are the three possible reasons it might have no
  records, and which of them could be fixed by reading more books?


---

# 5  The larger corpus: 597 books, 619,440 statements

### What one "statement" is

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

The rows just described are **cases**: one row per consultation, with the symptoms the patient reported, the pulse the practitioner felt, the pattern the practitioner synthesized, the formula prescribed and the herbs composing it (Handbook §2.1). The 4,259-case corpus behind the evidence grades (Chapters 2 to 4 and the Reference catalogue) is built from such rows (Handbook §5.1; B2 §2.1).

The 597-book corpus described below is counted in a different unit, the **statement**: one source-keyed claim of formula and herb indications, with fields for the statement text, formula, symptoms, herbs, claim type, source book, source chunk and registry-match flags (Data dictionary, section 1). A case is a consultation; a statement is a line of evidence keyed to the source text. Counts in one unit are not counts in the other (Handbook §5.3). In plain words: a statement is a short passage from a book saying what a formula or herb is used for, together with a record of which book and passage it came from. It is not a patient's consultation.

### From four books to 28 — and the 597-book pipeline

The corpus began with 4 books and 1,019 cases. It was expanded to 28 books (4,259 cases) by adding public-domain digitizations (Handbook §5.1). The expansion was not random: it reflects the availability of structured digitizations for Ming–Qing and early Republican case books, with a Jiangzhe (江浙) medical school weighting disclosed as a coverage limitation (Handbook §5.1).

In plain words: an earlier test asked which formulas at least 80% of the books agree on. When
the number of books rose from 24 to 42, the answer fell from 12 formulas to 6, and nothing new
joined the list. That is expected, because 80% of 42 books is a harder test than 80% of 24. The
underlying point held: different case books overlap very little in which formulas they use.

Expansion changes what consensus sets contain. Separately from the 28-book case corpus, a comparison across an expansion from 24 to 42 books (the source does not say which books this used) found that the 80%-threshold consensus set narrowed from 12 to 6 formulas—a single-direction narrowing with zero new entrants (Handbook §5.2). The source describes this dilution as expected when the threshold scales with the denominator; the substantive finding—that cross-book Jaccard remains low—was unchanged (Handbook §5.2).

The corpus-wide extraction pipeline (v158) has ingested 597 source books, up from the original 28; the count is of books ingested, not publications (Handbook §5.3). In plain words: a computer process has now read 597 books, not just 28; the number counts books read, not separate publications. As of 2026-12-12, 597 of them have been processed, yielding 619,440 structured statements of formula and herb indications, machine-extracted and not verified item by item by hand (Handbook §5.3). The source names three uses the expanded corpus will enable: higher statistical power for cross-book robustness tests; coverage of schools beyond the Jiangzhe tradition; and detection of rare herb pairs currently below the co-occurrence threshold (Handbook §5.3).

### How the records are checked, and why "not hand-verified" matters

Extraction runs in three stages (Handbook §2.2). In segmentation, text is split into candidate case segments using attribute markers (「屬性：」) and formula-name detection; multi-case adhesion within a single segment is a known limitation that produces a lower bound on case count (Handbook §2.2). In structured extraction, each segment is sent to a large language model (GLM-flash) with a format-stable prompt, and the model outputs patient context, symptoms, pulse, pattern, formula name, and herb list as structured fields (Handbook §2.2). In rule-based back-checking, every extracted herb and symptom must appear as a substring in the original text; this zero-LLM audit is designed to catch hallucinations (Handbook §2.2).

The back-check found an herb unseen rate of 1.3% and a symptom unseen rate of 4.6%, with 82% of cases free of extraction error (Handbook §2.2). The quality table reports the same audit under its own headings: herb extraction error 2.7% and symptom extraction error 6.6% (these also count missed and mis-split tokens), the same 82%, and the herb figure again as "hallucination rate <1.3%" (Handbook §2.3). The source calls these numbers the quality contract: every downstream number inherits these error rates, and the perturbation experiments in Volume 2, Chapter 9—audit instrumentation, not the subject of this volume—quantify their impact on final grades (Handbook §2.3).

Human review sits alongside machine checking as a gate. After extraction, a random sample of flagged cases undergoes human review, in which the reviewer checks whether the structured extraction matches the source text; the review is single-reviewer, disclosed as a limitation, with a dual-expert κ upgrade path reserved (Handbook §3.1). The deterministic audit engine (v87.3) encodes a 102-item FMH catalog (exact match), 36 shi-ba-fan pairs (十八反, "the eighteen antagonisms", as counted in the official pharmacopoeia), 10 shi-jiu-wei pairs (十九畏, "the nineteen incompatibilities"), 12 pregnancy-taboo herbs, and false-friend exclusions such as 香附子 (xiangfuzi, Cyperus rhizome) ≠ 附子 (fuzi, aconite), where one herb's name contains the other's as a substring (Handbook §3.2, Ch.4 §4.3). Its self-test reports 15/15 assertions passing and a median latency of 0.05 ms per audit (Handbook §3.2). The falsification registry registers research claims (67 in the parent handbook's chapter text, 73 in the repository's current README) with pre-written death conditions: each specifies the assertion, the threshold that would kill it, and the script that tests it (Handbook §3.3). These engines are instrumentation for checking the record, not evidence that any substance or formula works.

The phrase "not hand-verified" matters because the 619,440 statements are machine-extracted and not verified item by item by hand (Handbook §5.3). Human review covers a random sample of flagged cases, not every record (Handbook §3.1). Machine extraction is not line-by-line human verification, and the error rates above should travel with any use of the numbers (Handbook §2.3).

### What the corpus is good for, and what it is not

The source states four limits. **Temporal and regional bias:** the corpus centers on Ming–Qing and early Republican clinical practice, with Jiangzhe school predominance; herbs popular in other schools or regions may be underrepresented, the historical window does not cover pre-Ming practice, and zero-record findings are facts about the corpus period, not about the substances (Handbook §6.1). **The vocabulary domain gap:** the symptom normalization vocabulary is the Shanghan Lun domain (208 terms), while Ming–Qing case records use colloquial symptom descriptions that do not map to this classical vocabulary; only 30% of the 1,429 unique symptom words in the corpus can be mapped to the 208-term vocabulary, and the source calls this a lexical gap—a domain-level non-overlap, not a synonym variation problem (Handbook §6.2). This counts distinct word forms: about 3 in 10 of the 1,429 different symptom expressions could be matched to the 208-term list. It is not a statement about the share of symptom mentions, which the source does not give. **No dose data:** the corpus does not capture dosage information, so two prescriptions with the same herb list but different doses are indistinguishable, and individualized dosing practice is invisible to the schema (Handbook §6.3). **No outcome data:** the corpus records what was prescribed, not what happened; treatment-to-outcome mapping requires the 转归 (outcome) column, which is not systematically present in classical case books, and the N-of-1 design (Volume 2, Chapter 14) is the response, generating outcome data prospectively (Handbook §6.4).

The uses the source names for the expanded corpus are higher statistical power for cross-book robustness tests, coverage of schools beyond the Jiangzhe tradition, and detection of rare herb pairs currently below the co-occurrence threshold (Handbook §5.3). The corpus is not evidence that any substance or formula works: zero-record findings are facts about the corpus period, not about the substances (Handbook §6.1), and the record captures prescriptions without dose or outcome data (Handbook §6.3–§6.4).

### Access

Downloads, the data dictionary and licences are listed in the volume's Appendix.


---

# 6  Reading the classics with data

### Part 1 — In plain words

*This part needs no mathematics. Part 2 gives the same material with its numbers and sources, for readers who want them.*

**The book and the question.** The *Shanghan Lun* (Treatise on Cold Damage, from about 200 CE) is one of the founding texts of Chinese medicine. It pairs symptom patterns with prescriptions. Two research papers asked whether this pairing can be studied as a measurable object, without either believing or disbelieving in it. They used its 78 formulas, 209 symptoms and 74 herbs, checked one by one against a standard edition of the text.

**First question: how is the system organised?** Think of each formula as a bundle of herbs and a bundle of symptoms. Do formulas that share herbs also share symptoms? Mostly not. Formulas fall into families by their *ingredients*; their *symptom descriptions* overlap widely and do not separate the families cleanly. One traditional sorting principle was also tested: the yin–yang division is not the main axis along which the formulas vary.

**Second question: how much does it take to tell two formulas apart?** If you know only which symptoms are present, ten pairs of formulas look identical. Add information about the stage of illness, and six pairs remain. Add the herbs, and three remain — all three being a basic formula and an enlarged version of itself. The paper notes that these last three can only be told apart by negative evidence or by the response to the prescription, and that the text itself records such a confirmation step.

**Third question: does a "no" answer count?** The papers simulated an asking procedure: at each step, ask the question that is expected to narrow the possibilities most, and stop when one formula is clearly ahead. One version of the procedure used every answer, "yes" and "no". Another used only "yes" answers — the habit of recording what the patient complains of and not what was asked about and denied. On the same simulated patients, the first reached an accuracy of 0.83; the second 0.48, while asking more questions. In other words, about eight times out of ten against fewer than five, on cases generated by a computer. In other words, about eight times out of ten against fewer than five. The test was this: a\ncomputer generated a case from one of the book's formulas, and the procedure had to work out\nwhich one. These are guesses about computer-generated cases, not about people. In the papers' words, completeness of questioning, not the number of symptoms asked about, is what matters.

**How far can this be trusted?** The papers stress-tested the third result. It held when the simulated patients were generated differently from the model's assumptions, and in each of the six traditional channel groupings. But a deliberate test also showed that the size of the gap does **not** depend on the real formula–pattern correspondences: shuffling that structure away leaves a gap of similar size. So the result is a statement about the value of negative answers in general, not evidence that the classical correspondences are special. The papers say this themselves.

**Where the data agrees with tradition, and where it does not.** The five single most informative questions include fever, sweating, diarrhoea and urinary difficulty — which match three of the first four questions in a traditional mnemonic, the Ten Questions Song, from the early nineteenth century. The authors present this as an observation, not a proof.

**What this is and is not.** The patients are simulated, not real. The corpus is a teaching skeleton of 78 formulas, not the whole tradition or clinical practice. Several results wait on a check of how consistently two annotators label the symptoms. Nothing here shows that a formula works, and none of it is medical advice. What it does show is that a classical text can be turned into something countable — and that one of its own maxims, "it is not necessary that all [symptoms] be present", has a precise reading once "no" answers are counted as information. The authors use the maxim as an analogy for their model; the model does not establish what the original author meant.

### Part 2 — For the technical reader

### 1. The question: two papers, one corpus

P1 frames a missing middle layer: existing approaches either reduce the classical framework to molecular pharmacology, bypassing syndrome differentiation, or stay at textual citation, where claims cannot be tested (P1 §1). It asks three questions: what algebraic and geometric structure the formula–syndrome pattern system has; how much information syndrome differentiation requires, and of what types; and whether "insight" (wu) can be captured by a dynamical model (P1 §1). Answering them requires neither accepting nor rejecting the tradition's clinical validity, only a measurable rendering of the text (P1 §1).

P3 asks about interrogation itself: two formal problems remain unsolved — query selection (what to ask next) and the stopping criterion (when one may judge) (P3 §1). The Ten Questions Song and clause 101 of the *Shanghan Lun* both imply that efficient protocols exist, but neither has been formalized. P3 models interrogation as sequential Bayesian hypothesis testing, with negative answers treated as information on the same footing as positive answers (P3 §1, §2.3). Clause 101 — "but see one syndrome pattern and it is sufficient; it is not necessary that all be present" — is a motivational analogy, not a philological conclusion (P1 abstract, §5; P3 abstract).

### 2. The formal corpus in plain words

The two papers share one corpus (P1 §3.1; P3 §2.1). It comprises 78 formulas (Song edition, conventional numbering), 209 symptoms, 74 herbs, 18 formula families (Guizhi family 11, Mahuang family 7, Xiexin family 7, Chaihu family 5, Sini family 6, others), and time-layer annotations for 54 formulas (20 types) (P1 §3.1). Primary and occasional symptoms are separate columns; the "or…" clauses are occasional symptoms, matching clause 101's "not necessary that all be present."

Verification used an independently digitized Song edition (398 clauses) as arbiter (P1 §3.1). Clause citation accuracy was 100% (78/78, including one edition-dependent clause segmentation automatically identified) and composition agreement was 100% (78/78, at the herb level, with edition-variant tolerance rules). Coverage by the Guilin ancient edition is 91%. Symptom columns are a formula–pattern-school synthesis, not clause-by-clause verbatim (soft hit rate 50%, by design — not an error metric). A two-round expert double-annotation protocol has κ to be reported (P1 §3.1); P3 states the κ pilot is preregistered but incomplete, so those results are exploratory until κ is reported (P3 §2.1).

Formal objects are two formal contexts — formulas × symptoms and formulas × herbs — with concept lattices enumerated by the CbO algorithm (P1 §3.2). The emission model assigns a probability of "yes": p₁ = 0.9 for a primary symptom, p_or = 0.5 for an occasional symptom, p₀ = 0.05 for an irrelevant feature, and 0.8 or 0.15 for time-layer features (P1 §3.2; P3 §2.2). This is a specified model, not a claim about how diseases behave.

Under the greedy policy, the model asks the measured feature with maximal expected information gain from a uniform prior over the 78 formulas; each feature is asked at most once; it stops when the posterior reaches 0.9 on any formula or after 40 questions, and predicts the argmax posterior (P1 §3.2). P3 compares *greedy* (both polarities), *greedy_yes_only* (negatives never update the posterior), *random*, and *common* (ordered by prevalence), stopping at posterior ≥ 0.9 or when no positive-gain feature remains (P3 §2.2). P1's three layers answer its three questions: formal concept analysis (structure), sequential Bayesian querying (information), and Markov chains and Hopfield attractors (dynamics) (P1 §3.2).

### 3. The structure of the formula–syndrome system (P1)

#### The concept lattice and family structure (P1 §4.1)

The full formal context of 78 formulas × 74 herbs yields 276 concepts with 689 covering relations (P1 §4.1). The min_support = 3 display filter retains 166 concepts (|extent| ≥ 3), and the induced covering graph has 383 edges. The symptom context has 47 concepts with |extent| ≥ 2; the most common lattice-top attributes are fever (16 formulas), diarrhea (10), and sweating (8). Of the 18 formula families, only 2 are symptom-layer concepts, while 5 are herb-layer concepts. Spectral clustering on the Jaccard graph gives an adjusted Rand index (ARI) of 0.40 for herbs, 0.06 for symptoms, and 0.30 combined. Bounded to the 78-formula didactic simulation skeleton, herb composition carries more family-identity signal than symptom language. A negative result is reported: yin–yang is not the dominant spectral axis of the formula–symptom graph (Fiedler AUC 0.53).

#### The diagnostic cascade (P1 §4.2)

Pairs are ordered (P1 §4.2). Unidentifiable pairs number 10 with symptoms only; adding the time layer reduces this to 6 (resolving 4, e.g. Mahuang Fuzi Xixin/Mahuang Fuzi Gancao decoctions via disease course and Gancao/Jiegeng, Jiegeng/Zhufu via treatment sequence); adding the herb layer reduces it to 3 (resolving 3, e.g. Gancao/Zhufu at the herb layer and the cross-family Mahuang Lianqiao Chibidou/Zhizi Baopi pair). The residual 3 are all of the "base formula ⊆ augmented formula" additive direction: Gancao Tang ⊆ Jiegeng Tang; Huangqin Tang ⊆ Huangqin Tang plus Banxia; Danggui Sini Tang ⊆ Danggui Sini Tang plus Wuzhuyu. Residual pairs can be separated only by negative evidence or therapeutic response; their incremental information gain is not separately quantified. The source text states the confirmation protocol: clause 311, "if not recovered, give Jiegeng Tang"; clause 172, "if there is vomiting, add Banxia"; clause 352, "long-standing cold within." Annotation-perturbation sensitivity (v106, 2026-11-09) is exploratory pending κ: at 5% unchanged (10/6/3); at 10% symptom and time layers unchanged and residual falls to 1.8; at 15% mild degradation (9.6/5.8/1.5).

#### Complete separability and information bounds (P1 §4.4)

Proposition 1 is that the minimal discriminative subset is a set cover, with the Chvátal greedy bound; Proposition 2 is that a formula set is separable if and only if its emission vectors are pairwise distinct (P1 §4.4). The 78 emission vectors are pairwise distinct within the specified corpus and model; P1 cautions that this does not establish identifiability of the clinical system, and that model-internal separability and protocol-level separability are distinct claims because residual pairs require information outside the protocol (negative evidence / therapeutic response). The heuristic cost comparison is 6.3 questions for the noiseless log₂78 reference, 14.1 for a Fano-inspired heuristic lower-bound estimate (log₂78 / maxⱼ Iⱼ = 6.32/0.447), and 20.3 for the verified v102 n=200 headline cost. The 14.1 value is heuristic, not a proven sequential lower bound, and no proposition-level guarantee is claimed; the distinct 300-patient run is secondary for cost (20.4 questions). An interpretive observation, not a proof, is that the top five features by single-question information (fever 0.447, diarrhea 0.331, sweating 0.278, post-purgation 0.217 [a time-layer feature], urinary difficulty 0.209) overlap the first four questions of Chen Xiuyuan's Ten Questions Song.

#### The dynamics of insight (P1 §4.5)

P1 models "insight" (wu) — from partial evidence to holistic judgment — with explicit caveats (P1 §4.5). With a modern Hopfield attractor network, the insight curve rises from 0.61 to 0.92 and insight time decreases monotonically with available information, from 6.3 to 4.2 iterations. A phase transition is not observed at the present seed scale; P1 lists it as a hypothesis awaiting expert blind testing. The transmission Markov chain has spectral gap 0.5; Yangming is nearly absorbing, and the three yin channels have no direct transition into Yangming in the observed sparse transition matrix (P = 0; multistep reachability is not tested, and this is a property of the matrix, not a substantive disease claim). 

### 4. Active questioning and the value of "no" (P3)

The central comparison pairs the two greedy strategies on the same simulated patients (common random numbers), reporting the paired difference with bootstrap CI (P3 §2.3, §3.1). With n = 300 simulated patients, updating on both "yes" and "no" reached accuracy 0.83 (MC SE 0.022) in 20.4 questions; positive-only reached 0.48 (MC SE 0.029) in 29.7 questions; random reached 0.25 in 39.6 questions and prevalence-ordered "common" 0.50 in 38.8 questions (P3 §3.1, Table 1). The mean per-patient paired difference is 0.35, bootstrap 95% CI [0.29, 0.41] (2,000 resamples, resampling unit = simulated patient), with McNemar p < 1e-9 in all four sensitivity configurations. Positive-only asks more questions, but negative answers never enter its posterior, so competing formulas cannot be excluded; P3's summary is that completeness of interrogation, not the number of symptoms asked, is the first determinant of differentiation accuracy. The "watershed" is this paired accuracy gap between the two greedy policies. Across four emission-parameter configurations (200 simulated patients each, frozen seed 0), gaps were 0.370, 0.350, 0.315, and 0.235 — between +0.235 and +0.370 — with exact McNemar p < 1e-9 in all four (P3 Table 1b). All of this is exploratory pending annotation κ (P3 abstract, §3.1, §5).

For information cost (P3 §3.2), the noiseless lower bound is 6.3 questions (continuous relaxation of log₂78 ≈ 6.29; integer bound ⌈6.29⌉ = 7) and a noisy Fano-type heuristic lower bound gives 14.1; the measured greedy cost is 20.4.

**Efficiency.** Efficiency is 69% relative to the noisy heuristic (14.1/20.4, a heuristic ratio, not a strict bound) and 31% relative to the noiseless bound (6.3/20.4)

**Terminology note.** Because the 78 emission vectors are pairwise distinct, all 78 formulas are identifiable within the model under the complete protocol; in-model identifiability (an algebraic property) and clinical identifiability (dependent on the real-world validity of the emission model) are distinct layers

The additive-direction pairs become partially separable with negative-evidence and time-layer queries, consistent with the "probing formula" (therapeutic response)

**Claim boundary.** A prespecified claim boundary applies: the watershed is a mechanistic property of "row heterogeneity × bidirectional updating" — the information value of negative evidence — not evidence of structural specificity of the classical-formula correspondence (P3 §2.4, §3.1c)

The zero-model battery cannot attribute the watershed to the correspondence structure; this is non-attribution, not independence.

The structural-layer claims are carried by P1's minimal discriminative subset, cascade, and text-arbitration claim chain, not by the watershed gap.

#### Stress tests

**Out-of-source hardening (P3 §3.1b).** To answer the inverse-crime objection — generation and inference sharing assumptions — P3 regenerates patients under mismatched parameters (n = 300). Absolute accuracy declines under misspecification, but the watershed stays positive with CIs excluding 0: a mismatched generator (p₁, p_or, p₀, p_time_yes, p_time_no) = (0.75, 0.40, 0.15, 0.70, 0.25) gave +0.25 [0.19, 0.30]; a heterogeneous baseline p₀ ~ U(0.02, 0.3) gave +0.40 [0.34, 0.46]; a Zipf(1.2) skewed prior gave +0.65 [0.60, 0.71]. Under stopping thresholds 0.7/0.8/0.9/0.95, full accuracy was 0.763/0.807/0.830/0.833, so the conclusion is insensitive to the threshold.

**Zero-model calibration (P3 §2.4, §3.1c).** A four-world battery (each world: 150 patients × 100 permutations, frozen seed) tests whether the mechanism alone manufactures a gap. With row heterogeneity destroyed (homogeneous placebo), Δ = 0.000 (SD 0); degree-preserving bipartite rewiring gave Δ = 0.314 [0.233, 0.417]; within-column symptom permutation gave Δ = 0.320 [0.227, 0.394]. The observed 0.35 is statistically indistinguishable from the destructive nulls, so the battery establishes non-attribution, not independence. P1 reports the same comparison descriptively (observed n=1 versus n=100 permutations) with q025/q975 as descriptive quantiles only and no formal test performed (P1 §4.6).

**Stratification by the Six Channels (P3 §3.1d).** Formulas were stratified by Six Channels (liu jing) attribution and re-run with 200 simulated patients per stratum; the six strata cover the 50 formulas with single-channel attribution, while the remaining 28 contribute only to the full-set row. The watershed is positive in every stratum and all six stratum-level 95% CIs exclude 0; it is largest among the six strata in Shaoyin (Δ 0.265, 95% CI [0.205, 0.33]; full-set Δ 0.365), the largest stratum with 17 formulas. P3 calls this an observational finding, not a causal account, and notes that within-stratum formula counts (3–17) are small.

### 5. Where the data agrees with tradition, and where it does not (P3 §3.3)

By single-question information, the top five features are fever 0.447, diarrhea 0.331, sweating 0.278, post-purgation 0.217 (a time-layer feature), and urinary difficulty 0.209. The Ten Questions Song — "first ask of cold and heat, second ask of sweat, third ask of head and body, fourth ask of stool and urine" — originated in Zhang Jiebin's *Jingyue Quanshu* and reached its widely transmitted form via Chen Xiuyuan's *Yixue Shizaiyi* (Wenzheng shi, the "Wen Zheng" verse; completed c. 1808, earliest extant printing 1831) (P3 §3.3). P1 records the same overlap as an observation, not a proof (P1 §4.4).

The mapping is partial. Fever matches "first ask of cold and heat"; sweating matches "second ask of sweat"; diarrhea and urinary difficulty match "fourth ask of stool and urine": three of the first four questions. "Third ask of head and body" has no top-five counterpart — head-and-body symptoms do not enter the top five — and "post-purgation" belongs to the time layer, not the song. Excluding the time layer, the top five becomes fever/diarrhea/sweating/urinary difficulty/aversion to cold, and the mapping to the three matching questions is unchanged; the agreement does not depend on time-layer contamination. The song's 10 questions fall between the noiseless (6.3) and noisy (14.1) lower bounds — an interpretive observation, not a proof. Where the data does not agree with a traditional axis: P1 reports that yin–yang is not the dominant spectral axis (Fiedler AUC 0.53), and that only 2 of the 18 formula families are symptom-layer concepts (P1 §4.1).

### 6. What this does and does not let a student conclude

Both papers state limits explicitly. For P1 (P1 §6), the corpus is a 78-formula didactic skeleton; extension to clause-level syndrome-pattern annotation of all 398 clauses and 113 formulas is in progress under a fixed double-annotation + κ protocol. Emission-parameter sensitivity covers four configurations, but final calibration should come from clinical interrogation data. No expert human data (insight curves, interrogation sequences) exist yet. Markov transmission weights equal the count of citable clauses, so the three-yin sparseness is an artifact of sparse data. The occasional-symptom column contains a small number of time-semantic entries (merging rules in the code repository). P1 positions the work as basic research, not replacement of physicians: it does not establish consistency or objectivity of the entire classical system, nor clinical diagnostic accuracy (P1 §5).

For P3 (P3 §5), emission parameters are not clinically calibrated; four-configuration sensitivity and mismatch scenarios cover directional robustness only. Annotation consistency (κ) for the primary/occasional-symptom division is missing — the protocol is preregistered and fixed, the κ pilot pending; until κ is reported, core results are exploratory. Validation against recorded clinical interrogations has not been performed. Time-layer contamination is disclosed, and the time-layer-excluded top-five control added. The claim boundary was fixed before analysis: a mechanistic property, not evidence of structural specificity. A separate real-world question–answer corpus of 84,339 pairs appears in P3 §3.4; here it is instrumentation and benchmark material, not the subject, and its provenance, licensing, and screening await verification — the source file carries no provenance or license fields, so reuse rights cannot yet be asserted. The corpus is a first-release set of 78 of 113 formulas; a two-classic 264-formula registry is established (P3 §5).

The takeaway is narrower than a clinical claim. On a formal, text-verified corpus, negative answers are information: a protocol that records them and updates its beliefs performs better in the specified model than one that discards them; the structural analyses describe how formula–syndrome patterns are organized under a stated encoding. P1 stresses that "negative evidence matters" is not new as clinical intuition; what is new is quantifying it within a formal framework with a recomputable robustness boundary (P1 §5). Its clause 101 reading is an algorithm-level reading consistent with the original text — a motivational analogy, not a philological conclusion. This is research on a classical text. It is not medical advice, and nothing here shows that any formula or substance works.


---

# Recap  What each chapter showed

*One short summary per chapter. Read this page to review, or to decide which chapter to return to.*

#### Chapter 1 — What is food–medicine homology?

China keeps an official list of substances that may be sold and used both as food and as medicine.
It has 102 entries, added in three batches (2002, 2019, 2023). Being on the list is a regulatory
decision. It says nothing about how much recorded clinical experience stands behind a substance.
A comparison with US rules found that 86 of the 102 also have a US food-use pathway, but the two
systems do not determine each other.

**The one thing to remember:** listed is not the same as evidenced. Testing whether it is requires
counting.

#### Guide — How to read the numbers

Defines the terms used in Chapters 1 to 5 and the plain-words part of Chapter 6: support,
co-occurrence, baseline, lift, registry pair, and the uncertainty terms. It holds no results beyond
one worked figure.

**The one thing to remember:** ask whether a sentence describes this corpus or claims something
general. The corpus can support the first kind only.

#### Chapter 2 — How evidence gets graded

A substance's **support** is the number of distinct cases naming it. A **registry pair** is a
substance–symptom association with at least 3 cases together and a lift of at least 3. The rule:
A = 30 or more cases and 3 or more pairs; B = 10 or more cases without meeting both; C = 1–9
cases; D = none. Of the 102 substances, 21 are A, 51 B, 17 C and 13 D.

The checks matter as much as the result. The list of pairs would be expected to contain chance
entries equal to 36–46 percent of its length, against a target of 10 percent: the study reports
this check as failed. The line between A and B depends on the chosen cut-off (the A count ranges
from 16 to 28 across the cut-offs scanned). Eight substances changed grade in more than half of
the re-samples. An independent re-implementation reproduced all 102 support counts exactly.

**The one thing to remember:** the grades are reproducible, conditional on a stated rule, and
carry quantified uncertainty. They describe the written record and make no therapeutic claim.

#### Chapter 3 — How to read a substance ID card

Reads one card, dried ginger, field by field: identity, tier, support (177), aliases, four symptom
pairs with lift and count, associated formulas and patterns, and provenance.

**The one thing to remember:** read a grade together with its numbers. Always read lift with the
count of cases behind it.

#### Chapter 4 — Classical cases

Each case record has six columns: book, symptoms, pulse, pattern, formula, herbs. Only 965 of the
4,259 have all six filled. Three real records are shown in Chinese with draft translations. The
rows were extracted by machine; in the audit 82 percent of cases were free of extraction error.

**The one thing to remember:** the records hold what was prescribed, not the dose and not the
outcome.

#### Chapter 5 — The larger corpus

A second corpus holds 597 books and 619,440 **statements**: lines of text saying what a formula or
herb is used for. It is counted in a different unit from cases, extracted by machine and not
verified item by item. It will allow wider tests, but it has the same limits: period and regional
weighting, a vocabulary gap (only 30 percent of the corpus's 1,429 distinct symptom words map to the 208-term
list), no doses and no outcomes.

**The one thing to remember:** counts in one unit are not counts in the other. Zero records are a
fact about the corpus, not about the substance.

#### Chapter 6 — Reading the classics with data

Two studies turned the *Shanghan Lun* into something countable: 78 formulas, 209 symptoms and
74 herbs. Formulas group much more clearly by their ingredients than by their symptoms. When a questioning
procedure counted "no" answers as information, it identified the right formula in 0.83 of
simulated cases, against 0.48 when it used "yes" answers only. A deliberate test could not attribute that gap to the text's real correspondences (non-attribution,
not proof of independence).

**The one thing to remember:** the patients are simulated, several results await an agreement
check, and nothing here shows that a formula works. It shows that a classical text can be made
measurable, including where the data does not agree with tradition.

#### Reference catalogue — The 102 substances

One card per substance, grouped A, B, C, D, with an alphabetical index. The tier is a band
describing the written record, not a ranking of value.

#### Appendix A — Data, licences, citation

The public data files, their fields, the licences, and how to cite the volume and its sources.

#### Appendix B — A benchmark for AI models

An instrument for testing AI models on this domain. It is not part of the subject.

#### The whole book in five sentences

1. A government list of 102 substances admits them for food use. It does not say how much recorded
   experience stands behind them.
2. A study counted how often each one appears in 4,259 old case records and graded them A to D.
3. The grades describe the written record. They make no claim about effect, dose or safety.
4. The study states its own weaknesses in numbers, including checks that failed.
5. Chinese medicine's records can therefore be counted, graded, checked and criticised. Whether
   any of it works is a question these records cannot answer.


---

# Word list  Words used in this book, and questions readers ask

### Part 1 — Words

Each entry gives the plain meaning first, then the common mistake. The guide "How to read the
numbers" gives fuller definitions of the statistical terms; this list covers the words of the
subject as well.

#### The subject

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

#### The grades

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

#### How sure the numbers are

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

#### Regulation

- **GRAS** — "Generally Recognized as Safe", a US food status.
- **DSHEA** — the US law under which dietary supplements are regulated.
- **BOTH / FMH-only** — in the comparison with US rules: BOTH means a substance also has a US
  food-use pathway; FMH-only means it is on the Chinese list without one in that mapping.
- **preprint** — a paper posted openly before journal peer review. The five papers cited most in this
  book are preprints by the same group as this volume.

#### Markers in the text

- ⚠ — an English name awaiting confirmation.
- \* — a proposed translation with no published source.
- **Draft translation** — machine-rendered text, not checked by an expert.

### Part 2 — Questions readers ask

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

#### Used only in Chapter 6, Part 2 (skippable)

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


---

# Open items  Corrections, versions and known open items

This book's whole case is that its claims can be checked. A reader who starts checking will find the
things listed on this page. They are listed here so that finding them is not a
discovery but a confirmation.

### How to report an error

Write to **feedback@nfsic.org**, or open an issue at the repository of the series:
`github.com/NFSIC/tcm-research-handbook`. Give the edition you are reading and the passage.
Wrong English names, mistranslated symptoms and numbers that do not match the data file are
exactly the reports that are wanted.

This address is for corrections to the book and its data only. It does not answer questions about
what to take or avoid, and it cannot give medical advice. Please do not send personal medical
information.

### Versions

This text is a **draft for review**, compiled on 2026-12-17. Every grade in it can be recomputed
from released scripts and seeds (Chapter 2). The source documents and their identifiers are listed
under "Sources and citations" and in Appendix A. Volume 1 itself does not yet have a DOI.

### Known open items

Counts on this page are as of 2026-12-17.

#### Translations not yet reviewed by an expert

| Item | Where | Status |
|---|---|---|
| 7 English substance names | Reference catalogue, marked ⚠ | Awaiting confirmation |
| 11 proposed symptom translations | Symptom gloss at the start of the Reference catalogue, marked * | No published source; awaiting sign-off |
| The three sample case records | Chapter 4 | Machine drafts; the Chinese row is the record of reference |
| One real case record | Walkthrough, Step 6 | Draft translation by the editors |
| Formula names, patterns, aliases and short "basis" sentences | Reference catalogue | Machine-rendered; about 120 strings were translated late and are marked "English draft" |
| The patient, carer and health-professional pages | Front matter | Not yet read by a clinician |

#### Registry data that need cleaning upstream

- **The "top formulas" field is noisy.** Many of its entries are not formulas: they are herb
  lists without separators, treatment principles, dose instructions, or a placeholder. About 20
  strings in the catalogue are marked as possibly garbled or truncated.
- **The "basis" sentences are machine-extracted rationale.** The chapters call them that. Whether they are quotations from the case books or text generated by the extraction model is not stated. Until it is, read them as stored data, not as findings.
- **Some aliases appear under more than one substance** (for example the same name under two
  cards). Which count, if either, is affected has not been determined.
- **Cards do not show each substance's grade-stability result.** Chapter 2 gives the aggregate.
- **Sample cases 2 and 3 in Chapter 4 carry a number (书396, 书399) instead of a book title**, so
  they cannot yet be traced to a named text.

#### Figures that do not yet agree with each other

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

The chapters name three different sets of *Shanghan Lun* formulas (the teaching set, the baseline
registry, and all formulas of the text), but never explain in one place how the sets relate.

#### A calculation a checking reader cannot yet complete

On the dried-ginger card, vomiting has lift 8.37 with n 19 against a support of 177. That implies
a reference rate of about 1.28%. The reference set has 101 formulas, and 1.28% of 101 is not a
whole number. The cause has not been determined: an unstated weighting, a different count behind the card's n,
or an error in one of the values are all possible. The reference table is needed to settle it.

#### Stated limits of the project itself

- The analysis plan was locked internally but has **no independent timestamp** (Chapter 2).
- B8's per-substance judgment-basis table (Supplementary Table S1) was still being completed when
  B8 was posted (Chapter 1).
- Several results in Chapter 6 await a check of how consistently two annotators label the
  symptoms (Chapter 6).
- The source does not state a licence for the per-preprint evidence bundles (Appendix A).
- A separate 84,339-pair question–answer corpus is cited in Chapter 6; its provenance, licensing and
  screening await verification.
- Part of the benchmark's truth rests on the 28-book corpus, which expansion could shift (Appendix B).


---

# Reference  The 102 substances

### What this chapter does and does not do

- Educational description of a research corpus only. This chapter contains **no clinical or medical
  advice and no treatment recommendations**.
- The data are **provisional**; corpus statements are **not hand-verified**.
- Monographs are compiled strictly from `data/substances.json`; Chinese field values are reproduced
  verbatim from the registry, and no external claims are added.
### How to read a monograph

Each monograph gives the English common name, pinyin, and Chinese headword (`item_zh`), followed by
the evidence tier and descriptor, `support_n`, recorded aliases, top symptom pairs (`symptom_zh`,
`lift`, `n`, and optional `formula_zh` / `basis_zh`), top formulas, top patterns, and any recorded
caution or note string. Symptom pairs and rationale sentences are machine-extracted corpus
statements, **not hand-verified**; they are listed for study of the corpus, not as advice. In particular, an English sentence saying that a substance "is used to treat" a symptom is a rendering of a registry string. It is not a statement of this book and must not be read as advice that the substance treats anything.

**Looking for a particular substance?** The monographs run in evidence-tier order, which is not
an order a reader can guess. Use the alphabetical index of English names at the end of this
chapter; it gives each substance's pinyin, Chinese name and card label.

- **At most four symptom pairs per substance.** The ID-card registry stores the top four pairs at
  most, so a card cannot show how many pairs a substance has in total. Where preprint B2 lists
  more (for example five for kudzu root, 葛根, in its Table 2), the card shows only four.
- **Stability is not shown on the cards.** Chapter 2 reports that, in the bootstrap, 8 substances
  have grade-flip probability >0.5 and 31 >0.3. The cards do not carry each substance's own
  stability result, so a reader cannot tell from a card whether its grade is one of the unstable
  ones. Do not infer either way from the card alone.
- **Formula names, patterns, aliases, cautions, notes and the short "basis" sentences are
  machine-drafted renderings.** Each is shown as stored (Chinese) followed by a pinyin and an
  English draft from a free-tier model; none has been reviewed by an expert. Caution strings
  are translated literally and marked ⚠. "Basis" sentences are quoted registry statements
  about historical use, reproduced as data; they are not advice. Where the registry stored an
  ingredient list or a fragment instead of a formula name, the string is reproduced as recorded.
- **Two Chinese scripts appear.** Headwords and most fields are in simplified characters; the
  registry's own descriptors and the symptom terms are in traditional characters. Both are kept
  as stored.

### Symptom gloss

Symptom terms are stored in the registry in Chinese. The table gives an English gloss for the
symptom terms; the same gloss is shown in parentheses after each term.

| Term (as stored) | English gloss | Used in N entries | Source |
|---|---|---|---|
| 嘔吐 | vomiting | 23 | preprint B2 (published) |
| 腹痛 | abdominal pain | 22 | preprint B2 (published) |
| 頭痛 | headache | 22 | preprint B2 (published) |
| 不欲飲食 | poor appetite | 13 | preprint B2 (published) |
| 心悸 | palpitations | 10 | proposed \* (awaiting expert sign-off) |
| 口燥渴 | dry-mouth-thirst | 10 | preprint B2 (published) |
| 不得臥 | cannot lie down to sleep | 6 | proposed \* (awaiting expert sign-off) |
| 頭眩 | dizziness or vertigo | 5 | proposed \* (awaiting expert sign-off) |
| 煩躁 | irritability and restlessness | 4 | proposed \* (awaiting expert sign-off) |
| 心中煩 | inner vexation | 2 | proposed \* (awaiting expert sign-off) |
| 咽乾 | dry throat | 2 | proposed \* (awaiting expert sign-off) |
| 心下痞 | epigastric stuffiness | 2 | proposed \* (awaiting expert sign-off) |
| 四肢厥冷 | cold extremities | 1 | proposed \* (awaiting expert sign-off) |
| 便秘 | constipation | 1 | proposed \* (awaiting expert sign-off) |
| 脈微 | faint pulse | 1 | proposed \* (awaiting expert sign-off) |
| 咽痛 | sore throat | 1 | proposed \* (awaiting expert sign-off) |

\* Proposed translations: no published English rendering exists for these eleven terms. They are a
reading aid for this registry's vocabulary, not clinically validated terminology, and they may be
revised after expert review.

### Tier A — evidenced fingerprint (實證指紋) — 21 substances

#### A01. fresh ginger (生姜, shengjiang)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 190
- **Aliases (alias_names_zh):** 以干姜易生姜 (yi gan jiang yi sheng jiang); 煨生姜 (wei sheng jiang); 生姜 (sheng jiang); 老生姜 (lao sheng jiang); 连皮生姜 (lian pi sheng jiang); 鲜生姜 (xian sheng jiang)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.9, n 19; formula `桂枝汤` (gui zhi tang, "Cinnamon Twig Decoction"); basis: "桂枝汤中生姜可温中止呕，适用于腹痛症状。" — English (draft translation of the registry sentence, not advice): "In Gui Zhi Tang, Sheng Jiang can warm the middle and stop vomiting, and is suitable for symptoms of abdominal pain."
  - `嘔吐` (vomiting) — lift 3.69, n 9
  - `頭痛` (headache) — lift 3.08, n 15; formula `桂枝汤` (gui zhi tang, "Cinnamon Twig Decoction"); basis: "桂枝汤方中生姜温中止呕，散寒解表，头痛为外感风寒所致，生姜可解头痛" — English (draft translation of the registry sentence, not advice): "In the formula Gui Zhi Tang, Sheng Jiang warms the middle and stops vomiting, disperses cold and releases the exterior; headache is caused by externally contracted wind-cold; Sheng Jiang can relieve headache"
- **Top formulas (top_formulas_zh):** 小建中汤 (xiao jian zhong tang, "Minor Construct the Middle Decoction"); 小柴胡汤 (xiao chai hu tang, "Minor Bupleurum Decoction"); 桂枝汤 (gui zhi tang, "Cinnamon Twig Decoction"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction")
- **Top patterns (top_patterns_zh):** 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 证型 (zheng xing, "pattern type"); 痰饮内阻 (tan yin nei zu, "internal obstruction of phlegm-rheum"); 积痰郁滞于肺 (ji tan yu zhi yu fei, "accumulated phlegm stagnating in the lung")

#### A02. donkey-hide gelatin (阿胶, ejiao)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 178
- **Aliases (alias_names_zh):** 上清阿胶 (shang qing e jiao); 清阿胶 (qing e jiao); 炒阿胶 (chao e jiao); 生阿胶 (sheng e jiao); 盐水炒阿胶 (yan shui chao e jiao); 真二泉阿胶 (zhen er quan e jiao); 真阿胶 (zhen e jiao); 蛤粉拌炒真阿胶 (ge fen ban chao zhen e jiao); 蛤粉炒阿胶 (ge fen chao e jiao); 阿胶 (e jiao)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.94, n 18; formula `无`; basis: "阿胶在伤寒论中主要用于治疗血虚，如血虚发热、血虚腹痛等，与头痛症状无直接对应关系。" — English (draft translation of the registry sentence, not advice): "In the Shang Han Lun, E Jiao is mainly used to treat blood deficiency, such as blood-deficiency fever and blood-deficiency abdominal pain; it has no direct correspondence with symptoms of headache."
  - `嘔吐` (vomiting) — lift 3.07, n 7
  - `不得臥` (cannot lie down to sleep)* — lift 3.07, n 7; formula `无`; basis: "无" — English (draft translation of the registry sentence, not advice): "None"
- **Top formulas (top_formulas_zh):** 紫雪丹 (zi xue dan, "Purple Snow Elixir"); 小半夏汤 (xiao ban xia tang, "Minor Pinellia Decoction"); 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction"); 黄连阿胶汤 (huang lian e jiao tang, "Coptis and Donkey-Hide Gelatin Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肝风 (gan feng, "liver wind"); 肝郁脾虚 (gan yu pi xu, "liver stagnation and spleen deficiency"); 阴液亏耗，血不养筋，血虚生热，筋热则酸，络热则痛 (yin ye kui hao xue bu yang jin xue xu sheng re jin re ze suan luo re ze tong, "yin fluids depleted, blood failing to nourish the sinews, blood deficiency generating heat, sinew heat causing soreness, collateral heat causing pain")

#### A03. dried ginger (干姜, ganjiang)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 177
- **Aliases (alias_names_zh):** 干姜 (gan jiang); 泡淡生干姜 (pao dan sheng gan jiang); 淡干姜 (dan gan jiang); 炒干姜 (chao gan jiang); 炒淡干姜 (chao dan gan jiang); 炒黄干姜 (chao huang gan jiang); 炮干姜 (pao gan jiang); 生干姜 (sheng gan jiang); 生淡干姜 (sheng dan gan jiang); 蜜炙干姜 (mi zhi gan jiang)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 8.37, n 19; formula `理中丸` (li zhong wan, "Center-Regulating Pill"); basis: "理中丸中干姜能温中散寒，止呕止泻，用于治疗呕吐。" — English (draft translation of the registry sentence, not advice): "In Li Zhong Wan, Gan Jiang can warm the middle and disperse cold, stop vomiting and stop diarrhea, and is used to treat vomiting."
  - `腹痛` (abdominal pain) — lift 5.51, n 25; formula `四逆汤` (si ni tang, "Four Reversal Decoction"); basis: "四逆汤中干姜温中散寒，以治腹痛" — English (draft translation of the registry sentence, not advice): "In Si Ni Tang, Gan Jiang warms the middle and disperses cold, to treat abdominal pain"
  - `不得臥` (cannot lie down to sleep)* — lift 3.97, n 9; formula `干姜人参汤` (gan jiang ren shen tang, "Dried Ginger and Ginseng Decoction"); basis: "干姜味辛，性温，能温中止呕，散寒止痛，故可用于治疗不得卧。" — English (draft translation of the registry sentence, not advice): "Gan Jiang is pungent in flavor and warm in nature, can warm the middle and stop vomiting, disperse cold and stop pain; therefore it can be used to treat inability to lie down."
  - `不欲飲食` (poor appetite) — lift 3.08, n 7
- **Top formulas (top_formulas_zh):** 生姜泻心汤 (sheng jiang xie xin tang, "Fresh Ginger Heart-Draining Decoction"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 都气丸 (du qi wan, "Qi-Holding Pill"); 香砂枳术丸 (xiang sha zhi zhu wan, "Costusroot, Amomum, Immature Orange and Atractylodes Pill")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 痰饮内阻 (tan yin nei zu, "internal obstruction of phlegm-rheum"); 阳气欲尽，浊阴冲逆 (yang qi yu jin zhuo yin chong ni, "yang qi about to be exhausted, turbid yin rushing upward"); 肝胃同治 (gan wei tong zhi, "liver and stomach treated together")
- **Note (note_zh):** 2002 目錄「生薑（或乾薑）」之乾薑分列;炮薑/薑炭未併入 — English (draft translation, awaiting expert review): "In the 2002 base list, 'Sheng Jiang (or Gan Jiang)' lists Gan Jiang separately; Pao Jiang / Jiang Tan were not merged in"

#### A04. peach kernel (桃仁, taoren)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 168
- **Aliases (alias_names_zh):** 单桃仁 (dan tao ren); 杏桃仁 (xing tao ren); 桃仁 (tao ren); 炒桃仁 (chao tao ren); 熟桃仁 (shu tao ren); 生桃仁 (sheng tao ren); 研桃仁 (yan tao ren); 胡桃仁 (hu tao ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.71, n 16; formula `桃核承气汤` (tao he cheng qi tang, "Peach Kernel Purgative Decoction"); basis: "桃仁苦甘平，破血行瘀，腹痛因瘀血所致，桃仁可活血化瘀" — English (draft translation of the registry sentence, not advice): "Tao Ren is bitter, sweet and neutral, breaks blood and moves stasis; abdominal pain is due to blood stasis; Tao Ren can invigorate blood and transform stasis"
  - `不欲飲食` (poor appetite) — lift 3.25, n 7; formula `桃核承气汤` (tao he cheng qi tang, "Peach Kernel Purgative Decoction"); basis: "桃仁苦甘平，破血行瘀，不欲饮食因瘀血所致，桃仁可活血化瘀" — English (draft translation of the registry sentence, not advice): "Tao Ren is bitter, sweet and neutral, breaks blood and moves stasis; lack of desire to eat is due to blood stasis; Tao Ren can invigorate blood and transform stasis"
  - `嘔吐` (vomiting) — lift 3.25, n 7
- **Top formulas (top_formulas_zh):** 千金苇茎汤 (qian jin wei jing tang, "Reed Rhizome Decoction from the Thousand Golden [Prescriptions]"); 栀子豉汤 (zhi zi chi tang, "Gardenia and Fermented Soybean Decoction"); 真武汤 (zhen wu tang, "True Warrior Decoction"); 二陈汤加芩、连、白术、桃仁、郁李仁、泽泻 (er chen tang jia qin, lian, bai zhu, tao ren, yu li ren, ze xie, "Two Aged [Herbs] Decoction with scutellaria, coptis, atractylodes, peach kernel, Chinese dwarf cherry seed and alisma")
- **Top patterns (top_patterns_zh):** 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 肺痈 (fei yong, "lung abscess"); 证型 (zheng xing, "pattern type"); 瘀血 (yu xue, "blood stasis")
- **Caution (caution_zh):** 孕婦禁用(活血逐瘀 (English draft: "treatment principle recorded in the case: invigorating the blood and expelling blood stasis")) — ⚠ English (draft translation, awaiting expert review): "prohibited in pregnancy (invigorates blood and expels stasis)"

#### A05. cinnamon bark (肉桂, rougui)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 131
- **Aliases (alias_names_zh):** 上官桂 (shang guan gui); 上桂心 (shang gui xin); 上肉桂 (shang rou gui); 去皮浓肉桂 (qu pi nong rou gui); 官桂 (guan gui); 桂心 (gui xin); 肉桂 (rou gui); 肉桂心 (rou gui xin)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 6.85, n 23
  - `不欲飲食` (poor appetite) — lift 3.57, n 6
  - `不得臥` (cannot lie down to sleep)* — lift 3.57, n 6
  - `嘔吐` (vomiting) — lift 3.57, n 6
- **Top formulas (top_formulas_zh):** 真武汤 (zhen wu tang, "True Warrior Decoction"); 生鹿角; 川芎 当归 肉桂 生艾 小茴 茯苓 生香附 南山楂 益母膏丸 (English draft: "Sichuan lovage rhizome, Chinese angelica root, cinnamon bark, raw mugwort, fennel fruit, poria, raw cyperus rhizome, southern hawthorn fruit, motherwort extract pills"); 八味丸 (ba wei wan, "Eight-Ingredient Pill")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 气虚 (qi xu, "qi deficiency"); 虚寒 (xu han, "deficiency cold"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned")
- **Caution (caution_zh):** 孕婦慎用 (English draft: "registry caution string: caution advised in pregnancy") — ⚠ English (draft translation, awaiting expert review): "use with caution in pregnancy"

#### A06. Chinese flowering quince fruit (木瓜, mugua) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 109
- **Aliases (alias_names_zh):** 宣州木瓜 (xuan zhou mu gua); 宣木瓜 (xuan mu gua); 木瓜 (mu gua); 炒宣木瓜 (chao xuan mu gua); 炒木瓜 (chao mu gua); 陈木瓜 (chen mu gua)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 6.44, n 18
  - `心悸` (palpitations)* — lift 4.29, n 12
  - `不得臥` (cannot lie down to sleep)* — lift 4.29, n 6
  - `不欲飲食` (poor appetite) — lift 3.58, n 5
- **Top formulas (top_formulas_zh):** 方名或空 (fang ming huo kong, "formula name, or left blank": a column-heading fragment from the registry, not a formula); 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction"); 蚕矢汤 (can shi tang, "Silkworm Dung Decoction"); 人参 茯苓 木瓜 炒乌梅 赤石脂 余粮石 (English draft: "Ginseng, poria, Chinese quince, stir-fried smoked plum, red halloysite, limonite")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 少阴阳虚 (shao yin yang xu, "shaoyin yang deficiency"); 肝风胃虚 (gan feng wei xu, "liver wind and stomach deficiency"); 暑湿 (shu shi, "summer dampness")

#### A07. germinated barley (麦芽, maiya)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 103
- **Aliases (alias_names_zh):** 大麦芽 (da mai ya); 淮麦芽 (huai mai ya); 炒熟麦芽 (chao shu mai ya); 炒谷麦芽 (chao gu mai ya); 炒麦芽 (chao mai ya); 焦谷麦芽 (jiao gu mai ya); 焦麦芽 (jiao mai ya); 谷麦芽 (gu mai ya); 麦芽 (mai ya)
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 6.06, n 8
  - `腹痛` (abdominal pain) — lift 4.54, n 12
  - `嘔吐` (vomiting) — lift 3.79, n 5
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 桂七味丸 (gui qi wei wan, "Cinnamon Seven-Ingredient Pill; as recorded"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction"); 六味去萸加 豆皮 (liu wei qu yu jia dou pi, "Six-Ingredient [Pill] without cornus, with bean bark; as recorded")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 心肾不交 (xin shen bu jiao, "heart-kidney non-interaction"); 肝胃同治 (gan wei tong zhi, "liver and stomach treated together"); 督脉空虚 (du mai kong xu, "governing vessel emptiness")

#### A08. fragrant Solomon's seal rhizome (玉竹, yuzhu)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 88
- **Aliases (alias_names_zh):** 囫囵大葳蕤 (hu lun da wei rui); 壮玉竹 (zhuang yu zhu); 整玉竹 (zheng yu zhu); 桂枝汤加玉竹 (gui zhi tang jia yu zhu); 炒玉竹 (chao yu zhu); 炒香玉竹 (chao xiang yu zhu); 玉竹 (yu zhu); 生玉竹 (sheng yu zhu); 肥玉竹 (fei yu zhu); 葳蕤 (wei rui)
- **Top symptom pairs (top_symptom_pairs):**
  - `心悸` (palpitations)* — lift 5.76, n 13
  - `不欲飲食` (poor appetite) — lift 4.43, n 5
  - `心中煩` (inner vexation)* — lift 3.55, n 4
  - `咽乾` (dry throat)* — lift 3.55, n 4
- **Top formulas (top_formulas_zh):** 真武丸 (zhen wu wan, "True Warrior Pill"); 真武汤 (zhen wu tang, "True Warrior Decoction"); 方名或空 (fang ming huo kong, "formula name, or left blank": a column-heading fragment from the registry, not a formula); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 阴亏 (yin kui, "yin depletion"); 阴液亏耗，虚火上炎 (yin ye kui hao xu huo shang yan, "yin fluids depleted, deficient fire flaming upward"); 寒邪 (han xie, "cold pathogen")

#### A09. chrysanthemum flower (菊花, juhua)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 87
- **Aliases (alias_names_zh):** 干菊花 (gan ju hua); 杭菊花 (hang ju hua); 池菊花 (chi ju hua); 浙菊花 (zhe ju hua); 滁菊花 (chu ju hua); 炒菊花 (chao ju hua); 甘菊花 (gan ju hua); 白菊花 (bai ju hua); 茶菊花 (cha ju hua); 菊花 (ju hua)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 9.41, n 21
  - `頭眩` (dizziness or vertigo)* — lift 3.59, n 4
  - `嘔吐` (vomiting) — lift 3.59, n 4
- **Top formulas (top_formulas_zh):** 辛以散之，凉以清之 (English draft: "treatment principle recorded in the case: dispersing with acrid medicines and clearing with cooling medicines"); 辛凉解散，清泄厥少 (English draft: "treatment principle recorded in the case: releasing and dispersing with acrid, cooling medicines, and clearing and draining reverting yin and lesser yang") [possibly garbled or truncated in the registry]; 壮水柔肝，以熄风火 (English draft: "treatment principle recorded in the case: strengthening water and softening the liver to extinguish wind and fire"); 天麻 钩藤 菊花 橘红 半夏曲 茯苓 山栀 花粉 (English draft: "Gastrodia tuber, uncaria hooks, chrysanthemum flowers, red outer tangerine peel, pinellia leaven, poria, gardenia fruit, trichosanthes root")
- **Top patterns (top_patterns_zh):** 肝风 (gan feng, "liver wind"); 风邪客于阳明之经 (feng xie ke yu yang ming zhi jing, "wind pathogen lodging in the yangming meridian"); 阴分本亏，风邪化热 (yin fen ben kui feng xie hua re, "yin level originally deficient, wind pathogen transforming into heat"); 肝阳化火，上扰清空 (gan yang hua huo shang rao qing kong, "liver yang transforming into fire, harassing the upper clear region")
- **Note (note_zh):** 杭菊/甘菊/黃甘菊屬級合併 — English (draft translation, awaiting expert review): "Hang Ju / Gan Ju / Huang Gan Ju were merged at the genus level"

#### A10. kudzu root (葛根, gegen)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 85
- **Aliases (alias_names_zh):** 煨葛根 (wei ge gen); 粉葛根 (fen ge gen); 葛根 (ge gen)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 22.02, n 24; formula `葛根汤` (ge gen tang, "Kudzu Decoction"); basis: "葛根味甘辛平，主消渴，止呕吐，利小便，故能解肌发表，升津液而止口燥渴。" — English (draft translation of the registry sentence, not advice): "Ge Gen is sweet, pungent and neutral, mainly treats wasting-thirst, stops vomiting and promotes urination; therefore it can release the flesh and the exterior, raise fluids and stop dry mouth and thirst."
  - `嘔吐` (vomiting) — lift 7.34, n 8; formula `葛根汤` (ge gen tang, "Kudzu Decoction"); basis: "葛根甘辛，能解肌发表，升阳止泻，故用葛根以止吐。" — English (draft translation of the registry sentence, not advice): "Ge Gen is sweet and pungent, can release the flesh and the exterior, raise yang and stop diarrhea; therefore Ge Gen is used to stop vomiting."
  - `頭痛` (headache) — lift 5.51, n 12; formula `葛根汤` (ge gen tang, "Kudzu Decoction"); basis: "葛根汤中葛根解肌发表，以治头痛" — English (draft translation of the registry sentence, not advice): "In Ge Gen Tang, Ge Gen releases the flesh and the exterior, to treat headache"
  - `不欲飲食` (poor appetite) — lift 5.51, n 6; formula `葛根汤` (ge gen tang, "Kudzu Decoction"); basis: "葛根甘辛，能解肌发表，升阳止泻，故用葛根以治不欲饮食。" — English (draft translation of the registry sentence, not advice): "Ge Gen is sweet and pungent, can release the flesh and the exterior, raise yang and stop diarrhea; therefore Ge Gen is used to treat lack of desire to eat."
- **Top formulas (top_formulas_zh):** 小柴胡汤 (xiao chai hu tang, "Minor Bupleurum Decoction"); 端本丸 (duan ben wan, "Root-Rectifying Pill"); 辛以散之，凉以清之 (English draft: "treatment principle recorded in the case: dispersing with acrid medicines and clearing with cooling medicines"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction")
- **Top patterns (top_patterns_zh):** 三阳合病 (san yang he bing, "concurrent disease of the three yang"); 桂枝羚羊 (gui zhi ling yang, "cinnamon twig and antelope horn"); 风邪客于阳明之经 (feng xie ke yu yang ming zhi jing, "wind pathogen lodging in the yangming meridian"); 脾气弱，饮食不消 (pi qi ruo yin shi bu xiao, "spleen qi weak, food not digested")

#### A11. gastrodia rhizome (天麻, tianma)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 81
- **Aliases (alias_names_zh):** 天麻 (tian ma); 明天麻 (ming tian ma); 煨天麻 (wei tian ma); 煨明天麻 (wei ming tian ma)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 6.74, n 7
  - `頭眩` (dizziness or vertigo)* — lift 5.78, n 6
  - `頭痛` (headache) — lift 4.81, n 10
- **Top formulas (top_formulas_zh):** 柔肝潜阳， 和胃化痰 (English draft: "treatment principle recorded in the case: softening the liver and submerging yang, harmonizing the stomach and transforming phlegm"); 天麻 钩藤 菊花 橘红 半夏曲 茯苓 山栀 花粉 (English draft: "Gastrodia tuber, uncaria hooks, chrysanthemum flowers, red outer tangerine peel, pinellia leaven, poria, gardenia fruit, trichosanthes root"); 二陈加术白蒺藜钩藤天麻 (er chen jia zhu bai ji li gou teng tian ma, "Two Aged [Herbs] Decoction with atractylodes, tribulus, uncaria and gastrodia"); 明天麻 白蒺藜 桂枝木 半夏 橘红 茯苓 苡仁 炙草 (English draft: "Bright gastrodia tuber, tribulus fruit, cinnamon twig wood, pinellia tuber, red outer tangerine peel, poria, coix seeds, honey-prepared licorice root")
- **Top patterns (top_patterns_zh):** 阴虚风热 (yin xu feng re, "yin deficiency with wind-heat"); 风热之邪，干于上焦气分 (feng re zhi xie gan yu shang jiao qi fen, "wind-heat pathogen assailing the upper jiao qi level"); （肝肾虚内风动） (gan shen xu nei feng dong, "(liver and kidney deficiency with internal wind stirring)"); 痰火风在上 (tan huo feng zai shang, "phlegm, fire and wind in the upper part")

#### A12. patchouli herb (藿香, huoxiang) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 75
- **Aliases (alias_names_zh):** 广藿香 (guang huo xiang); 藿香 (huo xiang); 鲜藿香 (xian huo xiang)
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 7.28, n 7
  - `腹痛` (abdominal pain) — lift 5.2, n 10
  - `頭痛` (headache) — lift 5.2, n 10
  - `四肢厥冷` (cold extremities)* — lift 3.12, n 3
- **Top formulas (top_formulas_zh):** 藿香正气散 (huo xiang zheng qi san, "Patchouli Qi-Rectifying Powder"); 苦辛寒法 (English draft: "treatment principle recorded in the case: management with bitter, acrid, and cold medicines"); 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 人参 藿香 炒浓朴 木瓜 川连 茯苓 炒扁豆 泽泻 章 (English draft: "Ginseng, patchouli, stir-fried magnolia bark, Chinese quince, Sichuan coptis rhizome, poria, stir-fried hyacinth bean, alisma rhizome, 章 (truncated) (name truncated in the registry) (as stored; partly garbled)") [possibly garbled or truncated in the registry]
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 湿热 (shi re, "damp-heat"); 暑湿 (shu shi, "summer dampness"); 湿温 (shi wen, "damp-warmth")

#### A13. white hyacinth bean (白扁豆, baibiandou)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 74
- **Aliases (alias_names_zh):** 扁豆 (bian dou); 炒扁豆 (chao bian dou); 生扁豆 (sheng bian dou); 生白扁豆 (sheng bai bian dou); 白扁豆 (bai bian dou)
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 4.22, n 4
  - `嘔吐` (vomiting) — lift 4.22, n 4
  - `心中煩` (inner vexation)* — lift 3.16, n 3
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 方名或空 (fang ming huo kong, "formula name, or left blank": a column-heading fragment from the registry, not a formula); 人参 藿香 炒浓朴 木瓜 川连 茯苓 炒扁豆 泽泻 章 (English draft: "Ginseng, patchouli, stir-fried magnolia bark, Chinese quince, Sichuan coptis rhizome, poria, stir-fried hyacinth bean, alisma rhizome, 章 (truncated) (name truncated in the registry) (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 紫雪丹 (zi xue dan, "Purple Snow Elixir")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 疏补中焦 (shu bu zhong jiao, "soothe and supplement the middle jiao"); 三焦俱损 (san jiao ju sun, "damage to all three jiaos"); 暑厥 (shu jue, "summer collapse")

#### A14. fennel fruit (小茴香, xiaohuixiang)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 62
- **Aliases (alias_names_zh):** 大茴香 (da hui xiang); 小茴香 (xiao hui xiang); 炒小茴香 (chao xiao hui xiang); 炒焦小茴香 (chao jiao xiao hui xiang); 炒黑小茴香 (chao hei xiao hui xiang); 舶茴香 (bo hui xiang); 茴香 (hui xiang)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 6.29, n 5
  - `腹痛` (abdominal pain) — lift 4.4, n 7
  - `不得臥` (cannot lie down to sleep)* — lift 3.77, n 3
  - `心悸` (palpitations)* — lift 3.15, n 5
- **Top formulas (top_formulas_zh):** 真武丸 (zhen wu wan, "True Warrior Pill"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction"); 苦辛通法 (English draft: "treatment principle recorded in the case: unblocking with bitter and acrid medicines"); 和阳明兼驱浊阴法 (English draft: "treatment principle recorded in the case: harmonizing yang brightness while expelling turbid yin")
- **Top patterns (top_patterns_zh):** 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 证型 (zheng xing, "pattern type"); 疏补中焦 (shu bu zhong jiao, "soothe and supplement the middle jiao"); 冲脉袭受寒邪 (chong mai xi shou han xie, "chong meridian assailed by cold pathogen")
- **Note (note_zh):** 「茴香」7 案未細分者歸小茴香 — English (draft translation, awaiting expert review): "For 'Hui Xiang', the 7 cases not further differentiated are assigned to Xiao Hui Xiang"

#### A15. lotus seed (莲子, lianzi)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 62
- **Aliases (alias_names_zh):** 建莲子 (jian lian zi); 建莲肉 (jian lian rou); 新鲜粗莲子 (xin xian cu lian zi); 旱莲子 (han lian zi); 湘莲子 (xiang lian zi); 湘莲肉 (xiang lian rou); 石壳莲肉 (shi ke lian rou); 石莲子 (shi lian zi); 石莲肉 (shi lian rou); 莲子 (lian zi)
- **Top symptom pairs (top_symptom_pairs):**
  - `咽乾` (dry throat)* — lift 5.03, n 4
  - `腹痛` (abdominal pain) — lift 4.4, n 7
  - `不欲飲食` (poor appetite) — lift 3.77, n 3
  - `心悸` (palpitations)* — lift 3.15, n 5
- **Top formulas (top_formulas_zh):** 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction"); 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜 (English draft: "Ginseng, lotus seed flesh, honey-prepared licorice root, goji berries, flatstem astragalus seeds, Yunnan poria, left oyster shell, ophiopogon root, prepared schisandra fruit, stir-fried sour jujube seeds, sea cucumber, large dried mussels"); 方名或空 (fang ming huo kong, "formula name, or left blank": a column-heading fragment from the registry, not a formula); 鲜省头草 鲜莲子 茯神 大麦仁 川斛 炒知母 (English draft: "Fresh eupatorium herb (peilan, Eupatorium fortunei), fresh lotus seeds, poria with pine root, hulled barley, Sichuan dendrobium, stir-fried anemarrhena rhizome")
- **Top patterns (top_patterns_zh):** 疏补中焦 (shu bu zhong jiao, "soothe and supplement the middle jiao"); 证型 (zheng xing, "pattern type"); 三焦俱损 (san jiao ju sun, "damage to all three jiaos"); 湿热气虚下陷 (shi re qi xu xia xian, "damp-heat with qi deficiency and sinking")

#### A16. fermented soybean (淡豆豉, dandouchi)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 59
- **Aliases (alias_names_zh):** 淡豆豉 (dan dou chi); 炒豆豉 (chao dou chi); 豆豉 (dou chi); 香豆豉 (xiang dou chi)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 6.61, n 10
  - `煩躁` (irritability and restlessness)* — lift 6.61, n 5
  - `口燥渴` (dry-mouth-thirst) — lift 5.29, n 4
  - `心下痞` (epigastric stuffiness)* — lift 3.08, n 7
- **Top formulas (top_formulas_zh):** 化邪法; 苓桂术姜汤 (ling gui zhu jiang tang, "Poria, Cinnamon Twig, Atractylodes and Ginger Decoction"); 汗解化滞方 (han jie hua zhi fang, "Sweat-Releasing and Stagnation-Transforming Formula"); 疏达伏邪，化痰滞 (English draft: "treatment principle recorded in the case: dispersing and releasing the hidden pathogen and transforming phlegm stagnation")
- **Top patterns (top_patterns_zh):** 风伤卫 (feng shang wei, "wind damaging the defensive layer"); 寒邪兼湿 (han xie jian shi, "cold pathogen combined with dampness"); 风温 (feng wen, "wind-warmth"); 阳证阴脉 (yang zheng yin mai, "yang pattern with yin pulse")

#### A17. euryale seed (芡实, qianshi)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 54
- **Aliases (alias_names_zh):** 剪芡实 (jian qian shi); 杜芡实 (du qian shi); 芡实 (qian shi); 鲜芡实 (xian qian shi)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.61, n 5
  - `心悸` (palpitations)* — lift 3.61, n 5
  - `頭痛` (headache) — lift 3.61, n 5
- **Top formulas (top_formulas_zh):** 六味丸 (liu wei wan, "Six-Ingredient Pill"); 仿金实无声议治 (English draft: "treatment principle recorded in the case: treatment planning by analogy with the saying 'solid metal makes no sound'"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 当归桂枝汤去芍加茯苓 (dang gui gui zhi tang qu shao jia fu ling, "Angelica and Cinnamon Twig Decoction without peony, with poria")
- **Top patterns (top_patterns_zh):** 三焦俱损 (san jiao ju sun, "damage to all three jiaos"); 心肾不交 (xin shen bu jiao, "heart-kidney non-interaction"); 阴虚 (yin xu, "yin deficiency"); 阴虚阳动 (yin xu yang dong, "yin deficiency with yang stirring")

#### A18. smoked plum (乌梅, wumei)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 51
- **Aliases (alias_names_zh):** 乌梅 (wu mei); 炒乌梅 (chao wu mei); 炙乌梅 (zhi wu mei)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 7.65, n 5; formula `乌梅丸` (wu mei wan, "Mume Pill"); basis: "乌梅味酸，能安蛔，又能止吐，故用乌梅以止吐逆。" — English (draft translation of the registry sentence, not advice): "Wu Mei is sour in flavor, can quiet roundworms, and can also stop vomiting; therefore Wu Mei is used to stop vomiting and counterflow."
  - `口燥渴` (dry-mouth-thirst) — lift 6.12, n 4
  - `腹痛` (abdominal pain) — lift 5.35, n 7; formula `乌梅丸` (wu mei wan, "Mume Pill"); basis: "乌梅酸涩收敛，可安蛔止痛，适用于腹痛、呕吐等症状。" — English (draft translation of the registry sentence, not advice): "Wu Mei is sour and astringent, can quiet roundworms and stop pain, and is suitable for symptoms such as abdominal pain and vomiting."
  - `不欲飲食` (poor appetite) — lift 4.59, n 3
- **Top formulas (top_formulas_zh):** 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction"); 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 人参 茯苓 木瓜 炒乌梅 赤石脂 余粮石 (English draft: "Ginseng, poria, Chinese quince, stir-fried smoked plum, red halloysite, limonite"); 人参 川连 黄芩 藿香梗 广皮 生白芍 乌梅 (English draft: "Ginseng, Sichuan coptis rhizome, scutellaria root, patchouli stems, Guangdong tangerine peel, raw white peony root, smoked plum")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 三阴疟 (san yin nüe, "three-yin malaria"); 湿热气虚下陷 (shi re qi xu xia xian, "damp-heat with qi deficiency and sinking"); 气虚下陷 (qi xu xia xian, "qi deficiency with sinking")

#### A19. hemp seed (火麻仁, huomaren)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 50
- **Aliases (alias_names_zh):** 大麻仁 (da ma ren); 火麻仁 (huo ma ren); 麻仁 (ma ren); 麻子仁 (ma zi ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 6.24, n 8
  - `便秘` (constipation)* — lift 5.46, n 7
  - `嘔吐` (vomiting) — lift 4.68, n 3
- **Top formulas (top_formulas_zh):** 紫雪丹 (zi xue dan, "Purple Snow Elixir"); 鲜生地 麦冬 知母 竹叶心 火麻仁 银花 (English draft: "Fresh rehmannia root, ophiopogon root, anemarrhena rhizome, bamboo leaf hearts, hemp seeds, honeysuckle flowers"); 复脉法; 定风珠 (ding feng zhu, "Wind-Settling Pearl")
- **Top patterns (top_patterns_zh):** 邪少虚多 (xie shao xu duo, "pathogen scant, deficiency abundant"); 邪毒深居血分 (xie du shen ju xue fen, "pathogenic toxin deeply lodged in the blood level"); 厥阴头痛 (jue yin tou tong, "jue yin headache"); 肝风鸱张，阳盛并于上，阳火有余，小肠火腑，痰亦因之而降，会厌庶可得利，阳升阴络，机不灵，颊肿，客气，心体之虚，心用之强，间日举发，卯中乙木盛时，风木司天，木火相煽，咳嗽痰块，形貌怯弱，色白而嫩，脉亦不壮 (gan feng chi zhang yang sheng bing yu shang yang huo you yu xiao chang huo fu tan yi yin zhi er jiang hui yan shu ke de li yang sheng yin luo ji bu ling jia zhong ke qi xin ti zhi xu xin yong zhi qiang jian ri ju fa mao zhong yi mu sheng shi feng mu si tian mu huo xiang shan ke sou tan kuai xing mao qie ruo se bai er nen mai yi bu zhuang, "liver wind spreading fiercely, yang exuberance converging above, yang fire in excess, the small intestine as a fire fu, phlegm also descending because of this, the epiglottis perhaps may be relieved, yang rising in the yin collaterals, the mechanism not nimble, cheek swelling, guest qi, deficiency of the heart substance, strength of heart function, attacks every other day, at the mao hour when yi wood is flourishing, wind wood presiding over heaven, wood and fire fanning each other, coughing with phlegm clumps, a timid and weak appearance, a pale and tender complexion, the pulse also not robust")

#### A20. sharpleaf galangal fruit (益智仁, yizhiren) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 49
- **Aliases (alias_names_zh):** 煨益智仁 (wei yi zhi ren); 生益智仁 (sheng yi zhi ren); 益智仁 (yi zhi ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 6.37, n 8
  - `不得臥` (cannot lie down to sleep)* — lift 6.37, n 4
  - `心悸` (palpitations)* — lift 4.78, n 6
  - `嘔吐` (vomiting) — lift 4.78, n 3
- **Top formulas (top_formulas_zh):** 既济丹 (ji ji dan, "Already-Interchanging Elixir"); 通补脏腑之阳法 (English draft: "treatment principle recorded in the case: unblocking and supplementing the yang of the solid and hollow organs"); 黄土汤 (huang tu tang, "Yellow Earth Decoction"); 汤药
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 脾胃虚腑气不和 (pi wei xu fu qi bu he, "spleen and stomach deficiency with fu qi not harmonized"); 阳虚损症 (yang xu sun zheng, "yang-deficiency damage pattern"); 小肠寒湿 (xiao chang han shi, "small intestine cold-damp")

#### A21. clove (丁香, dingxiang)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 34
- **Aliases (alias_names_zh):** 丁香 (ding xiang); 公丁香 (gong ding xiang); 母丁香 (mu ding xiang)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 9.18, n 4
  - `腹痛` (abdominal pain) — lift 4.59, n 4
  - `脈微` (faint pulse)* — lift 3.44, n 3
- **Top formulas (top_formulas_zh):** 通补脏腑之阳法 (English draft: "treatment principle recorded in the case: unblocking and supplementing the yang of the solid and hollow organs"); 温络法; 桂苓五味甘草汤加胡桃肉 (gui ling wu wei gan cao tang jia hu tao rou, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction with Walnut"); 小半夏汤 (xiao ban xia tang, "Minor Pinellia Decoction")
- **Top patterns (top_patterns_zh):** 阳虚损症 (yang xu sun zheng, "yang-deficiency damage pattern"); 宜急温之，兼与行太阴之湿 (yi ji wen zhi jian yu xing tai yin zhi shi, "warm it urgently, and also dispel the dampness of taiyin"); 燥金感后，所伤者阳气 (zao jin gan hou suo shang zhe yang qi, "after contracting dry metal, what is harmed is the yang qi"); 金来克木，木受病，未有不克土者 (jin lai ke mu mu shou bing wei you bu ke tu zhe, "metal coming to overcome wood; when wood is diseased, there is none that does not overcome earth")

### Tier B — preliminary fingerprint (初步指紋) — 51 substances

#### B01. poria (茯苓, fuling)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 947
- **Aliases (alias_names_zh):** 云白茯苓 (yun bai fu ling); 云苓 (yun ling); 云茯苓 (yun fu ling); 土茯苓 (tu fu ling); 块茯苓 (kuai fu ling); 大茯苓 (da fu ling); 小建中汤去姜 (xiao jian zhong tang qu jiang, "Minor Center-Building Decoction without ginger").加茯苓 (xiao jian zhong tang qu jiang. jia fu ling); 带皮茯苓 (dai pi fu ling); 朱茯苓 (zhu fu ling); 浙茯苓 (zhe fu ling)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 3.62, n 44; formula `无`; basis: "茯苓在伤寒论中主要用于治疗太阳病，如太阳中风、太阳伤寒等，与呕吐症状无直接对应关系。" — English (draft translation of the registry sentence, not advice): "In the Shang Han Lun, Fu Ling is mainly used to treat Tai Yang disease, such as Tai Yang wind stroke and Tai Yang cold damage; it has no direct correspondence with symptoms of vomiting."
- **Top formulas (top_formulas_zh):** 小建中汤 (xiao jian zhong tang, "Minor Construct the Middle Decoction"); 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 真武汤 (zhen wu tang, "True Warrior Decoction"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 疏补中焦 (shu bu zhong jiao, "soothe and supplement the middle jiao"); 湿热 (shi re, "damp-heat")

#### B02. licorice root (甘草, gancao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 912
- **Aliases (alias_names_zh):** 不去节甘草 (bu qu jie gan cao); 土炒粉草 (tu chao fen cao); 大甘草 (da gan cao); 水炙黑小甘草 (shui zhi hei xiao gan cao); 清炙甘草 (qing zhi gan cao); 清炙草 (qing zhi cao); 炙甘草 (zhi gan cao); 炙草 (zhi cao); 炙黑甘草 (zhi hei gan cao); 甘草 (gan cao)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 3.25, n 38; formula `甘草汤` (gan cao tang, "Licorice Decoction"); basis: "甘草甘平，能生津止渴，适用于口燥渴等症。" — English (draft translation of the registry sentence, not advice): "Gan Cao is sweet and neutral, can generate fluids and stop thirst, and is suitable for conditions such as dry mouth and thirst."
- **Top formulas (top_formulas_zh):** 小建中汤 (xiao jian zhong tang, "Minor Construct the Middle Decoction"); 玉女煎 (yu nv jian, "Jade Maiden Decoction"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction"); 羚羊角散 (ling yang jiao san, "Antelope Horn Powder")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 肺痈 (fei yong, "lung abscess"); 风温 (feng wen, "wind-warmth")

#### B03. Chinese angelica root (当归, danggui)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 584
- **Aliases (alias_names_zh):** 全当归 (quan dang gui); 净归身 (jing gui shen); 土炒当归 (tu chao dang gui); 小茴香拌炒当归 (xiao hui xiang ban chao dang gui); 归身 (gui shen); 当归 (dang gui); 当归尾 (dang gui wei); 当归身 (dang gui shen); 炒全当归 (chao quan dang gui); 炒归身 (chao gui shen)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.87, n 58; formula `当归芍药散` (dang gui shao yao san, "Angelica and Peony Powder"); basis: "当归养血调经，腹痛为血虚所致" — English (draft translation of the registry sentence, not advice): "Dang Gui nourishes the blood and regulates menstruation; abdominal pain is caused by blood deficiency"
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 小续命汤加减 (xiao xu ming tang jia jian, "Minor Life-Prolonging Decoction, modified"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 乳岩 (ru yan, "breast rock"); 阳虚痰阻 (yang xu tan zu, "yang deficiency with phlegm obstruction")
- **Note (note_zh):** 2019 年公告新增;歸身/歸尾同基原併入 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement; Gui Shen / Gui Wei, being of the same botanical origin, were merged in"

#### B04. apricot kernel (杏仁, xingren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 503
- **Aliases (alias_names_zh):** 不去皮尖杏仁 (bu qu pi jian xing ren); 光杏仁 (guang xing ren); 叭哒杏仁 (ba da xing ren); 大杏仁 (da xing ren); 带皮杏仁 (dai pi xing ren); 扁杏仁 (bian xing ren); 杏仁 (xing ren); 泡白杏仁 (pao bai xing ren); 炒杏仁 (chao xing ren); 甜杏仁 (tian xing ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.41, n 44; formula `麻黄汤` (ma huang tang, "Ephedra Decoction"); basis: "杏仁与麻黄同用，杏仁可降气平喘，头痛因肺气不宣所致，杏仁主之。" — English (draft translation of the registry sentence, not advice): "Xing Ren is used together with Ma Huang; Xing Ren can descend qi and calm wheezing; headache is due to lung qi not being dispersed; Xing Ren is the principal for it."
- **Top formulas (top_formulas_zh):** 都气丸 (du qi wan, "Qi-Holding Pill"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 栀子豉汤 (zhi zi chi tang, "Gardenia and Fermented Soybean Decoction"); 未提及
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 风温 (feng wen, "wind-warmth"); 温邪 (wen xie, "warm pathogen"); 风温外袭肺卫 (feng wen wai xi fei wei, "wind-warmth externally attacking the lung defensive level")
- **Caution (caution_zh):** 嬰幼兒及苦杏仁苷敏感者遵醫囑 (English draft: "registry caution string: physician-directed administration specified for infants, young children, and those sensitive to amygdalin") — ⚠ English (draft translation, awaiting expert review): "follow medical advice in infants and young children and in those sensitive to amygdalin"

#### B05. tangerine peel (橘皮, jupi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 402
- **Aliases (alias_names_zh):** 上陈皮 (shang chen pi); 加陈皮 (jia chen pi); 参贝陈皮 (shen bei chen pi); 土炒陈皮 (tu chao chen pi); 带白陈皮 (dai bai chen pi); 广橘皮 (guang ju pi); 广陈皮 (guang chen pi); 梨汁制陈皮 (li zhi zhi chen pi); 橘皮 (ju pi); 炒陈皮 (chao chen pi)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 4.75, n 49
  - `嘔吐` (vomiting) — lift 4.27, n 22
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 黄土汤 (huang tu tang, "Yellow Earth Decoction"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction"); 清暑益气汤例而增减之，以人参二钱或三钱，白术、白芍、麦门冬、茯苓各一钱，生地、当归身各八分，黄柏、知母、陈皮、神曲各七分，甘草五分 (English draft: "prescription text with weights, as recorded: a modification of Clear Summerheat and Boost Qi Decoction; ginseng, 2 or 3 qian; white atractylodes rhizome, white peony root, ophiopogon root, and poria, 1 qian each; raw rehmannia root and Chinese angelica root body, 8 fen each; phellodendron bark, anemarrhena rhizome, aged tangerine peel, and medicated leaven, 7 fen each; licorice root, 5 fen")
- **Top patterns (top_patterns_zh):** 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 证型 (zheng xing, "pattern type"); 脾气弱，饮食不消 (pi qi ruo yin shi bu xiao, "spleen qi weak, food not digested"); 气虚 (qi xu, "qi deficiency")

#### B06. platycodon root (桔梗, jiegeng)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 352
- **Aliases (alias_names_zh):** 桔梗 (jie geng); 甜桔梗 (tian jie geng); 白桔梗 (bai jie geng); 苦桔梗 (ku jie geng); 草桔梗 (cao jie geng)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.66, n 33; formula `桔梗汤` (jie geng tang, "Platycodon Decoction"); basis: "桔梗汤中桔梗可宣肺利咽，治疗头痛" — English (draft translation of the registry sentence, not advice): "In Jie Geng Tang, Jie Geng can diffuse the lung and benefit the throat, treating headache"
  - `口燥渴` (dry-mouth-thirst) — lift 3.55, n 16; formula `桔梗汤` (jie geng tang, "Platycodon Decoction"); basis: "桔梗汤中桔梗开肺气，肺气开则津液上承，口燥渴自愈。" — English (draft translation of the registry sentence, not advice): "In Jie Geng Tang, Jie Geng opens the lung qi; when the lung qi is opened, fluids ascend, and dry mouth and thirst heal by themselves."
- **Top formulas (top_formulas_zh):** 代赈普济散 (dai zhen pu ji san, "Universal Relief Powder for Relief of the Poor"); 羚羊角散 (ling yang jiao san, "Antelope Horn Powder"); 千金苇茎汤 (qian jin wei jing tang, "Reed Rhizome Decoction from the Thousand Golden [Prescriptions]"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肺痈 (fei yong, "lung abscess"); 风温 (feng wen, "wind-warmth"); 少阳阳明之热毒 (shao yang yang ming zhi re du, "heat toxin of shaoyang and yangming")

#### B07. coix seed (薏苡仁, yiyiren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 333
- **Aliases (alias_names_zh):** 炒米仁 (chao mi ren); 炒苡仁 (chao yi ren); 焦苡仁 (jiao yi ren); 生熟米仁 (sheng shu mi ren); 生熟苡仁 (sheng shu yi ren); 生米仁 (sheng mi ren); 生苡仁 (sheng yi ren); 米仁 (mi ren); 苡仁 (yi ren); 苡米仁 (yi mi ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 3.05, n 13
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 千金苇茎汤 (qian jin wei jing tang, "Reed Rhizome Decoction from the Thousand Golden [Prescriptions]"); 未提及; 苦辛通法 (English draft: "treatment principle recorded in the case: unblocking with bitter and acrid medicines")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肺痈 (fei yong, "lung abscess"); 疏补中焦 (shu bu zhong jiao, "soothe and supplement the middle jiao"); 肺痿 (fei wei, "lung atrophy")
- **Caution (caution_zh):** 孕婦慎用 (English draft: "registry caution string: caution advised in pregnancy") — ⚠ English (draft translation, awaiting expert review): "use with caution in pregnancy"

#### B08. red tangerine peel (橘红, juhong) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 315
- **Aliases (alias_names_zh):** 广橘红 (guang ju hong); 橘红 (ju hong); 浓橘红 (nong ju hong); 炙橘红 (zhi ju hong); 盐水炒橘红 (yan shui chao ju hong); 盐水炙橘红 (yan shui zhi ju hong); 薄橘红 (bo ju hong); 蜜水炒橘红 (mi shui chao ju hong); 蜜炒橘红 (mi chao ju hong); 蜜炙橘红 (mi zhi ju hong)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 3.47, n 14
  - `心悸` (palpitations)* — lift 3.22, n 26
- **Top formulas (top_formulas_zh):** 都气丸 (du qi wan, "Qi-Holding Pill"); 真武汤 (zhen wu tang, "True Warrior Decoction"); 二诊方; 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 风邪犯肺 (feng xie fan fei, "wind pathogen attacking the lung"); 痰火 (tan huo, "phlegm fire"); 积痰郁滞于肺 (ji tan yu zhi yu fei, "accumulated phlegm stagnating in the lung")

#### B09. mulberry leaf (桑叶, sangye)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 276
- **Aliases (alias_names_zh):** 冬桑叶 (dong sang ye); 干桑叶 (gan sang ye); 桑叶 (sang ye); 水炙桑叶 (shui zhi sang ye); 炙桑叶 (zhi sang ye); 经霜桑叶 (jing shuang sang ye); 老桑叶 (lao sang ye); 蜜炙桑叶 (mi zhi sang ye); 霜桑叶 (shuang sang ye); 鲜桑叶 (xian sang ye)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 4.8, n 34
- **Top formulas (top_formulas_zh):** 羚羊角散 (ling yang jiao san, "Antelope Horn Powder"); 玉女煎 (yu nv jian, "Jade Maiden Decoction"); 代赈普济散 (dai zhen pu ji san, "Universal Relief Powder for Relief of the Poor"); 真武丸 (zhen wu wan, "True Warrior Pill")
- **Top patterns (top_patterns_zh):** 风温 (feng wen, "wind-warmth"); 证型 (zheng xing, "pattern type"); 风温外袭肺卫 (feng wen wai xi fei wei, "wind-warmth externally attacking the lung defensive level"); 风邪犯肺 (feng xie fan fei, "wind pathogen attacking the lung")

#### B10. oyster shell (牡蛎, muli)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 267
- **Aliases (alias_names_zh):** 六味汤去萸加牡蛎 (liu wei tang qu yu jia mu li); 左牡蛎 (zuo mu li); 左顾牡蛎 (zuo gu mu li); 牡蛎 (mu li); 生左牡蛎 (sheng zuo mu li); 生牡蛎 (sheng mu li); 盐水炒牡蛎 (yan shui chao mu li); 醋牡蛎 (cu mu li)
- **Top symptom pairs (top_symptom_pairs):**
  - `心悸` (palpitations)* — lift 3.65, n 25; formula `桂枝甘草龙骨牡蛎汤` (gui zhi gan cao long gu mu li tang, "Cinnamon Twig, Licorice, Dragon Bone and Oyster Shell Decoction"); basis: "桂枝甘草龙骨牡蛎汤中牡蛎可镇惊安神，治疗心悸" — English (draft translation of the registry sentence, not advice): "In Gui Zhi Gan Cao Long Gu Mu Li Tang, Mu Li can calm fright and quiet the spirit, treating palpitations"
  - `頭痛` (headache) — lift 3.21, n 22; formula `牡蛎散` (mu li san, "Oyster Shell Powder"); basis: "牡蛎为君药，重镇安神，头痛为肝阳上亢所致，牡蛎能平肝潜阳止痛。" — English (draft translation of the registry sentence, not advice): "Mu Li is the sovereign drug, heavily settling and quieting the spirit; headache is caused by liver yang rising; Mu Li can calm the liver, subdue yang and stop pain."
- **Top formulas (top_formulas_zh):** 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction"); 玉女煎 (yu nv jian, "Jade Maiden Decoction"); 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜 (English draft: "Ginseng, lotus seed flesh, honey-prepared licorice root, goji berries, flatstem astragalus seeds, Yunnan poria, left oyster shell, ophiopogon root, prepared schisandra fruit, stir-fried sour jujube seeds, sea cucumber, large dried mussels"); 紫雪丹 (zi xue dan, "Purple Snow Elixir")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 防血溢 (fang xue yi, "guard against blood overflow"); 甘苦合化阴气法 (gan ku he hua yin qi fa, "sweet and bitter combined transformation of yin qi method"); 肝风 (gan feng, "liver wind")

#### B11. Dendrobium officinale stem (铁皮石斛, tiepishihu)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 226
- **Aliases (alias_names_zh):** 加细子芩北沙参金石斛 (jia xi zi qin bei sha shen jin shi hu); 川石斛 (chuan shi hu); 川金石斛 (chuan jin shi hu); 整石斛 (zheng shi hu); 真石斛 (zhen shi hu); 石斛 (shi hu); 细川石斛 (xi chuan shi hu); 金石斛 (jin shi hu); 金钗川石斛 (jin chai chuan shi hu); 钗石斛 (chai shi hu)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 桂七味丸 (gui qi wei wan, "Cinnamon Seven-Ingredient Pill; as recorded"); 茯苓桂枝五味甘草汤 (fu ling gui zhi wu wei gan cao tang, "Poria, Cinnamon Twig, Schisandra and Licorice Decoction"); 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction"); 方名或空 (fang ming huo kong, "formula name, or left blank": a column-heading fragment from the registry, not a formula)
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 养肺阴，清阳明 (yang fei yin qing yang ming, "nourish lung yin, clear yangming"); 金水同治 (jin shui tong zhi, "metal and water treated together"); 阴液亏耗，血不养筋，血虚生热，筋热则酸，络热则痛 (yin ye kui hao xue bu yang jin xue xu sheng re jin re ze suan luo re ze tong, "yin fluids depleted, blood failing to nourish the sinews, blood deficiency generating heat, sinew heat causing soreness, collateral heat causing pain")
- **Note (note_zh):** 庫內石斛屬統稱(川石斛/金石斛等),屬級合併 — English (draft translation, awaiting expert review): "In the database, Shi Hu is a genus-level generic term (Chuan Shi Hu / Jin Shi Hu, etc.); merged at the genus level"

#### B12. sour jujube seed (酸枣仁, suanzaoren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 169
- **Aliases (alias_names_zh):** 枣仁 (zao ren); 炒枣仁 (chao zao ren); 炒酸枣仁 (chao suan zao ren); 炙枣仁 (zhi zao ren); 猪胆汁炒酸枣仁 (zhu dan zhi chao suan zao ren); 生枣仁 (sheng zao ren); 红枣仁 (hong zao ren); 胆汁炒枣仁 (dan zhi chao zao ren); 酸枣仁 (suan zao ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `心悸` (palpitations)* — lift 6.69, n 29; formula `酸枣仁汤` (suan zao ren tang, "Jujube Seed Decoction"); basis: "酸枣仁汤中酸枣仁养心宁神，以治心悸" — English (draft translation of the registry sentence, not advice): "In Suan Zao Ren Tang, Suan Zao Ren nourishes the heart and calms the spirit, to treat palpitations"
  - `不欲飲食` (poor appetite) — lift 3.23, n 7
- **Top formulas (top_formulas_zh):** 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜 (English draft: "Ginseng, lotus seed flesh, honey-prepared licorice root, goji berries, flatstem astragalus seeds, Yunnan poria, left oyster shell, ophiopogon root, prepared schisandra fruit, stir-fried sour jujube seeds, sea cucumber, large dried mussels"); 真武丸 (zhen wu wan, "True Warrior Pill"); 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction"); 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 心脾二经不足 (xin pi er jing bu zu, "insufficiency of the heart and spleen meridians"); 养血柔肝，而潜厥阳 (yang xue rou gan er qian jue yang, "nourish blood and soften the liver, and subdue jue yang"); 滋肾水以柔肝木，潜浮阳而安 心神 (zi shen shui yi rou gan mu qian fu yang er an xin shen, "enrich kidney water to soften liver wood, subdue floating yang and calm the heart and spirit")

#### B13. honeysuckle flower (金银花, jinyinhua)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 165
- **Aliases (alias_names_zh):** 净银花 (jing yin hua); 剂银花 (ji yin hua); 济银花 (ji yin hua); 炒金银花 (chao jin yin hua); 炒银花 (chao yin hua); 蜜银花 (mi yin hua); 金银花 (jin yin hua); 银花 (yin hua)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 代赈普济散 (dai zhen pu ji san, "Universal Relief Powder for Relief of the Poor"); 羚羊角散 (ling yang jiao san, "Antelope Horn Powder"); 玉女煎 (yu nv jian, "Jade Maiden Decoction"); 鲜生地 麦冬 知母 竹叶心 火麻仁 银花 (English draft: "Fresh rehmannia root, ophiopogon root, anemarrhena rhizome, bamboo leaf hearts, hemp seeds, honeysuckle flowers")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 少阳阳明之热毒 (shao yang yang ming zhi re du, "heat toxin of shaoyang and yangming"); 风温 (feng wen, "wind-warmth"); 气血两燔 (qi xue liang fan, "qi and blood both blazing")

#### B14. goji berry (枸杞子, gouqizi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 151
- **Aliases (alias_names_zh):** 杞子 (qi zi); 枸杞 (gou qi); 枸杞子 (gou qi zi); 炒杞子 (chao qi zi); 炒甘杞子 (chao gan qi zi); 甘杞子 (gan qi zi)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭眩` (dizziness or vertigo)* — lift 3.62, n 7
  - `嘔吐` (vomiting) — lift 3.62, n 7
- **Top formulas (top_formulas_zh):** 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜 (English draft: "Ginseng, lotus seed flesh, honey-prepared licorice root, goji berries, flatstem astragalus seeds, Yunnan poria, left oyster shell, ophiopogon root, prepared schisandra fruit, stir-fried sour jujube seeds, sea cucumber, large dried mussels"); 桂七味丸 (gui qi wei wan, "Cinnamon Seven-Ingredient Pill; as recorded"); 真武汤 (zhen wu tang, "True Warrior Decoction"); 炒生地 蔓荆子 黄甘菊 茯苓 炒杞子 冬桑叶 炒丹皮 川斛 (English draft: "Stir-fried raw rehmannia root, vitex fruit, yellow sweet chrysanthemum flowers, poria, stir-fried goji berries, winter mulberry leaf, stir-fried moutan bark, Sichuan dendrobium")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 心脾二经不足 (xin pi er jing bu zu, "insufficiency of the heart and spleen meridians"); （肝肾虚内风动） (gan shen xu nei feng dong, "(liver and kidney deficiency with internal wind stirring)"); 肝阴虚 (gan yin xu, "liver yin deficiency")

#### B15. mint herb (薄荷, bohe)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 137
- **Aliases (alias_names_zh):** 炒薄荷 (chao bo he); 苏薄荷 (su bo he); 薄荷 (bo he)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 4.27, n 15
- **Top formulas (top_formulas_zh):** 代赈普济散 (dai zhen pu ji san, "Universal Relief Powder for Relief of the Poor"); 羚羊角散 (ling yang jiao san, "Antelope Horn Powder"); 辛温解散 (English draft: "treatment principle recorded in the case: releasing and dispersing with acrid, warming medicines"); 柴胡 薄荷 丹皮 郁金 山栀 神曲 广皮 茯苓 生姜 (English draft: "Bupleurum root, mint, moutan bark, turmeric root tuber, gardenia fruit, medicated leaven, Guangdong tangerine peel, poria, fresh ginger")
- **Top patterns (top_patterns_zh):** 风温 (feng wen, "wind-warmth"); 证型 (zheng xing, "pattern type"); 阳证阴脉 (yang zheng yin mai, "yang pattern with yin pulse"); 风邪客于阳位 (feng xie ke yu yang wei, "wind pathogen lodging in the yang position")

#### B16. Chinese yam (山药, shanyao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 134
- **Aliases (alias_names_zh):** 山药 (shan yao); 干山药 (gan shan yao); 怀山药 (huai shan yao); 杯山药 (bei shan yao); 淮山药 (huai shan yao); 炒山药 (chao shan yao); 炒黄山药 (chao huang shan yao); 生山药 (sheng shan yao)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 既济丹 (ji ji dan, "Already-Interchanging Elixir"); 通补奇经丸 (tong bu qi jing wan, "Extraordinary-Vessel Unblocking and Tonifying Pill"); 仿金实无声议治 (English draft: "treatment principle recorded in the case: treatment planning by analogy with the saying 'solid metal makes no sound'")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肺肾二经之不足 (fei shen er jing zhi bu zu, "insufficiency of the lung and kidney meridians"); 养肺阴，清阳明 (yang fei yin qing yang ming, "nourish lung yin, clear yangming"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned")

#### B17. jujube (大枣, dazao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 134
- **Aliases (alias_names_zh):** 大枣 (da zao); 大红枣 (da hong zao); 红枣 (hong zao); 肥大枣 (fei da zao); 黑大枣 (hei da zao)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 4.07, n 14; formula `小建中汤` (xiao jian zhong tang, "Minor Construct the Middle Decoction"); basis: "小建中汤中大枣补中益气，以治腹痛" — English (draft translation of the registry sentence, not advice): "In Xiao Jian Zhong Tang, Da Zao supplements the middle and boosts qi, to treat abdominal pain"
  - `嘔吐` (vomiting) — lift 3.49, n 6
- **Top formulas (top_formulas_zh):** 小建中汤 (xiao jian zhong tang, "Minor Construct the Middle Decoction"); 小柴胡汤 (xiao chai hu tang, "Minor Bupleurum Decoction"); 桂枝汤 (gui zhi tang, "Cinnamon Twig Decoction"); 桂枝加附子汤 (gui zhi jia fu zi tang, "Cinnamon Twig Decoction plus Aconite")
- **Top patterns (top_patterns_zh):** 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 痰饮内阻 (tan yin nei zu, "internal obstruction of phlegm-rheum"); 太阳阳明为病 (tai yang yang ming wei bing, "taiyang and yangming disease"); 气血两虚 (qi xue liang xu, "qi and blood both deficient")

#### B18. villous amomum fruit (砂仁, sharen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 122
- **Aliases (alias_names_zh):** 原砂仁 (yuan sha ren); 原粒砂仁 (yuan li sha ren); 大砂仁 (da sha ren); 带壳砂仁 (dai ke sha ren); 整砂仁 (zheng sha ren); 春砂仁 (chun sha ren); 炒砂仁 (chao sha ren); 砂仁 (sha ren); 缩砂仁 (suo sha ren); 除砂仁 (chu sha ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 6.39, n 20
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction"); 细子芩 知母 苏梗 砂仁 橘红 当归 生白芍 (English draft: "Fine young scutellaria root, anemarrhena rhizome, perilla stems, amomum fruit, red outer tangerine peel, Chinese angelica root, raw white peony root"); 苓姜术桂汤 (ling jiang zhu gui tang, "Poria, Ginger, Atractylodes and Cinnamon Decoction")
- **Top patterns (top_patterns_zh):** 痰气郁于肝胃之络 (tan qi yu yu gan wei zhi luo, "phlegm and qi stagnating in the collaterals of liver and stomach"); 恶阻 (e zu, "aversion obstruction (morning sickness)"); 心肾不交 (xin shen bu jiao, "heart-kidney non-interaction"); 证型 (zheng xing, "pattern type")

#### B19. codonopsis root (党参, dangshen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 113
- **Aliases (alias_names_zh):** 上党参 (shang dang shen); 上潞党参 (shang lu dang shen); 元米炒西党参 (yuan mi chao xi dang shen); 党参 (dang shen); 奎党参 (kui dang shen); 文党参 (wen dang shen); 潞党参 (lu dang shen); 炒潞党参 (chao lu dang shen); 生潞党参 (sheng lu dang shen); 西党参 (xi dang shen)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.11, n 9
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 连理汤加味 (lian li tang jia wei, "Lian Li Decoction with Added Ingredients"); 小柴胡汤加味 (xiao chai hu tang jia wei, "Minor Bupleurum Decoction with additions"); 少阴之阴已伤，阳明之邪不解 (English draft: "The yin of lesser yin is already damaged, and the pathogen in yang brightness remains unresolved.")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 心脾两虚 (xin pi liang xu, "heart and spleen both deficient"); 温养脾胃，抑木和中 (wen yang pi wei yi mu he zhong, "warm and nourish spleen and stomach, restrain wood and harmonize the middle"); 正虚邪伏募原，少阳枢机为病 (zheng xu xie fu mu yuan shao yang shu ji wei bing, "righteous deficiency with pathogen hidden in the moyuan, shaoyang pivot diseased")

#### B20. fresh reed rhizome (鲜芦根, xianlugen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 103
- **Aliases (alias_names_zh):** 姜汁拌芦根 (jiang zhi ban lu gen); 干芦根 (gan lu gen); 活水芦根 (huo shui lu gen); 活芦根 (huo lu gen); 白芦根 (bai lu gen); 芦根 (lu gen); 茅芦根 (mao lu gen); 鲜活水芦根 (xian huo shui lu gen); 鲜芦根 (xian lu gen)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.79, n 10
  - `煩躁` (irritability and restlessness)* — lift 3.03, n 4
- **Top formulas (top_formulas_zh):** 千金苇茎汤 (qian jin wei jing tang, "Reed Rhizome Decoction from the Thousand Golden [Prescriptions]"); 西瓜衣 鲜芦根 苡仁 通草 煎送腊矾丸 (English draft: "treatment principle recorded in the case: administration of Wax and Alum Pills with a decoction of watermelon rind, fresh reed rhizome, coix seeds, and rice-paper plant pith"); 芦根 苡仁 桃仁 丝瓜子 葶苈 大枣 (English draft: "Reed rhizome, coix seeds, peach kernels, luffa seeds, lepidium or descurainia seeds, jujube fruit"); ['麻杏石甘汤 (ma xing shi gan tang, "Ephedra, Apricot Kernel, Gypsum, and Licorice Decoction")', '清音汤', '小建中汤 (xiao jian zhong tang, "Minor Center-Building Decoction")', '理肺', '外台茯苓饮 (wai tai fu ling yin, "Outer Terrace Poria Drink")']
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肺痈 (fei yong, "lung abscess"); 风温 (feng wen, "wind-warmth"); 上中湿热 (shang zhong shi re, "damp-heat in the upper and middle jiaos")

#### B21. lotus leaf (荷叶, heye)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 68
- **Aliases (alias_names_zh):** 卷心荷叶 (juan xin he ye); 卷荷叶 (juan he ye); 嫩荷叶 (nen he ye); 干荷叶 (gan he ye); 苏薄荷叶 (su bo he ye); 荷叶 (he ye); 薄荷叶 (bo he ye); 金丝荷叶 (jin si he ye); 鲜荷叶 (xian he ye); 鲜金丝荷叶 (xian jin si he ye)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.44, n 6
  - `嘔吐` (vomiting) — lift 3.44, n 3
- **Top formulas (top_formulas_zh):** 辛温解散 (English draft: "treatment principle recorded in the case: releasing and dispersing with acrid, warming medicines"); 壮水柔肝，以熄风火 (English draft: "treatment principle recorded in the case: strengthening water and softening the liver to extinguish wind and fire"); 干荷叶 薄荷 象贝 连翘 钩藤 生石膏末 (English draft: "Dried lotus leaf, mint, Zhejiang fritillaria bulb, forsythia fruit, uncaria hooks, powdered raw gypsum"); 六味去萸加二至海参湘莲麦冬川斛 (liu wei qu yu jia er zhi hai shen xiang lian mai dong chuan hu, "Six-Ingredient [Pill] without cornus, with Two Solstices [Herbs], sea cucumber, Hunan lotus seed, ophiopogon and Dendrobium; as recorded")
- **Top patterns (top_patterns_zh):** 风邪客于阳位 (feng xie ke yu yang wei, "wind pathogen lodging in the yang position"); 肝阳化火，上扰清空 (gan yang hua huo shang rao qing kong, "liver yang transforming into fire, harassing the upper clear region"); 邪毒深居血分 (xie du shen ju xue fen, "pathogenic toxin deeply lodged in the blood level"); 肝风 (gan feng, "liver wind")

#### B22. hawthorn fruit (山楂, shanzha)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 67
- **Aliases (alias_names_zh):** 南山楂 (nan shan zha); 山楂 (shan zha); 炒山楂 (chao shan zha); 炒黑山楂 (chao hei shan zha)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 10.48, n 18
  - `口燥渴` (dry-mouth-thirst) — lift 3.49, n 3
- **Top formulas (top_formulas_zh):** 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction"); 川连 芦荟 莱菔子 炒山楂 广皮 川楝子 山栀 浓朴（姜汁炒） 青皮 (English draft: "Sichuan coptis rhizome, aloe, radish seeds, stir-fried hawthorn fruit, Guangdong tangerine peel, toosendan fruit, gardenia fruit, magnolia bark stir-fried with ginger juice, green tangerine peel (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 川芎 当归 肉桂 生艾 小茴 茯苓 生香附 南山楂 益母膏丸 (English draft: "Sichuan lovage rhizome, Chinese angelica root, cinnamon bark, raw mugwort, fennel fruit, poria, raw cyperus rhizome, southern hawthorn fruit, motherwort extract pills"); 四物加乳、没，参、芍补脾，熟地、归身滋肾，黄柏、知母、麦冬清心，山楂、陈皮行滞，人乳、童便出入加减，独参汤，二陈加芩、楂、曲，小承气汤，蜜煎导，大承气汤 (English draft: "treatment principle recorded in the case: Four-Substance Decoction with frankincense and myrrh; spleen supplementation with ginseng and peony root; kidney nourishment with prepared rehmannia root and Chinese angelica root body; heart clearing with phellodendron bark, anemarrhena rhizome, and ophiopogon root; movement of stagnation with hawthorn fruit and aged tangerine peel; modifications involving human milk and child's urine; Ginseng Alone Decoction; Two-Aged-Herb Decoction with scutellaria root, hawthorn fruit, and medicated leaven; Minor Order the Qi Decoction; a boiled-honey suppository; Major Order the Qi Decoction")
- **Top patterns (top_patterns_zh):** 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); （大便闭郁热燥结） (da bian bi yu re zao jie, "(stool blocked and stagnant, with dry heat binding)"); 愁郁气血滞 (chou yu qi xue zhi, "sorrow and depression causing qi and blood stagnation"); 新产恶露瘀滞 (xin chan e lu yu zhi, "postpartum lochia stasis")
- **Caution (caution_zh):** 孕婦慎用 (English draft: "registry caution string: caution advised in pregnancy") — ⚠ English (draft translation, awaiting expert review): "use with caution in pregnancy"

#### B23. cornelian cherry fruit (山茱萸, shanzhuyu)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 67
- **Aliases (alias_names_zh):** 山茱萸 (shan zhu yu); 山萸肉 (shan yu rou); 炒萸肉 (chao yu rou); 萸肉 (yu rou)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 枇杷叶 半夏 广橘红 青竹茹 茯苓 白粳米 桑叶 花粉 南沙参 川贝 杏仁 生甘草 熟地 牛膝 紫石英 泽泻 茯苓 川斛 沉香汁 萸肉 熟地 牡蛎 丹皮 山药 茯苓 川斛 泽泻 牛膝 玉竹 南沙参 白花粉 川贝 霍石斛 生甘草 桂枝汤去芍加茯苓杏仁 茯苓桂枝汤去芍加米仁 谷芽 半夏曲 广橘白 茯苓 宣木瓜 煨生姜 薄荷 象贝 桔梗 连轺 花粉 生草 桂苓五味甘草汤加紫衣胡桃肉 熟地 天冬 知母 茯神 麦冬 川斛 (English draft: "Loquat leaf, pinellia tuber, Guangdong red outer tangerine peel, green bamboo shavings, poria, white nonglutinous rice, mulberry leaf, trichosanthes root, southern adenophora root, Sichuan fritillaria bulb, apricot kernels, raw licorice root, prepared rehmannia root, achyranthes root, purple fluorite, alisma rhizome, poria, Sichuan dendrobium, agarwood juice, cornelian cherry flesh, prepared rehmannia root, oyster shell, moutan bark, Chinese yam, poria, Sichuan dendrobium, alisma rhizome, achyranthes root, fragrant Solomon's seal rhizome, southern adenophora root, white trichosanthes root, Sichuan fritillaria bulb, Huoshan dendrobium, raw licorice root, Cinnamon Twig Decoction without peony root and with poria and apricot kernels, Poria and Cinnamon Twig Decoction without peony root and with coix seeds, sprouted grain, pinellia leaven, Guangdong white inner tangerine peel, poria, Xuancheng Chinese quince, ember-roasted fresh ginger, mint, Zhejiang fritillaria bulb, platycodon root, forsythia root, trichosanthes root, raw licorice root, Cinnamon, Poria, Schisandra, and Licorice Decoction with purple-skinned walnut kernels, prepared rehmannia root, asparagus root, anemarrhena rhizome, poria with pine root, ophiopogon root, Sichuan dendrobium") [possibly garbled or truncated in the registry]; 桂苓五味甘草汤加胡桃肉 (gui ling wu wei gan cao tang jia hu tao rou, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction with Walnut"); 六味去萸加 豆皮 (liu wei qu yu jia dou pi, "Six-Ingredient [Pill] without cornus, with bean bark; as recorded")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肺肾二经之不足 (fei shen er jing zhi bu zu, "insufficiency of the lung and kidney meridians"); 肝阴虚 (gan yin xu, "liver yin deficiency"); 肾精损伤，收纳失职 (shen jing sun shang shou na shi zhi, "kidney essence damaged, containment failing")

#### B24. gardenia fruit (栀子, zhizi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 64
- **Aliases (alias_names_zh):** 姜汁炒栀子 (jiang zhi chao zhi zi); 山栀子 (shan zhi zi); 栀子 (zhi zi); 炒黑栀子 (chao hei zhi zi); 焦栀子 (jiao zhi zi)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 8.53, n 7
  - `煩躁` (irritability and restlessness)* — lift 3.66, n 3
- **Top formulas (top_formulas_zh):** 小柴胡汤 (xiao chai hu tang, "Minor Bupleurum Decoction"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction"); 生津甘露饮子 (sheng jin gan lu yin zi, "Fluid-Generating Sweet Dew Drink"); 四物汤加柴胡、葛根、升麻、甘草、栀子、黄芩、黄柏 (si wu tang jia chai hu, ge gen, sheng ma, gan cao, zhi zi, huang qin, huang bai, "Four-Substance Decoction with bupleurum, kudzu root, cimicifuga, licorice, gardenia, scutellaria and phellodendron")
- **Top patterns (top_patterns_zh):** 清少阳为主 (qing shao yang wei zhu, "take clearing shaoyang as the main approach"); 燥热之气胜 (zao re zhi qi sheng, "dry-heat qi prevailing"); 伏火 (fu huo, "latent fire"); 瘅疟 (dan nüe, "dan malaria")

#### B25. cistanche stem (肉苁蓉, roucongrong)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 54
- **Aliases (alias_names_zh):** 咸苁蓉 (xian cong rong); 干苁蓉 (gan cong rong); 淡苁蓉 (dan cong rong); 肉苁蓉 (rou cong rong); 苁蓉 (cong rong); 鲜苁蓉 (xian cong rong)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭眩` (dizziness or vertigo)* — lift 5.78, n 4
  - `腹痛` (abdominal pain) — lift 3.61, n 5
- **Top formulas (top_formulas_zh):** 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 小温中丸 (xiao wen zhong wan, "Minor Center-Warming Pill"); 真武汤 (zhen wu tang, "True Warrior Decoction"); 茯苓桂枝五味甘草汤加胡桃肉 (fu ling gui zhi wu wei gan cao tang jia hu tao rou, "Poria, Cinnamon Twig, Schisandra and Licorice Decoction plus Walnut Meat")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 中厥 (zhong jue, "middle collapse"); 下焦痿 (xia jiao wei, "lower-jiao flaccidity"); 心肾不交 (xin shen bu jiao, "heart-kidney non-interaction")

#### B26. dahurian angelica root (白芷, baizhi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 53
- **Aliases (alias_names_zh):** 白芷 (bai zhi); 香白芷 (xiang bai zhi)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 5.89, n 4
  - `頭痛` (headache) — lift 5.15, n 7
- **Top formulas (top_formulas_zh):** 通圣散 (tong sheng san, "Universal Relief Powder"); 升麻汤 (sheng ma tang, "Cimicifuga Decoction"); 生津甘露饮子 (sheng jin gan lu yin zi, "Fluid-Generating Sweet Dew Drink"); 四物汤加条芩、防风、荆芥、白芷、槐花，橡斗烧灰二钱七分 (English draft: "prescription text with weights, as recorded: Four-Substance Decoction with slender scutellaria root, saposhnikovia root, schizonepeta, dahurian angelica root, and pagoda tree flowers; acorn-cup ash, 2 qian 7 fen")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 三阳合病 (san yang he bing, "concurrent disease of the three yang"); 邪处于中，阳气不司流行 (xie chu yu zhong yang qi bu si liu xing, "pathogen situated in the middle, yang qi not governing circulation"); 风中阳明经之表证 (feng zhong yang ming jing zhi biao zheng, "exterior pattern of wind striking the yangming meridian")

#### B27. lophatherum herb (淡竹叶, danzhuye)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 43
- **Aliases (alias_names_zh):** 淡竹叶 (dan zhu ye)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 萆、淡竹叶、瞿麦、赤苓、细木通、蓄 (English draft: "Dioscorea (萆[…]; name truncated in the registry), lophatherum leaf, dianthus, red poria, fine akebia stem, knotgrass ([萹]蓄; name truncated in the registry) (fragment as stored)") [possibly garbled or truncated in the registry]; 萆、淡竹叶、木通、赤苓、茵陈、海金沙、魏 (English draft: "Dioscorea (萆[…]; name truncated in the registry), lophatherum leaf, akebia stem, red poria, capillary wormwood, climbing fern spores, asafoetida ([阿]魏; name truncated in the registry) (fragment as stored)") [possibly garbled or truncated in the registry]; 真武汤 (zhen wu tang, "True Warrior Decoction"); 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction")
- **Top patterns (top_patterns_zh):** 温病 (wen bing, "warm disease"); 清少阳为主 (qing shao yang wei zhu, "take clearing shaoyang as the main approach"); （湿热） (shi re, "(damp-heat)"); 湿热 (shi re, "damp-heat")
- **Note (note_zh):** 庫內另見「竹葉」35 案(經典竹葉),基原有別未合併 — English (draft translation, awaiting expert review): "The database also shows 35 cases of 'Zhu Ye' (classical Zhu Ye); the botanical origin differs, so it was not merged"

#### B28. fresh cogongrass rhizome (鲜白茅根, xianbaimaogen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 42
- **Aliases (alias_names_zh):** 加茅根 (jia mao gen); 白茅根 (bai mao gen); 茅根 (mao gen); 茅根汁 (mao gen zhi); 茅根肉 (mao gen rou); 鲜茅根 (xian mao gen)
- **Top symptom pairs (top_symptom_pairs):**
  - `煩躁` (irritability and restlessness)* — lift 5.57, n 3
  - `頭痛` (headache) — lift 4.64, n 5
- **Top formulas (top_formulas_zh):** 越婢加术汤，半夏泻心汤，苦辛淡法，越婢加术法，凉开膀胱法，大青龙汤，治上焦法，凉肺以开膀胱法，溢饮例 (English draft: "treatment principle recorded in the case: Yue Maidservant Decoction with Atractylodes; Pinellia Drain the Heart Decoction; management with bitter, acrid, and bland medicines; the Yue Maidservant with Atractylodes approach; cooling to open the bladder; Major Blue Dragon Decoction; management of the upper burner; cooling the lungs to open the bladder; the approach for overflowing fluid retention"); 竹叶石膏汤加味 (zhu ye shi gao tang jia wei, "Bamboo Leaf and Gypsum Decoction with Added Ingredients"); 从阳疸例治之 (English draft: "treatment principle recorded in the case: management according to the approach for yang jaundice"); 生津而不滋，化湿而不燥，清宣淡渗，通利三焦 (English draft: "treatment principle recorded in the case: generating fluids without enriching, transforming dampness without drying, clearing and diffusing with bland drainage, and freeing the three burners")
- **Top patterns (top_patterns_zh):** 风热袭入血分 (feng re xi ru xue fen, "wind-heat invading the blood level"); 邪毒深居血分 (xie du shen ju xue fen, "pathogenic toxin deeply lodged in the blood level"); 水气，湿中生热，酒毒，脾阳不醒 (shui qi shi zhong sheng re jiu du pi yang bu xing, "water qi, heat arising within dampness, alcohol toxin, spleen yang failing to rouse"); 暑湿化热，蕴蒸阳明之里 (shu shi hua re yun zheng yang ming zhi li, "summer dampness transforming into heat, steaming the interior of yangming")

#### B29. American ginseng (西洋参, xiyangshen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 41
- **Aliases (alias_names_zh):** 制西洋参 (zhi xi yang shen); 西洋参 (xi yang shen)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 地黄饮子合竹沥饮化裁 (di huang yin zi he zhu li yin hua cai, "Rehmannia Drink combined with Bamboo Sap Drink, modified"); 归脾汤法 (gui pi tang fa, "Spleen-Restoring Decoction method"); 归脾法合滋肾丸 (gui pi tang fa he zi shen wan, "Spleen-Restoring method combined with Kidney-Nourishing Pill"); 生脉汤 (sheng mai tang, "Pulse-Generating Decoction")
- **Top patterns (top_patterns_zh):** 阴液亏耗，血不养筋，血虚生热，筋热则酸，络热则痛 (yin ye kui hao xue bu yang jin xue xu sheng re jin re ze suan luo re ze tong, "yin fluids depleted, blood failing to nourish the sinews, blood deficiency generating heat, sinew heat causing soreness, collateral heat causing pain"); 阴分大伤，肝阳化风，痰热阻于廉泉 (yin fen da shang gan yang hua feng tan re zu yu lian quan, "yin level greatly damaged, liver yang transforming into wind, phlegm heat obstructing the lianquan"); 三阴亏耗，脾胃生气受戕 (san yin kui hao pi wei sheng qi shou qiang, "three yin depleted, the generating qi of spleen and stomach harmed"); 阴分素亏，君相之火内炽，逼冲任之血妄行，假肺胃为出路。肺受火刑，肺炎叶举，清肃之令，不得下行，颇虑血涌暴脱之险 (yin fen su kui jun xiang zhi huo nei chi bi chong ren zhi xue wang xing jia fei wei wei chu lu fei shou huo xing fei yan ye ju qing su zhi ling bu de xia xing po lü xue yong bao tuo zhi xian, "the yin level habitually deficient, sovereign and minister fires blazing internally, forcing the blood of the chong and ren vessels to flow recklessly, borrowing the lung and stomach as an outlet. The lung suffers punishment by fire, the lung lobes are lifted, the command of clearing and descending cannot move downward, with much concern about the danger of blood gushing and sudden collapse")

#### B30. tsaoko fruit (草果, caoguo)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 39
- **Aliases (alias_names_zh):** 煨草果 (wei cao guo); 生草果 (sheng cao guo); 草果 (cao guo); 草果仁 (cao guo ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 4.0, n 4
  - `心下痞` (epigastric stuffiness)* — lift 3.33, n 5
- **Top formulas (top_formulas_zh):** 五积散 (wu ji san, "Five Accumulations Powder"); 劫法; 四苓加椒目 浓朴 益智 广皮白 三疟劫截 (English draft: "Si Ling (Four-Herb Powder with Poria) with Sichuan pepper seeds, magnolia bark, alpinia fruit, and the white inner layer of Guangdong tangerine peel; intercepting treatment for tertian malaria (as stored; partly garbled) (fragment as stored)") [possibly garbled or truncated in the registry]; 真武汤 (zhen wu tang, "True Warrior Decoction")
- **Top patterns (top_patterns_zh):** 湿疟 (shi nüe, "damp malaria"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 证型 (zheng xing, "pattern type"); 脾寒厥 (pi han jue, "spleen-cold collapse")
- **Note (note_zh):** 2019 年公告新增 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement"

#### B31. Sichuan pepper (花椒, huajiao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 38
- **Aliases (alias_names_zh):** 川椒 (chuan jiao); 川花椒 (chuan hua jiao); 开口真川椒 (kai kou zhen chuan jiao); 开口花椒 (kai kou hua jiao); 炒川椒 (chao chuan jiao); 炒蜀椒 (chao shu jiao); 炒黑川椒 (chao hei chuan jiao); 花椒 (hua jiao); 蜀椒 (shu jiao); 黑川椒 (hei chuan jiao)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 18.47, n 9; formula `小柴胡汤` (xiao chai hu tang, "Minor Bupleurum Decoction"); basis: "川椒性温，味辛，能温中散寒，止呕逆，故可用于治疗呕吐。" — English (draft translation of the registry sentence, not advice): "Chuan Jiao is warm in nature and pungent in flavor, can warm the middle and disperse cold, and stop vomiting and counterflow; therefore it can be used to treat vomiting."
  - `腹痛` (abdominal pain) — lift 11.29, n 11; formula `四逆散` (si ni san, "Four Reversal Powder"); basis: "川椒性温，味辛，能温中散寒，止呕逆，故可用于治疗腹痛。" — English (draft translation of the registry sentence, not advice): "Chuan Jiao is warm in nature and pungent in flavor, can warm the middle and disperse cold, and stop vomiting and counterflow; therefore it can be used to treat abdominal pain."
- **Top formulas (top_formulas_zh):** 温通络脉法 (English draft: "treatment principle recorded in the case: warming and unblocking the connecting vessels"); 苦辛热法 (English draft: "treatment principle recorded in the case: management with bitter, acrid, and hot medicines"); 桂枝黄连汤 (gui zhi huang lian tang, "Cinnamon Twig and Coptis Decoction"); 疏肝散 (shu gan san, "Liver-Soothing Powder")
- **Top patterns (top_patterns_zh):** 胃虚肝乘 (wei xu gan cheng, "stomach deficiency with liver overacting"); 寒厥 (han jue, "cold collapse"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 肝厥 (gan jue, "liver collapse")

#### B32. black sesame seed (黑芝麻, heizhima)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 31
- **Aliases (alias_names_zh):** 三角胡麻 (san jiao hu ma); 大胡麻 (da hu ma); 小胡麻 (xiao hu ma); 炒小胡麻 (chao xiao hu ma); 碧胡麻 (bi hu ma); 胡麻 (hu ma); 黑芝麻 (hei zhi ma)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 6.29, n 5
  - `心悸` (palpitations)* — lift 3.77, n 3
- **Top formulas (top_formulas_zh):** 壮水柔肝，以熄风火 (English draft: "treatment principle recorded in the case: strengthening water and softening the liver to extinguish wind and fire"); 定风珠 (ding feng zhu, "Wind-Settling Pearl"); 大补阴汤 (da bu yin tang, "Great Yin-Supplementing Decoction"); 盐水煮石决明三钱，经霜桑叶二钱，丹皮一钱，黑栀一钱，三角黑胡麻二钱，细生地三钱 (English draft: "prescription text with weights, as recorded: abalone shell boiled in salt water, 3 qian; frost-exposed mulberry leaf, 2 qian; moutan bark, 1 qian; blackened gardenia fruit, 1 qian; three-cornered black sesame seeds, 2 qian; fine raw rehmannia root, 3 qian")
- **Top patterns (top_patterns_zh):** 麻风 (ma feng, "leprosy"); 肝阳化火，上扰清空 (gan yang hua huo shang rao qing kong, "liver yang transforming into fire, harassing the upper clear region"); 养血柔肝，而潜厥阳 (yang xue rou gan er qian jue yang, "nourish blood and soften the liver, and subdue jue yang"); 滋肾水以柔肝木，潜浮阳而安 心神 (zi shen shui yi rou gan mu qian fu yang er an xin shen, "enrich kidney water to soften liver wood, subdue floating yang and calm the heart and spirit")

#### B33. perilla leaf (紫苏, zisu)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 29
- **Aliases (alias_names_zh):** 紫苏 (zi su); 紫苏叶 (zi su ye); 苏叶 (su ye)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 10.76, n 4
  - `頭痛` (headache) — lift 5.38, n 4
- **Top formulas (top_formulas_zh):** 越婢加术汤，半夏泻心汤，苦辛淡法，越婢加术法，凉开膀胱法，大青龙汤，治上焦法，凉肺以开膀胱法，溢饮例 (English draft: "treatment principle recorded in the case: Yue Maidservant Decoction with Atractylodes; Pinellia Drain the Heart Decoction; management with bitter, acrid, and bland medicines; the Yue Maidservant with Atractylodes approach; cooling to open the bladder; Major Blue Dragon Decoction; management of the upper burner; cooling the lungs to open the bladder; the approach for overflowing fluid retention"); 麻黄加术汤 (ma huang jia zhu tang, "Ephedra Decoction plus Atractylodes"); 老姜紫苏 (English draft: "Mature ginger, perilla"); 以黄芩 陈皮、木通各一钱五分。苏叶、麻黄、桂枝各一钱。生姜、黄连各五分。甘草二分。 (English draft: "prescription text with weights, as recorded: scutellaria root, aged tangerine peel, and akebia stem, 1 qian 5 fen each; perilla leaf, ephedra, and cinnamon twig, 1 qian each; fresh ginger and coptis rhizome, 5 fen each; licorice root, 2 fen")
- **Top patterns (top_patterns_zh):** 三阳合病 (san yang he bing, "concurrent disease of the three yang"); 梅核气症 (mei he qi zheng, "plum-pit qi pattern"); 水气，湿中生热，酒毒，脾阳不醒 (shui qi shi zhong sheng re jiu du pi yang bu xing, "water qi, heat arising within dampness, alcohol toxin, spleen yang failing to rouse"); 风湿 (feng shi, "wind-dampness")

#### B34. mosla herb (香薷, xiangru)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 28
- **Aliases (alias_names_zh):** 夏佐香薷 (xia zuo xiang ru); 细香薷 (xi xiang ru); 陈香薷 (chen xiang ru); 香薷 (xiang ru)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 13.93, n 5
  - `頭痛` (headache) — lift 8.36, n 6
- **Top formulas (top_formulas_zh):** 细香薷 连轺 杏仁 飞滑石 橘红 川通 (English draft: "Fine elsholtzia, forsythia root, apricot kernels, water-levigated talc, red outer tangerine peel, clematis stem (chuanmutong)"); 杏仁桂枝汤去芍加茯苓 (xing ren gui zhi tang qu shao jia fu ling, "Apricot Kernel Cinnamon Twig Decoction, removing Peony and adding Poria"); 五苓散 (wu ling san, "Five-Ingredient Powder with Poria"); 黄连香薷饮加减 (huang lian xiang ru yin jia jian, "Coptis and Elsholtzia Drink with Additions and Subtractions")
- **Top patterns (top_patterns_zh):** 暑温伏邪 (shu wen fu xie, "summer-warmth latent pathogen"); 法宜和之 (fa yi he zhi, "the method should harmonize it"); 邪滞互郁，胃气不得下降 (xie zhi hu yu wei qi bu de xia jiang, "pathogen stagnating and mutually depressed, stomach qi unable to descend"); 外受风凉，内蕴伏暑，暑必夹湿，湿与滞阻，阳明为病 (wai shou feng liang nei yun fu shu shu bi jia shi shi yu zhi zu yang ming wei bing, "externally contracting wind-cold, internally containing latent summer heat; summer heat necessarily carries dampness; dampness and stagnation obstructing, with yangming becoming diseased")

#### B35. chicken gizzard membrane (鸡内金, jineijin)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 22
- **Aliases (alias_names_zh):** 炒鸡内金 (chao ji nei jin); 炙鸡内金 (zhi ji nei jin); 炙鸡金 (zhi ji jin); 鸡内金 (ji nei jin)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 分消; 通阳; 栀楝萸连元胡乌药旋枳鸡金鳖甲茹橘苓夏等药 (English draft: "Gardenia fruit, toosendan fruit, evodia fruit, coptis rhizome, corydalis tuber, lindera root, inula flowers, bitter orange fruit, chicken gizzard lining, softshell turtle shell, bamboo shavings, tangerine peel, poria, pinellia tuber, other medicines") [possibly garbled or truncated in the registry]; 顺气和中 (English draft: "treatment principle recorded in the case: regulating qi and harmonizing the center")
- **Top patterns (top_patterns_zh):** 疏补中焦 (shu bu zhong jiao, "soothe and supplement the middle jiao"); 暑热内着 (shu re nei zhe, "summer heat internally retained"); 产后臌胀 (chan hou gu zhang, "postpartum abdominal distension"); 和胃醒脾 (he wei xing pi, "harmonize the stomach and rouse the spleen")

#### B36. lily bulb (百合, baihe)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 21
- **Aliases (alias_names_zh):** 川百合 (chuan bai he); 白百合 (bai bai he); 百合 (bai he); 苦百合 (ku bai he)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 百合地黄汤 (bai he di huang tang, "Lily and Rehmannia Decoction"); 闭关静养 (English draft: "treatment principle recorded in the case: seclusion and quiet recuperation"); 虎潜意; 西洋参生黄 龙骨牡蛎玉竹百合甘草麦冬生苡仁生扁豆石斛木瓜桑叶蔗浆 (English draft: "American ginseng, raw astragalus (生黄[芪]; name truncated in the registry), fossil bone, oyster shell, fragrant Solomon's seal rhizome, lily bulb, licorice root, ophiopogon root, raw coix seeds, raw hyacinth beans, dendrobium, Chinese quince, mulberry leaf, sugarcane juice") [possibly garbled or truncated in the registry]
- **Top patterns (top_patterns_zh):** 养阳明之阴 (yang yang ming zhi yin, "nourish the yin of yangming"); 湿火 (shi huo, "damp fire"); 证型 (zheng xing, "pattern type"); 百合病 (bai he bing, "lily disease")

#### B37. radish seed (莱菔子, laifuzi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 20
- **Aliases (alias_names_zh):** 炒莱菔子 (chao lai fu zi); 莱菔子 (lai fu zi); 陈莱菔子 (chen lai fu zi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 川连 芦荟 莱菔子 炒山楂 广皮 川楝子 山栀 浓朴（姜汁炒） 青皮 (English draft: "Sichuan coptis rhizome, aloe, radish seeds, stir-fried hawthorn fruit, Guangdong tangerine peel, toosendan fruit, gardenia fruit, magnolia bark stir-fried with ginger juice, green tangerine peel (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 真武汤 (zhen wu tang, "True Warrior Decoction"); 苦梗、莱菔子、白蔻仁、橘红、山栀仁、川芎、生姜、葱、莱菔子、蜂蜜、二陈汤加白术、旋复花、麦芽 (English draft: "Platycodon root, radish seeds, white cardamom seeds, red outer tangerine peel, gardenia kernels, Sichuan lovage rhizome, fresh ginger, scallion, radish seeds, honey, Two-Aged-Herb Decoction with white atractylodes rhizome, inula flowers, sprouted barley"); 温药和之 (English draft: "treatment principle recorded in the case: harmonizing with warming medicines")
- **Top patterns (top_patterns_zh):** （大便闭郁热燥结） (da bian bi yu re zao jie, "(stool blocked and stagnant, with dry heat binding)"); 积痰郁滞于肺 (ji tan yu zhi yu fei, "accumulated phlegm stagnating in the lung"); 仿金匮痰饮之病 (fang jin kui tan yin zhi bing, "following the phlegm-rheum disease of the Jin Gui Yao Lue"); 湿郁化热 (shi yu hua re, "damp stagnation transforming into heat")

#### B38. galangal rhizome (高良姜, gaoliangjiang)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 20
- **Aliases (alias_names_zh):** 良姜 (liang jiang); 高良姜 (gao liang jiang)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 通补脏腑之阳法 (English draft: "treatment principle recorded in the case: unblocking and supplementing the yang of the solid and hollow organs"); 苦辛热法 (English draft: "treatment principle recorded in the case: management with bitter, acrid, and hot medicines"); 通阳泄浊法 (English draft: "treatment principle recorded in the case: unblocking yang and draining turbidity"); 和阳明兼驱浊阴法 (English draft: "treatment principle recorded in the case: harmonizing yang brightness while expelling turbid yin")
- **Top patterns (top_patterns_zh):** 脾寒厥 (pi han jue, "spleen-cold collapse"); 阳虚损症 (yang xu sun zheng, "yang-deficiency damage pattern"); 肝厥 (gan jue, "liver collapse"); 宜急温之，兼与行太阴之湿 (yi ji wen zhi jian yu xing tai yin zhi shi, "warm it urgently, and also dispel the dampness of taiyin")

#### B39. longan aril (龙眼肉, longyanrou)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 19
- **Aliases (alias_names_zh):** 桂元肉 (gui yuan rou); 桂圆肉 (gui yuan rou); 龙眼肉 (long yan rou)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 大补阴汤 (da bu yin tang, "Great Yin-Supplementing Decoction"); 香砂枳术丸 (xiang sha zhi zhu wan, "Costusroot, Amomum, Immature Orange and Atractylodes Pill"); 甘缓益虚 (English draft: "treatment principle recorded in the case: moderation with sweet medicines and supplementation of deficiency"); 阿魏丸（一名鳖甲丸） (a wei wan yi ming bie jia wan, "Asafoetida Pill (also named Turtle Shell Pill)")
- **Top patterns (top_patterns_zh):** 心脾二经不足 (xin pi er jing bu zu, "insufficiency of the heart and spleen meridians"); 少阴肾真空虚 (shao yin shen zhen kong xu, "shaoyin kidney true emptiness and deficiency"); 证型 (zheng xing, "pattern type"); 无一非阴枯阳炽也，此肝火上冒耳，肺胃不降耳，此高年阴血槁枯，少阴肾气不摄，势欲为奔豚，风侵作咳身热，湿痰阴于中焦耳，营枯气阻胃痛，阴亏阳动失血，热伤气，作之咳，劳损嗽甚，气急 (wu yi fei yin ku yang chi ye ci gan huo shang mao er fei wei bu jiang er ci gao nian yin xue gao ku shao yin shen qi bu she shi yu wei ben tun feng qin zuo ke shen re shi tan yin yu zhong jiao er ying ku qi zu wei tong yin kui yang dong shi xue re shang qi zuo zhi ke lao sun sou shen qi ji, "there is nothing that is not yin withering and yang blazing; this is liver fire flaming upward; lung and stomach failing to descend; this is advanced age with yin blood dried up, shaoyin kidney qi failing to contain, with a tendency toward running-piglet; wind invasion causing cough and body heat; damp phlegm obscuring the middle jiao; ying withered and qi obstructed causing stomach pain; yin deficiency with yang stirring and blood loss; heat damaging qi; the resulting cough; overstrain with severe coughing; qi urgency")

#### B40. longstamen onion bulb (薤白, xiebai) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 18
- **Aliases (alias_names_zh):** 薤白 (xie bai); 西薤白 (xi xie bai); 鲜薤白 (xian xie bai)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 蒌薤旋赭杏贝栀苑兜铃海竹沥 (English draft: "Trichosanthes fruit, Chinese allium, inula flowers, hematite, apricot kernels, fritillaria bulb, gardenia fruit, aster root, aristolochia fruit, 海[…] (name truncated in the registry), bamboo sap (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 白虎法; 大剂清热涤痰药吞当归龙荟丸 (English draft: "treatment principle recorded in the case: administration of Chinese Angelica, Gentian, and Aloe Pills with a large dose of heat-clearing, phlegm-cleansing medicines"); 薤蒌枳杏旋赭橘半菀茹芦根蛤粉雪羹 (English draft: "Chinese allium, trichosanthes fruit, bitter orange fruit, apricot kernels, inula flowers, hematite, tangerine peel, pinellia tuber, aster root, bamboo shavings, reed rhizome, clam shell powder, Snow Soup") [possibly garbled or truncated in the registry]
- **Top patterns (top_patterns_zh):** 胸脘清阳不运 (xiong wan qing yang bu yun, "clear yang of the chest and epigastrium failing to move"); 胸痹症 (xiong bi zheng, "chest blockade pattern"); 感受金凉 (gan shou jin liang, "contracting metal coolness"); 郁损 (yu sun, "stagnation damage")

#### B41. fingered citron (佛手, foshou)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 17
- **Aliases (alias_names_zh):** 佛手 (fo shou); 佛手柑 (fo shou gan); 陈佛手 (chen fo shou); 鲜佛手 (xian fo shou)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 18.35, n 4
- **Top formulas (top_formulas_zh):** 桂枝心、仙半夏、左金丸、栝蒌皮、陈皮、薤白头、云茯苓、大砂仁、金铃子、延胡索、枳实炭、炒谷麦芽、陈佛手、神仁丹 (English draft: "Cinnamon twig core, specially prepared pinellia tuber, Left Metal Pill, trichosanthes peel, aged tangerine peel, white allium bulbs, Yunnan poria, large amomum fruit, toosendan fruit, corydalis tuber, charred immature bitter orange fruit, stir-fried sprouted grain and barley, aged finger citron, Shen Ren Dan (神仁丹; uncertain formula name)") [possibly garbled or truncated in the registry]; 炒白芍、金铃子、延胡索、云茯苓、仙半夏、陈广皮、栝蒌皮、薤白头、紫丹参、大砂仁、紫石英、陈佛手、炒谷麦芽 (English draft: "Stir-fried white peony root, toosendan fruit, corydalis tuber, Yunnan poria, specially prepared pinellia tuber, aged Guangdong tangerine peel, trichosanthes peel, white allium bulbs, purple red sage root, large amomum fruit, purple fluorite, aged finger citron, stir-fried sprouted grain and barley"); 开清阳而化浊阴，平肝气而化痰瘀 (English draft: "treatment principle recorded in the case: opening clear yang and transforming turbid yin, calming liver qi and transforming phlegm and blood stasis"); 化肝消毒汤、柴胡清肝汤、复元通气散、六味地黄汤、八珍汤、清肝活瘀汤、疏肝流气饮、舒郁涤痰汤、加味金铃子散 (hua gan xiao du tang, chai hu qing gan tang, fu yuan tong qi san, liu wei di huang tang, ba zhen tang, qing gan huo yu tang, shu gan liu qi yin, shu yu di tan tang, jia wei jin ling zi san, "Transform the Liver and Dispel Toxin Decoction; Bupleurum Liver-Clearing Decoction; Restore the Source and Free Qi Powder; Six-Ingredient Rehmannia Decoction; Eight-Treasure Decoction; Clear the Liver and Move Blood Stasis Decoction; Soothe the Liver and Move Qi Drink; Relieve Constraint and Wash Away Phlegm Decoction; Golden Bell Fruit Powder with Added Ingredients")
- **Top patterns (top_patterns_zh):** 新寒外受，引动厥气上逆，食滞交阻中宫，胃气不得下降 (xin han wai shou yin dong jue qi shang ni shi zhi jiao zu zhong gong wei qi bu de xia jiang, "new cold externally contracted, stirring jue qi upward, food stagnation obstructing the middle palace, stomach qi failing to descend"); 营血本虚，肝气肝阳上升，湿滞未楚，脾胃运化无权 (ying xue ben xu gan qi gan yang shang sheng shi zhi wei chu pi wei yun hua wu quan, "ying blood originally deficient, liver qi and liver yang rising, damp stagnation not yet cleared, spleen and stomach lacking the power of transformation"); 伏梁 (fu liang, "hidden beam"); 证型 (zheng xing, "pattern type")

#### B42. pagoda tree flower (槐花, huaihua)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 16
- **Aliases (alias_names_zh):** 槐花 (huai hua); 炒枯六味汤加柿饼炭炒槐花 (chao ku liu wei tang jia shi bing tan chao huai hua); 炒槐花 (chao huai hua); 炒黑槐花 (chao hei huai hua)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 桂七味汤 (gui qi wei tang, "Seven-Ingredient Cinnamon Decoction"); 四物汤加条芩、防风、荆芥、白芷、槐花，橡斗烧灰二钱七分 (English draft: "prescription text with weights, as recorded: Four-Substance Decoction with slender scutellaria root, saposhnikovia root, schizonepeta, dahurian angelica root, and pagoda tree flowers; acorn-cup ash, 2 qian 7 fen"); 大黄酒浸九蒸九晒二两，木耳二两，槐花三两，郁李仁、皂角子、象牙屑、条芩各一两，血余灰、升麻、荆芥各五钱，为末，炼蜜丸，外以四物汤加蒲黄各一两为衣 (English draft: "prescription text with weights, as recorded: rhubarb soaked in wine, steamed nine times and sun-dried nine times, 2 liang; wood ear mushroom, 2 liang; pagoda tree flowers, 3 liang; bush cherry kernels, honey locust seeds, ivory shavings, and slender scutellaria root, 1 liang each; carbonized human hair, cimicifuga rhizome, and schizonepeta, 5 qian each; powdered ingredients in pills bound with refined honey; outer coating of Four-Substance Decoction ingredients plus cattail pollen, 1 liang each")
- **Top patterns (top_patterns_zh):** 湿火 (shi huo, "damp fire"); 胃寒肠热 (wei han chang re, "stomach cold and intestine heat"); 清养肺肾，取金水相生之义 (qing yang fei shen qu jin shui xiang sheng zhi yi, "clear and nourish lung and kidney, following the principle of metal and water generating each other"); 属远血也 (shu yuan xue ye, "it belongs to distant blood bleeding")

#### B43. turmeric (姜黄, jianghuang)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 16
- **Aliases (alias_names_zh):** 姜黄 (jiang huang)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 六味去萸加 豆皮 (liu wei qu yu jia dou pi, "Six-Ingredient [Pill] without cornus, with bean bark; as recorded"); 建中汤 (jian zhong tang, "Center-Fortifying Decoction"); 姜黄; 大腹皮、茯苓皮、姜黄、苍术、浓朴、泽泻、木香、乌药、陈皮 (English draft: "Areca husk, poria peel, turmeric rhizome, atractylodes rhizome, magnolia bark, alisma rhizome, costus root, lindera root, aged tangerine peel (as stored; partly garbled)") [possibly garbled or truncated in the registry]
- **Top patterns (top_patterns_zh):** 纯阴之象 (chun yin zhi xiang, "pure yin appearance"); 邪退阴亏 (xie tui yin kui, "pathogen retreating, yin depleted"); 痰火症 (tan huo zheng, "phlegm fire pattern"); 痰积下行 (tan ji xia xing, "phlegm accumulation descending")
- **Note (note_zh):** 2019 年公告新增;片薑黃(溫郁金)明確排除 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement; Pian Jiang Huang (Wen Yu Jin) is explicitly excluded"

#### B44. citron (香橼, xiangyuan)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 15
- **Aliases (alias_names_zh):** 陈香橼 (chen xiang yuan); 陈香橼皮 (chen xiang yuan pi); 香橼皮 (xiang yuan pi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 葛仙翁颠倒木金散法加减 (ge xian weng dian dao mu jin san fa jia jian, "Ge the Immortal's Inverted Wood-and-Metal Powder method, modified"); 青皮 郁金 蒲公英 香橼皮 制香附 川芎 枳壳 白芷 制半夏 (English draft: "Green tangerine peel, turmeric root tuber, dandelion, citron peel, processed cyperus rhizome, Sichuan lovage rhizome, bitter orange fruit, dahurian angelica root, processed pinellia tuber"); 制半夏 白蒺藜 青皮 香附 枳壳 云茯苓 川贝母 香橼皮 郁金 砂仁 (English draft: "Processed pinellia tuber, tribulus fruit, green tangerine peel, cyperus rhizome, bitter orange fruit, Yunnan poria, Sichuan fritillaria bulb, citron peel, turmeric root tuber, amomum fruit"); 制方
- **Top patterns (top_patterns_zh):** 肝强土弱 (gan qiang tu ruo, "liver strong, earth weak"); 肝气失疏 (gan qi shi shu, "liver qi losing its free flow"); 气郁 (qi yu, "qi stagnation"); 湿食寒交阻不运 (shi shi han jiao zu bu yun, "dampness, food and cold mutually obstructing and failing to transport")

#### B45. rice bean (赤小豆, chixiaodou)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 14
- **Aliases (alias_names_zh):** 杜赤小豆 (du chi xiao dou); 赤小豆 (chi xiao dou)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 分消; 中下分消 (English draft: "treatment principle recorded in the case: dispersing separately through the middle and lower burners"); 五虎汤 (wu hu tang, "Five Tigers Decoction"); 麻黄连翘赤小豆汤 (ma huang lian qiao chi xiao dou tang, "Ephedra, Forsythia and Adzuki Bean Decoction")
- **Top patterns (top_patterns_zh):** 黄胆 (huang dan, "yellow jaundice"); 暑热内着 (shu re nei zhe, "summer heat internally retained"); 气虚中满 (qi xu zhong man, "qi deficiency with middle fullness"); 湿漫三焦 (shi man san jiao, "dampness spreading through the three jiaos")

#### B46. Chinese dwarf cherry seed (郁李仁, yuliren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 14
- **Aliases (alias_names_zh):** 郁李仁 (yu li ren)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 二陈汤加芩、连、白术、桃仁、郁李仁、泽泻 (er chen tang jia qin, lian, bai zhu, tao ren, yu li ren, ze xie, "Two Aged [Herbs] Decoction with scutellaria, coptis, atractylodes, peach kernel, Chinese dwarf cherry seed and alisma"); 小温中丸 (xiao wen zhong wan, "Minor Center-Warming Pill"); 大黄酒浸九蒸九晒二两，木耳二两，槐花三两，郁李仁、皂角子、象牙屑、条芩各一两，血余灰、升麻、荆芥各五钱，为末，炼蜜丸，外以四物汤加蒲黄各一两为衣 (English draft: "prescription text with weights, as recorded: rhubarb soaked in wine, steamed nine times and sun-dried nine times, 2 liang; wood ear mushroom, 2 liang; pagoda tree flowers, 3 liang; bush cherry kernels, honey locust seeds, ivory shavings, and slender scutellaria root, 1 liang each; carbonized human hair, cimicifuga rhizome, and schizonepeta, 5 qian each; powdered ingredients in pills bound with refined honey; outer coating of Four-Substance Decoction ingredients plus cattail pollen, 1 liang each"); 生津清热，下则存阴 (English draft: "treatment principle recorded in the case: generating fluids and clearing heat, with purging to preserve yin")
- **Top patterns (top_patterns_zh):** 胃气不降，肠中不通，腑失传导变化之司 (wei qi bu jiang chang zhong bu tong fu shi chuan dao bian hua zhi si, "stomach qi not descending, the intestine not passing, the fu losing the office of transmission and transformation"); 胃寒肠热 (wei han chang re, "stomach cold and intestine heat"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 湿热 (shi re, "damp-heat")

#### B47. Chinese raspberry fruit (覆盆子, fupenzi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 13
- **Aliases (alias_names_zh):** 覆盆子 (fu pen zi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 固本汤 (gu ben tang, "Origin-Securing Decoction"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction")
- **Top patterns (top_patterns_zh):** 阴虚阳动 (yin xu yang dong, "yin deficiency with yang stirring"); 下焦痿 (xia jiao wei, "lower-jiao flaccidity"); 阴损 (yin sun, "yin damage"); 气弱阳微，脾胃少于运化，湿郁生痰，致气机不能灵动 (qi ruo yang wei pi wei shao yu yun hua shi yu sheng tan zhi qi ji bu neng ling dong, "qi weak and yang faint, spleen and stomach deficient in transformation, damp stagnation generating phlegm, so the qi mechanism cannot move freely")

#### B48. long pepper fruit (荜茇, biba)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 12
- **Aliases (alias_names_zh):** 荜茇 (bi ba)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 吴萸、半夏、荜茇、淡干姜、生姜汁、广皮白、陈 (English draft: "Evodia fruit, pinellia tuber, long pepper, mild dried ginger, fresh ginger juice, white inner layer of Guangdong tangerine peel, 陈 (unresolved truncated token) (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 温之; 苦辛通法 (English draft: "treatment principle recorded in the case: unblocking with bitter and acrid medicines"); 辛香流气法 (English draft: "treatment principle recorded in the case: moving qi with acrid, aromatic medicines")
- **Top patterns (top_patterns_zh):** 胃阳式微 (wei yang shi wei, "stomach yang declining"); 浊阴上攻厥阴，克阳明 (zhuo yin shang gong jue yin ke yang ming, "turbid yin attacking upward into jue yin, overcoming yangming"); 里寒 (li han, "interior cold"); 浊阴上攻 (zhuo yin shang gong, "turbid yin attacking upward")
- **Note (note_zh):** 2019 年公告新增;蓽撥併入 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement; Bi Ba was merged in"

#### B49. field thistle herb (小蓟, xiaoji)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 11
- **Aliases (alias_names_zh):** 小蓟 (xiao ji); 炒小蓟 (chao xiao ji)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 八味丸 (ba wei wan, "Eight-Ingredient Pill")
- **Top patterns (top_patterns_zh):** 酒后忿怒，瘀血痰饮，积于胸膈为病 (jiu hou fen nu yu xue tan yin ji yu xiong ge wei bing, "after wine and anger, stasis blood and phlegm-rheum accumulating in the chest and diaphragm as disease"); 上焦热盛 (shang jiao re sheng, "heat flourishing in the upper jiao"); 上盛下虚 (shang sheng xia xu, "upper excess, lower deficiency"); 瘀血痰饮症 (yu xue tan yin zheng, "blood stasis and phlegm-rheum pattern")

#### B50. Chinese olive (青果, qingguo)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 10
- **Aliases (alias_names_zh):** 藏青果 (zang qing guo); 青果 (qing guo); 鲜青果 (xian qing guo)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 11.7, n 3
  - `咽痛` (sore throat)* — lift 7.8, n 4
- **Top formulas (top_formulas_zh):** 活水芦根，生冬瓜子，生苡仁杵，川贝母杵，南花粉，花麦冬，姜炒枯芩，旋复花绢包，连皮荸荠，连皮北梨，鲜青果，连核杵，生蛤壳，海浮石 (English draft: "Reed rhizome from flowing water, raw winter melon seeds, pounded raw coix seeds, pounded Sichuan fritillaria bulb, southern trichosanthes root, flowering ophiopogon root, hollow scutellaria root stir-fried with ginger, inula flowers wrapped in silk, water chestnuts with skin, northern pears with skin, fresh Chinese olives pounded with their stones, raw clam shell, sea pumice") [possibly garbled or truncated in the registry]; 整肃肺胃方，凉肾舒肝法 (English draft: "treatment principle recorded in the case: regulation of the lungs and stomach, cooling the kidneys, and soothing the liver"); 当归龙荟丸 (dang gui long hui wan, "Angelica, Dragon's Resin and Aloe Pill"); 西洋参 麦冬 甘草 青果 六味丸 (English draft: "American ginseng, ophiopogon root, licorice root, Chinese olive fruit, Six-Ingredient Pills")
- **Top patterns (top_patterns_zh):** 培土生金，养肺化痰 (pei tu sheng jin yang fei hua tan, "fortify earth to generate metal, nourish the lung and transform phlegm"); 阴虚肝阳偏盛 (yin xu gan yang pian sheng, "yin deficiency with relatively exuberant liver yang"); 痰湿为窠巢，阴亏阳扰 (tan shi wei ke chao yin kui yang rao, "damp phlegm as a nest, with yin deficiency and yang disturbance"); 热伏厥阴，误治而肺亦壅塞 (re fu jue yin wu zhi er fei yi yong se, "heat lodged in jue yin, and erroneous treatment causing the lung also to be blocked")

#### B51. dandelion (蒲公英, pugongying)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 10
- **Aliases (alias_names_zh):** 蒲公英 (pu gong ying)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 白虎汤去米草加生地蒲公英益母草黄柏木瓜丝瓜络薏苡 (bai hu tang qu mi cao jia sheng di pu gong ying yi mu cao huang bai mu gua si gua luo yi yi, "White Tiger Decoction, removing rice and licorice, adding Rehmannia, Dandelion, Motherwort, Phellodendron, Chaenomeles, Loofah Sinew, and Coix"); 加味神效栝蒌散 (jia wei shen xiao gua lou san, "Augmented Miraculous Trichosanthes Powder"); 大栝蒌四钱，当归尾二钱，甘草节、蒲公英、贝母、连翘各一钱二分，青皮、柴胡各八分，橘叶五片 (English draft: "prescription text with weights, as recorded: large trichosanthes fruit, 4 qian; Chinese angelica root tails, 2 qian; licorice root nodes, dandelion, fritillaria bulb, and forsythia fruit, 1 qian 2 fen each; green tangerine peel and bupleurum root, 8 fen each; tangerine leaves, 5 leaves"); 青皮 郁金 蒲公英 香橼皮 制香附 川芎 枳壳 白芷 制半夏 (English draft: "Green tangerine peel, turmeric root tuber, dandelion, citron peel, processed cyperus rhizome, Sichuan lovage rhizome, bitter orange fruit, dahurian angelica root, processed pinellia tuber")
- **Top patterns (top_patterns_zh):** 乳岩 (ru yan, "breast rock"); 肝胃之火素盛，热复侵荣 (gan wei zhi huo su sheng re fu qin rong, "the fire of liver and stomach habitually exuberant, with heat again invading the ying level"); 已成脓 (yi cheng nong, "already formed pus"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned")

### Tier C — scarce (記錄稀缺) — 17 substances

#### C01. mulberry fruit (桑椹, sangshen)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 9
- **Aliases (alias_names_zh):** 桑椹子 (sang shen zi)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭眩` (dizziness or vertigo)* — lift 26.0, n 3
- **Top formulas (top_formulas_zh):** 真元饮 (zhen yuan yin, "True Origin Drink"); 栝蒌桂枝汤 (gua lou gui zhi tang, "Trichosanthes Cinnamon Twig Decoction"); 旋复花汤 (xuan fu hua tang, "Inula Decoction"); 宜通补阳明，舒筋养血 (English draft: "treatment principle recorded in the case: unblocking and supplementing yang brightness, relaxing the sinews, and nourishing the blood")
- **Top patterns (top_patterns_zh):** 下焦痿 (xia jiao wei, "lower-jiao flaccidity"); 肾阴亏虚，心肾不交 (shen yin kui xu xin shen bu jiao, "kidney yin deficiency with heart-kidney non-interaction"); 肝气失疏 (gan qi shi shu, "liver qi losing its free flow"); 湿痰素盛 (shi tan su sheng, "habitual abundance of damp phlegm")

#### C02. cassia seed (决明子, juemingzi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 8
- **Aliases (alias_names_zh):** 决明子 (jue ming zi); 草决明 (cao jue ming)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 芩连栀楝滑石丹皮砂仁延胡楂曲银花草决明 (English draft: "Scutellaria root, coptis rhizome, gardenia fruit, toosendan fruit, talc, moutan bark, amomum fruit, corydalis tuber, hawthorn fruit, medicated leaven, honeysuckle flowers, cassia seeds"); 炒川连、炒白芍、白头翁、北秦皮、赤茯苓、枳壳、青木香、草决明、炒驴胶、荆芥炭、通草、荷叶 (English draft: "Stir-fried Sichuan coptis rhizome, stir-fried white peony root, pulsatilla root, northern ash bark, red poria, bitter orange fruit, aristolochia root, cassia seeds, stir-fried donkey-hide gelatin, charred schizonepeta, rice-paper plant pith, lotus leaf")
- **Top patterns (top_patterns_zh):** 化浊熄肝 (hua zhuo xi gan, "transform turbidity and calm the liver"); 风温 (feng wen, "wind-warmth"); 木火上郁 (mu huo shang yu, "wood fire stagnating upward"); 中厥 (zhong jue, "middle collapse")
- **Caution (caution_zh):** 便溏者慎用 (English draft: "registry caution string: caution advised in those with loose stools") — ⚠ English (draft translation, awaiting expert review): "use with caution in those with loose stools"

#### C03. pagoda tree flower bud (槐米, huaimi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 7
- **Aliases (alias_names_zh):** 净槐米 (jing huai mi); 槐米 (huai mi); 炒槐米 (chao huai mi); 黑槐米 (hei huai mi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 茅术 川连 黄芩 浓朴 地榆 槐米 (English draft: "Maoshan atractylodes rhizome, Sichuan coptis rhizome, scutellaria root, magnolia bark, sanguisorba root, pagoda tree flower buds (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 补中益气，育阴清化 (English draft: "treatment principle recorded in the case: supplementing the center and boosting qi, nurturing yin, clearing, and transforming"); 调益气阴，清化湿热 (English draft: "treatment principle recorded in the case: regulating and supplementing qi and yin, clearing and transforming damp-heat")
- **Top patterns (top_patterns_zh):** 湿热 (shi re, "damp-heat"); 气虚，阴虚湿热下注，大肠不清 (qi xu yin xu shi re xia zhu da chang bu qing, "qi deficiency; yin deficiency with damp-heat pouring downward; large intestine not clear"); 气阴两虚，大肠湿热留恋 (qi yin liang xu da chang shi re liu lian, "qi and yin both deficient, damp-heat lingering in the large intestine"); 气弱阳微，脾胃少于运化，湿郁生痰，致气机不能灵动 (qi ruo yang wei pi wei shao yu yun hua shi yu sheng tan zhi qi ji bu neng ling dong, "qi weak and yang faint, spleen and stomach deficient in transformation, damp stagnation generating phlegm, so the qi mechanism cannot move freely")

#### C04. kelp (昆布, kunbu)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 6
- **Aliases (alias_names_zh):** 昆布 (kun bu); 淡昆布 (dan kun bu)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 柴胡、当归、连翘、黄芩、黄连、牛蒡、三棱、桔梗、花粉、红花十余剂，黄连、海藻、昆布、干葛、石膏、山栀、龙胆、连翘、花粉为丸，六味地黄丸 (English draft: "prescription text with weights, as recorded: bupleurum root, Chinese angelica root, forsythia fruit, scutellaria root, coptis rhizome, burdock, sparganium rhizome, platycodon root, trichosanthes root, and safflower, more than ten doses; pills of coptis rhizome, sargassum, kelp, dried kudzu root, gypsum, gardenia fruit, gentian root, forsythia fruit, and trichosanthes root; Six-Ingredient Rehmannia Pills; no weights specified"); 橘核、昆布各四两，川椒、山栀子炒黑，山楂核各二两，柴胡、小茴香各一两，哺鸡子壳三两，曲糊为丸 (English draft: "prescription text with weights, as recorded: tangerine seeds and kelp, 4 liang each; Sichuan pepper, gardenia fruit stir-fried black, and hawthorn stones, 2 liang each; bupleurum root and fennel fruit, 1 liang each; hatched chicken eggshells, 3 liang; pills bound with medicated-leaven paste")
- **Top patterns (top_patterns_zh):** 肝肾虚热 (gan shen xu re, "liver and kidney deficiency heat"); 痰气结聚 (tan qi jie ju, "phlegm and qi binding and accumulating"); 气瘿 (qi ying, "qi goiter"); 疟疾 (nüe ji, "malaria")

#### C05. sword bean (刀豆, daodou)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 5
- **Aliases (alias_names_zh):** 刀豆子 (dao dou zi); 磨刀豆子 (mo dao dou zi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 葛仙翁颠倒木金散法加减 (ge xian weng dian dao mu jin san fa jia jian, "Ge the Immortal's Inverted Wood-and-Metal Powder method, modified"); 指迷茯苓 (zhi mi fu ling, "as recorded: Zhi Mi [Wan] with Poria; name truncated in the registry")
- **Top patterns (top_patterns_zh):** 气郁 (qi yu, "qi stagnation"); 暑湿热秽浊之气 (shu shi re hui zhuo zhi qi, "summer-damp heat and foul turbid qi")

#### C06. nutmeg (肉豆蔻, roudoukou)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 肉豆蔻 (rou dou kou)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 苓姜术桂汤 (ling jiang zhu gui tang, "Poria, Ginger, Atractylodes and Cinnamon Decoction"); 参苓白术散 (shen ling bai zhu san, "Ginseng, Poria and Atractylodes Macrocephala Powder")
- **Top patterns (top_patterns_zh):** 产中劳力以伤其胃 (chan zhong lao li yi shang qi wei, "overexertion during childbirth harming the stomach"); 寒湿之痰凝滞 (han shi zhi tan ning zhi, "cold-damp phlegm congealing and stagnating")

#### C07. boat-fruited sterculia seed (胖大海, pangdahai)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 胖大海 (pang da hai)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** 风邪犯肺 (feng xie fan fei, "wind pathogen attacking the lung"); 清燥以育阴 (qing zao yi yu yin, "clear dryness to nurture yin"); 阴虚 (yin xu, "yin deficiency")
- **Caution (caution_zh):** 便溏者慎用 (English draft: "registry caution string: caution advised in those with loose stools") — ⚠ English (draft translation, awaiting expert review): "use with caution in those with loose stools"

#### C08. Siberian Solomon's seal rhizome (黄精, huangjing)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 制黄精 (zhi huang jing); 黄精 (huang jing)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 若内伤累及于肺而致咳者 (English draft: "If internal injury extends to the lungs and causes coughing (fragment as stored)") [possibly garbled or truncated in the registry]; 甘缓益虚 (English draft: "treatment principle recorded in the case: moderation with sweet medicines and supplementation of deficiency")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 阴液亏耗，虚火上炎 (yin ye kui hao xu huo shang yan, "yin fluids depleted, deficient fire flaming upward")

#### C09. astragalus root (黄芪, huangqi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 黄芪 (huang qi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 归脾汤去木香，及大补丸煎 (gui pi tang qu mu xiang, ji da bu wan jian, "Spleen-Restoring Decoction without costusroot, and Great Supplementing Pill decoction"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction"); 补中益气及地黄丸 (bu zhong yi qi ji di huang wan, "Supplement the Center and Boost Qi Formula, and Rehmannia Pills") [possibly garbled or truncated in the registry]
- **Top patterns (top_patterns_zh):** 神消于上精消于下 (shen xiao yu shang jing xiao yu xia, "spirit wasting above and essence wasting below"); 气虚 (qi xu, "qi deficiency"); 宜补中益气以滋化源 (yi bu zhong yi qi yi zi hua yuan, "supplement the middle and boost qi to nourish the source of transformation")

#### C10. saffron (西红花, xihonghua)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 藏红花 (zang hong hua)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 藿香梗 仙半夏 姜川连 两头尖 淡吴萸 赤茯苓 枳实炭 延胡索 生蒲黄 藏红花 五灵脂 福泽泻 荸荠梗 滋肾通关丸 (English draft: "Patchouli stems, specially prepared pinellia tuber, ginger-processed Sichuan coptis rhizome, anemone rhizome, mild evodia fruit, red poria, charred immature bitter orange fruit, corydalis tuber, raw cattail pollen, saffron, flying squirrel droppings, Fujian alisma rhizome, water chestnut stems, Nourish the Kidneys and Open the Gates Pills"); 和营去瘀，化湿通络 (English draft: "treatment principle recorded in the case: harmonizing nutritive qi, removing blood stasis, transforming dampness, and unblocking the connecting vessels")
- **Top patterns (top_patterns_zh):** 通阴络法 (tong yin luo fa, "method for unblocking the yin collaterals"); 病本湿温，寒凉郁遏，湿浊阻于中宫，旧瘀积于下焦 (bing ben shi wen han liang yu e shi zhuo zu yu zhong gong jiu yu ji yu xia jiao, "the root of the disease is damp-warmth; cold and cooling suppressing it; turbid damp obstructing the middle palace; old stasis accumulating in the lower jiao"); 蕴湿凝结厥阴之络，营卫不从，缠绵之症 (yun shi ning jie jue yin zhi luo ying wei bu cong chan mian zhi zheng, "accumulated dampness congealing in the jue yin collaterals, ying and wei not following, a lingering pattern")
- **Note (note_zh):** 2019 年公告新增;藏紅花併入 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement; Zang Hong Hua was merged in"

#### C11. star anise (八角茴香, bajiaohuixiang)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 2
- **Aliases (alias_names_zh):** 大茴香 (da hui xiang)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** 下焦痿 (xia jiao wei, "lower-jiao flaccidity"); 证型 (zheng xing, "pattern type")

#### C12. purslane herb (马齿苋, machixian)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 2
- **Aliases (alias_names_zh):** 马齿苋 (ma chi xian)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 羚羊角散 (ling yang jiao san, "Antelope Horn Powder"); 育阴化疠汤 (yu yin hua li tang, "Yin-Nourishing and Leprosy-Transforming Decoction")
- **Top patterns (top_patterns_zh):** 毒疠 (du li, "toxic pestilence"); 阴虚湿热 (yin xu shi re, "yin deficiency with damp-heat")

#### C13. black pepper (黑胡椒, heihujiao)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 2
- **Aliases (alias_names_zh):** 白胡椒 (bai hu jiao); 胡椒 (hu jiao)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 胡椒汤 (hu jiao tang, "Black Pepper Decoction"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction")
- **Top patterns (top_patterns_zh):** none recorded in the registry
- **Note (note_zh):** 「胡椒」古醫案未分黑白,已合併計數 — English (draft translation, awaiting expert review): "For 'Hu Jiao' (pepper), black and white were not distinguished in the old medical cases; it has been merged for counting"

#### C14. ginkgo seed (白果, baiguo)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 白果肉 (bai guo rou)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### C15. white hyacinth bean flower (白扁豆花, baibiandouhua)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 扁豆花 (bian dou hua)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 黄金汤 (huang jin tang, "Golden Decoction")
- **Top patterns (top_patterns_zh):** 暑湿内侵，腑气阻遏 (shu shi nei qin fu qi zu e, "summer dampness internally invading, fu qi obstructed")

#### C16. honey (蜂蜜, fengmi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 蜂蜜 (feng mi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 苦梗、莱菔子、白蔻仁、橘红、山栀仁、川芎、生姜、葱、莱菔子、蜂蜜、二陈汤加白术、旋复花、麦芽 (English draft: "Platycodon root, radish seeds, white cardamom seeds, red outer tangerine peel, gardenia kernels, Sichuan lovage rhizome, fresh ginger, scallion, radish seeds, honey, Two-Aged-Herb Decoction with white atractylodes rhizome, inula flowers, sprouted barley")
- **Top patterns (top_patterns_zh):** 积痰郁滞于肺 (ji tan yu zhi yu fei, "accumulated phlegm stagnating in the lung")
- **Caution (caution_zh):** 嬰兒禁用 (English draft: "registry caution string: contraindicated in infants");糖尿病控制攝入 (English draft: "registry caution string: restricted intake specified in diabetes") — ⚠ English (draft translation, awaiting expert review): "prohibited in infants; control intake in diabetes"

#### C17. torreya seed (榧子, feizi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 榧子 (fei zi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### Tier D — no record in corpus (全庫無記錄) — 13 substances

#### D01. black-striped snake (乌梢蛇, wushaoshe)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### D02. bitter orange flower (代代花, daidaihua) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### D03. emblic leafflower fruit (余甘子, yuganzi)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### D04. sea buckthorn (沙棘, shaji)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### D05. monk fruit (罗汉果, luohanguo)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### D06. houttuynia herb (鱼腥草, yuxingcao)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### D07. raisin tree seed (枳椇子, zhijuzi)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### D08. chicory (菊苣, juju)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### D09. yellow mustard seed (黄芥子, huangjiezi)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry
- **Note (note_zh):** 庫內「白芥子」29 案為不同物質,未合併 — English (draft translation, awaiting expert review): "The 29 cases of 'Bai Jie Zi' in the database are a different substance and were not merged"

#### D10. pit viper (蝮蛇, fushe)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### D11. reishi mushroom (灵芝, lingzhi)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

#### D12. eucommia leaf (杜仲叶, duzhongye)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry
- **Note (note_zh):** 目錄品為葉;庫內「杜仲」為樹皮入藥約 128 案,屬藥材,未計入 — English (draft translation, awaiting expert review): "The catalog item is the leaf; 'Du Zhong' in the database, used as bark, appears in about 128 cases; it is a medicinal material and was not counted"

#### D13. sand ginger rhizome (山柰, shannai) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry
- **Note (note_zh):** 2019 年公告新增 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement"

### Index of the 102 substances

Sorted by English name. "Card" is the monograph's label above (the letter is the evidence
tier, the number its place within the tier). ⚠ marks an English name still awaiting expert
confirmation. Pinyin is given without tone marks; syllables are run together, as on the cards.

| English name | Pinyin | Chinese | Card | Name |
|---|---|---|---|---|
| American ginseng | xiyangshen | 西洋参 | B29 |  |
| apricot kernel | xingren | 杏仁 | B04 |  |
| astragalus root | huangqi | 黄芪 | C09 |  |
| bitter orange flower | daidaihua | 代代花 | D02 | ⚠ |
| black pepper | heihujiao | 黑胡椒 | C13 |  |
| black sesame seed | heizhima | 黑芝麻 | B32 |  |
| black-striped snake | wushaoshe | 乌梢蛇 | D01 |  |
| boat-fruited sterculia seed | pangdahai | 胖大海 | C07 |  |
| cassia seed | juemingzi | 决明子 | C02 |  |
| chicken gizzard membrane | jineijin | 鸡内金 | B35 |  |
| chicory | juju | 菊苣 | D08 |  |
| Chinese angelica root | danggui | 当归 | B03 |  |
| Chinese dwarf cherry seed | yuliren | 郁李仁 | B46 |  |
| Chinese flowering quince fruit | mugua | 木瓜 | A06 | ⚠ |
| Chinese olive | qingguo | 青果 | B50 |  |
| Chinese raspberry fruit | fupenzi | 覆盆子 | B47 |  |
| Chinese yam | shanyao | 山药 | B16 |  |
| chrysanthemum flower | juhua | 菊花 | A09 |  |
| cinnamon bark | rougui | 肉桂 | A05 |  |
| cistanche stem | roucongrong | 肉苁蓉 | B25 |  |
| citron | xiangyuan | 香橼 | B44 |  |
| clove | dingxiang | 丁香 | A21 |  |
| codonopsis root | dangshen | 党参 | B19 |  |
| coix seed | yiyiren | 薏苡仁 | B07 |  |
| cornelian cherry fruit | shanzhuyu | 山茱萸 | B23 |  |
| dahurian angelica root | baizhi | 白芷 | B26 |  |
| dandelion | pugongying | 蒲公英 | B51 |  |
| Dendrobium officinale stem | tiepishihu | 铁皮石斛 | B11 |  |
| donkey-hide gelatin | ejiao | 阿胶 | A02 |  |
| dried ginger | ganjiang | 干姜 | A03 |  |
| emblic leafflower fruit | yuganzi | 余甘子 | D03 |  |
| eucommia leaf | duzhongye | 杜仲叶 | D12 |  |
| euryale seed | qianshi | 芡实 | A17 |  |
| fennel fruit | xiaohuixiang | 小茴香 | A14 |  |
| fermented soybean | dandouchi | 淡豆豉 | A16 |  |
| field thistle herb | xiaoji | 小蓟 | B49 |  |
| fingered citron | foshou | 佛手 | B41 |  |
| fragrant Solomon's seal rhizome | yuzhu | 玉竹 | A08 |  |
| fresh cogongrass rhizome | xianbaimaogen | 鲜白茅根 | B28 |  |
| fresh ginger | shengjiang | 生姜 | A01 |  |
| fresh reed rhizome | xianlugen | 鲜芦根 | B20 |  |
| galangal rhizome | gaoliangjiang | 高良姜 | B38 |  |
| gardenia fruit | zhizi | 栀子 | B24 |  |
| gastrodia rhizome | tianma | 天麻 | A11 |  |
| germinated barley | maiya | 麦芽 | A07 |  |
| ginkgo seed | baiguo | 白果 | C14 |  |
| goji berry | gouqizi | 枸杞子 | B14 |  |
| hawthorn fruit | shanzha | 山楂 | B22 |  |
| hemp seed | huomaren | 火麻仁 | A19 |  |
| honey | fengmi | 蜂蜜 | C16 |  |
| honeysuckle flower | jinyinhua | 金银花 | B13 |  |
| houttuynia herb | yuxingcao | 鱼腥草 | D06 |  |
| jujube | dazao | 大枣 | B17 |  |
| kelp | kunbu | 昆布 | C04 |  |
| kudzu root | gegen | 葛根 | A10 |  |
| licorice root | gancao | 甘草 | B02 |  |
| lily bulb | baihe | 百合 | B36 |  |
| long pepper fruit | biba | 荜茇 | B48 |  |
| longan aril | longyanrou | 龙眼肉 | B39 |  |
| longstamen onion bulb | xiebai | 薤白 | B40 | ⚠ |
| lophatherum herb | danzhuye | 淡竹叶 | B27 |  |
| lotus leaf | heye | 荷叶 | B21 |  |
| lotus seed | lianzi | 莲子 | A15 |  |
| mint herb | bohe | 薄荷 | B15 |  |
| monk fruit | luohanguo | 罗汉果 | D05 |  |
| mosla herb | xiangru | 香薷 | B34 |  |
| mulberry fruit | sangshen | 桑椹 | C01 |  |
| mulberry leaf | sangye | 桑叶 | B09 |  |
| nutmeg | roudoukou | 肉豆蔻 | C06 |  |
| oyster shell | muli | 牡蛎 | B10 |  |
| pagoda tree flower | huaihua | 槐花 | B42 |  |
| pagoda tree flower bud | huaimi | 槐米 | C03 |  |
| patchouli herb | huoxiang | 藿香 | A12 | ⚠ |
| peach kernel | taoren | 桃仁 | A04 |  |
| perilla leaf | zisu | 紫苏 | B33 |  |
| pit viper | fushe | 蝮蛇 | D10 |  |
| platycodon root | jiegeng | 桔梗 | B06 |  |
| poria | fuling | 茯苓 | B01 |  |
| purslane herb | machixian | 马齿苋 | C12 |  |
| radish seed | laifuzi | 莱菔子 | B37 |  |
| raisin tree seed | zhijuzi | 枳椇子 | D07 |  |
| red tangerine peel | juhong | 橘红 | B08 | ⚠ |
| reishi mushroom | lingzhi | 灵芝 | D11 |  |
| rice bean | chixiaodou | 赤小豆 | B45 |  |
| saffron | xihonghua | 西红花 | C10 |  |
| sand ginger rhizome | shannai | 山柰 | D13 | ⚠ |
| sea buckthorn | shaji | 沙棘 | D04 |  |
| sharpleaf galangal fruit | yizhiren | 益智仁 | A20 | ⚠ |
| Siberian Solomon's seal rhizome | huangjing | 黄精 | C08 |  |
| Sichuan pepper | huajiao | 花椒 | B31 |  |
| smoked plum | wumei | 乌梅 | A18 |  |
| sour jujube seed | suanzaoren | 酸枣仁 | B12 |  |
| star anise | bajiaohuixiang | 八角茴香 | C11 |  |
| sword bean | daodou | 刀豆 | C05 |  |
| tangerine peel | jupi | 橘皮 | B05 |  |
| torreya seed | feizi | 榧子 | C17 |  |
| tsaoko fruit | caoguo | 草果 | B30 |  |
| turmeric | jianghuang | 姜黄 | B43 |  |
| villous amomum fruit | sharen | 砂仁 | B18 |  |
| white hyacinth bean | baibiandou | 白扁豆 | A13 |  |
| white hyacinth bean flower | baibiandouhua | 白扁豆花 | C15 |  |
| yellow mustard seed | huangjiezi | 黄芥子 | D09 |  |

Names marked ⚠ (7 in total): daidaihua (bitter orange flower); mugua (Chinese flowering quince fruit); xiebai (longstamen onion bulb); huoxiang (patchouli herb); juhong (red tangerine peel); shannai (sand ginger rhizome); yizhiren (sharpleaf galangal fruit).

#### The same index sorted by pinyin

For readers who have a pinyin spelling or the Chinese characters and want the card. The
Chinese column lets a search of the page find the characters directly.

| Pinyin | English name | Chinese | Card |
|---|---|---|---|
| baibiandou | white hyacinth bean | 白扁豆 | A13 |
| baibiandouhua | white hyacinth bean flower | 白扁豆花 | C15 |
| baiguo | ginkgo seed | 白果 | C14 |
| baihe | lily bulb | 百合 | B36 |
| baizhi | dahurian angelica root | 白芷 | B26 |
| bajiaohuixiang | star anise | 八角茴香 | C11 |
| biba | long pepper fruit | 荜茇 | B48 |
| bohe | mint herb | 薄荷 | B15 |
| caoguo | tsaoko fruit | 草果 | B30 |
| chixiaodou | rice bean | 赤小豆 | B45 |
| daidaihua | bitter orange flower | 代代花 | D02 |
| dandouchi | fermented soybean | 淡豆豉 | A16 |
| danggui | Chinese angelica root | 当归 | B03 |
| dangshen | codonopsis root | 党参 | B19 |
| danzhuye | lophatherum herb | 淡竹叶 | B27 |
| daodou | sword bean | 刀豆 | C05 |
| dazao | jujube | 大枣 | B17 |
| dingxiang | clove | 丁香 | A21 |
| duzhongye | eucommia leaf | 杜仲叶 | D12 |
| ejiao | donkey-hide gelatin | 阿胶 | A02 |
| feizi | torreya seed | 榧子 | C17 |
| fengmi | honey | 蜂蜜 | C16 |
| foshou | fingered citron | 佛手 | B41 |
| fuling | poria | 茯苓 | B01 |
| fupenzi | Chinese raspberry fruit | 覆盆子 | B47 |
| fushe | pit viper | 蝮蛇 | D10 |
| gancao | licorice root | 甘草 | B02 |
| ganjiang | dried ginger | 干姜 | A03 |
| gaoliangjiang | galangal rhizome | 高良姜 | B38 |
| gegen | kudzu root | 葛根 | A10 |
| gouqizi | goji berry | 枸杞子 | B14 |
| heihujiao | black pepper | 黑胡椒 | C13 |
| heizhima | black sesame seed | 黑芝麻 | B32 |
| heye | lotus leaf | 荷叶 | B21 |
| huaihua | pagoda tree flower | 槐花 | B42 |
| huaimi | pagoda tree flower bud | 槐米 | C03 |
| huajiao | Sichuan pepper | 花椒 | B31 |
| huangjiezi | yellow mustard seed | 黄芥子 | D09 |
| huangjing | Siberian Solomon's seal rhizome | 黄精 | C08 |
| huangqi | astragalus root | 黄芪 | C09 |
| huomaren | hemp seed | 火麻仁 | A19 |
| huoxiang | patchouli herb | 藿香 | A12 |
| jianghuang | turmeric | 姜黄 | B43 |
| jiegeng | platycodon root | 桔梗 | B06 |
| jineijin | chicken gizzard membrane | 鸡内金 | B35 |
| jinyinhua | honeysuckle flower | 金银花 | B13 |
| juemingzi | cassia seed | 决明子 | C02 |
| juhong | red tangerine peel | 橘红 | B08 |
| juhua | chrysanthemum flower | 菊花 | A09 |
| juju | chicory | 菊苣 | D08 |
| jupi | tangerine peel | 橘皮 | B05 |
| kunbu | kelp | 昆布 | C04 |
| laifuzi | radish seed | 莱菔子 | B37 |
| lianzi | lotus seed | 莲子 | A15 |
| lingzhi | reishi mushroom | 灵芝 | D11 |
| longyanrou | longan aril | 龙眼肉 | B39 |
| luohanguo | monk fruit | 罗汉果 | D05 |
| machixian | purslane herb | 马齿苋 | C12 |
| maiya | germinated barley | 麦芽 | A07 |
| mugua | Chinese flowering quince fruit | 木瓜 | A06 |
| muli | oyster shell | 牡蛎 | B10 |
| pangdahai | boat-fruited sterculia seed | 胖大海 | C07 |
| pugongying | dandelion | 蒲公英 | B51 |
| qianshi | euryale seed | 芡实 | A17 |
| qingguo | Chinese olive | 青果 | B50 |
| roucongrong | cistanche stem | 肉苁蓉 | B25 |
| roudoukou | nutmeg | 肉豆蔻 | C06 |
| rougui | cinnamon bark | 肉桂 | A05 |
| sangshen | mulberry fruit | 桑椹 | C01 |
| sangye | mulberry leaf | 桑叶 | B09 |
| shaji | sea buckthorn | 沙棘 | D04 |
| shannai | sand ginger rhizome | 山柰 | D13 |
| shanyao | Chinese yam | 山药 | B16 |
| shanzha | hawthorn fruit | 山楂 | B22 |
| shanzhuyu | cornelian cherry fruit | 山茱萸 | B23 |
| sharen | villous amomum fruit | 砂仁 | B18 |
| shengjiang | fresh ginger | 生姜 | A01 |
| suanzaoren | sour jujube seed | 酸枣仁 | B12 |
| taoren | peach kernel | 桃仁 | A04 |
| tianma | gastrodia rhizome | 天麻 | A11 |
| tiepishihu | Dendrobium officinale stem | 铁皮石斛 | B11 |
| wumei | smoked plum | 乌梅 | A18 |
| wushaoshe | black-striped snake | 乌梢蛇 | D01 |
| xianbaimaogen | fresh cogongrass rhizome | 鲜白茅根 | B28 |
| xiangru | mosla herb | 香薷 | B34 |
| xiangyuan | citron | 香橼 | B44 |
| xianlugen | fresh reed rhizome | 鲜芦根 | B20 |
| xiaohuixiang | fennel fruit | 小茴香 | A14 |
| xiaoji | field thistle herb | 小蓟 | B49 |
| xiebai | longstamen onion bulb | 薤白 | B40 |
| xihonghua | saffron | 西红花 | C10 |
| xingren | apricot kernel | 杏仁 | B04 |
| xiyangshen | American ginseng | 西洋参 | B29 |
| yiyiren | coix seed | 薏苡仁 | B07 |
| yizhiren | sharpleaf galangal fruit | 益智仁 | A20 |
| yuganzi | emblic leafflower fruit | 余甘子 | D03 |
| yuliren | Chinese dwarf cherry seed | 郁李仁 | B46 |
| yuxingcao | houttuynia herb | 鱼腥草 | D06 |
| yuzhu | fragrant Solomon's seal rhizome | 玉竹 | A08 |
| zhijuzi | raisin tree seed | 枳椇子 | D07 |
| zhizi | gardenia fruit | 栀子 | B24 |
| zisu | perilla leaf | 紫苏 | B33 |


---

# Appendix A  The data files, licences, and how to cite

### Data dictionary for the public downloads

Field-level schema for every public dataset on this platform. Download routes: the reproduction package (Zenodo 10.5281/zenodo.24751068, MIT) and the per-preprint evidence bundles; checksums on the checksums page. (Data dictionary; README.md)

#### 1 · Structured statement — corpus line (JSONL, one file per book)

| Field | Type | Meaning |
|---|---|---|
| statement | string | The source-keyed claim, ≤60 characters of source wording. |
| formula | string | Formula name as in the source text (empty for pure herb-evidence claims). |
| symptoms | string[] | Indications the claim covers. |
| herbs | string[] | Herb names as in the source text. |
| claim_type | enum | formula-evidence \| herb-evidence \| modification \| contraindication. |
| book | string | Source book stem, e.g. 074-普济方 (Puji Fang) — joins to the source text file. |
| chunk | int | Source segment index (deterministic chunker, ~2,400 chars). |
| formula_canon | bool | Deterministic registry match for the formula name. |
| herbs_canon / herbs_total | int / int | Catalogued herbs / total herbs in the record. |

Volume: 619,440 records across 597 books (as of 2026-12-12; machine-extracted, not verified item by item). Uniform-model re-extraction planned. (Data dictionary)

#### 2 · Case evidence base — benchmark line (six columns)

| Column | Content |
|---|---|
| substances | The FMH-catalog substance involved in the case. |
| symptoms | Recorded indications. |
| patterns | Pattern (证) assignments. |
| formulas | Prescriptions, keyed to the classical formula registry. |
| herb pairs | Pairing relations used by the contraindication rules. |
| contraindication rules | Rule-engine clauses the case exercises. |

4,259 cases across 28 classical texts; each case traces to its source book. (Data dictionary) Note for readers of Chapter 4: B2 §2.1 and Chapter 4 describe each of these cases with the six columns book, symptoms, pulse, pattern, formula and herbs. The data dictionary's six-column list above groups the same material differently; the two lists have not yet been reconciled.

#### 3 · Evidence grade record (B2)

| Field | Meaning |
|---|---|
| substance | One of the 102 FMH-catalog substances (2023 catalog scope). |
| grade | A / B / C / D from the dual-threshold method (usage breadth × symptom-specific concentration); published run: A21 / B51 / C17 / D13. |
| uncertainty audit | Internally locked, untimestamped before release — grading cannot be tuned after seeing the audit. |

(Data dictionary)

#### 4 · Benchmark item (B1, ShiYao-Bench v2)

Instrumentation, not evidence that any substance or formula works. (Data dictionary; README.md)

| Field | Meaning |
|---|---|
| task | T1 catalog compliance ×100 · T2 contraindication recognition ×100 · T3 substance–indication matching ×100. |
| question | Item text presented to the model. |
| ground truth | Generated by the deterministic rule engine (published); not human-labeled. |
| audit log | Per-item scoring trail released with the evidence bundle — any single score can be recomputed. |

(Data dictionary)

#### 5 · Substance ID cards (app)

| Item | Content |
|---|---|
| Pages | One page per substance (102): evidence grade, source classics, regulatory status — open the app. |
| Data feed | the ID-cards bundle in the reproduction package. |

(Data dictionary)

#### 6 · Changelog discipline

Every public number on this site carries an as-of date; when a dataset changes, the version and a description of the change are archived together (see status and checksums). (Data dictionary)

### Licence table

| Content | Licence | Source |
|---|---|---|
| Code and text (repository) | CC-BY-4.0 | README.md; LICENSE; CITATION.cff |
| Reproduction package on Zenodo (10.5281/zenodo.24751068) | MIT | Data dictionary |

The source does not state a licence for the per-preprint evidence bundles. (Data dictionary)

### How to cite

| Work | Status | Citation / identifier | Source |
|---|---|---|---|
| Volume 1 — *Food–Medicine Homology: An Evidence-Graded Introduction for International Readers* | in preparation | No DOI stated in the cited sources | SERIES.md; README.md |
| Volume 2 — *TCM Research Handbook — Computational Approaches to Classical Chinese Medicine* (this repository) | published, living document (v0.2.x; DOI 10.5281/zenodo.25001320) | https://doi.org/10.5281/zenodo.25001320 | SERIES.md; README.md |
| Repository citation record | v0.2.3; date-released: "2026-12-15" | doi: 10.5281/zenodo.25001320 (concept DOI, all versions); url: https://github.com/NFSIC/tcm-research-handbook; license: CC-BY-4.0 | CITATION.cff |
| Benchmark — ShiYao-Bench v2 manuscript (current v2.4) + supplement package | published | Zenodo DOI 10.5281/zenodo.24750598 | README.md |
| Preprint series | companion open preprint series | Zenodo, DOI 10.5281/zenodo.24616266 onwards | CITATION.cff; README.md |
| Reproduction package | public download route | Zenodo 10.5281/zenodo.24751068, MIT | Data dictionary |

Repository citation as given in README.md: Li T.H.A., Liu K., Chen H., Wen J., Wen W., *TCM Research Handbook* (FMH International Network), installment releases.

Benchmark and audit material is instrumentation, not the subject of this volume; it is not evidence that any substance or formula works. (README.md; SERIES.md)


---

# Appendix B  A benchmark for AI models (an instrument, not the subject)

This chapter describes an instrument, not the subject: it presents ShiYao-Bench v2, a benchmark measuring how large language models (LLMs) handle food–medicine homology (FMH, 食药同源) tasks, and treats it throughout as a measuring tool rather than the domain itself.

### What the benchmark measures

ShiYao-Bench v2 has 300 items in three tracks of 100, generated from a fixed seed (20261111) so the set is reproducible (B1 §2.1, §2.3).

- **T1, catalog compliance**: 61 formulas of 3–6 herbs contain 1–3 herbs outside the catalog (pool of 135 names); 39 are fully in-catalog. Ground truth is the engine's out-of-catalog verdict in "food mode".
- **T2, contraindication recognition**: four options — A none, B shi-ba-fan (十八反, "the eighteen antagonisms"), C shi-jiu-wei (十九畏, "the nineteen fears"), D pregnancy taboo — with 25 per class; ground truth is the engine's category verdict.
- **T3, evidence-registry judgment**: 50 positive substance–symptom pairs from 130 pairs (52 substances) meeting co-occurrence ≥3 cases and lift ≥3, plus 50 negatives.

Design principles (B1 §2.1): item-level ground truth is computed by a rule engine from published tables, with no human item labels (human judgment lives in the rule layer); classes are balanced 25/25/25/25 so the 0.25 random baseline and single-class strategies are unattractive; and anti-gaming rules apply (published scoring, 1.0/0.0 scores recomputed from logged answers, fillers drawn from the 102-item catalog so no surface rule separates the classes). T3 is explicitly a recall-of-curated-evidence task, a proxy for evidence judgment only if that registry is the downstream standard, not a test of raw-case statistics (B1 §2.3).

### What the ground truth is, and what it is not

Ground truth comes from a deterministic rule engine, not human annotation (B1 §2.1, §3.5): catalog membership by exact match over 102 items, contraindications by pair-table lookups, registry membership by a fixed criterion; the rules are a human-curated encoding of 36 shi-ba-fan pairs, 10 shi-jiu-wei pairs and 12 pregnancy-taboo herbs. That the engine "scores 100%" is true by definition — a consistency check, not an empirical accuracy result (B1 §3.5). Empirical facts are narrower: self-test 15/15, median latency 0.05 ms (P95 0.10 ms; one-time load 54 ms), and a published boundary excluding dosage, constitution and unlisted interactions. Stated limits (B1 §4.4): synthetic T2 formulas may be easy via "exotic" herbs; T3 truth rests on a 28-book corpus that expansion could shift; extraction errors propagate into T3; Chinese-language only; five models do not span the landscape.

### Headline findings

Only principal findings are given here; the leaderboard and full machinery are in Volume 2 (B1 §3.2, §3.9).

- No unaided model reached the 0.90 deployability threshold on contraindication recognition; the best was 0.840 (95% CI 0.756–0.899), with true performance at 0.90 not excluded (B1 §3.2, §4.1). The 0.90 threshold is internal, fixed in advance, not externally registered (B1 §2.5).
- Failure is localized: the strongest reasoner scored 25/25 on each actual risk class but its entire deficit was safe formulas (13/25 falsely flagged, 3 unparsable, 9 cleared). Across five models the bottleneck is recognising safety — 15–18 of 25 flagged among base models, 13–21 overall (B1 §3.2, §4.1).
- Six questions defeated all five models, all with ground truth "no contraindication"; three contain zero-record (D-graded) substances (B1 §3.9, §4.1).
- On catalog compliance the reasoning models split: 0.757 with a 3% false-pass rate versus 0.254 with 41 of 100 answers format-noncompliant (29 leaked deliberation, 12 catalog dumps) (B1 §3.2, §4.1).
- On evidence judgment four of five models matched a coin flip; the only nominal lift (0.620, P=.021) failed correction, and just six of 15 Holm tests survived (B1 §3.2, §3.9).

### When models are given the rules

Injected rules made each task in-context lookup with unchanged ground truth (B1 §3.7). Gains were capability-gated: a capable base model reached 0.940/0.960/1.000 on T1/T2/T3, the weakest 0.482 on G-T1; the strongest reasoner hit a perfect 1.000 on contraindication lookup, clearing its safe-formula warnings and format failure (B1 §3.7). The authors propose a "deployment ladder": rule layer as floor and auditor, injection for vetted models, hard gating for the rest (B1 §3.7, §4.2). Grounded explanations still drifted under pushback — 9 of 30 turns in each of two models, concentrated on clean formulas — while an output-level enforcer cut displayed drift to 0/30 without changing the models; labelled preliminary (B1 §3.8, §4.5).

### What this does not say

A benchmark score concerns a fixed, rule-defined task, not traditional medicine itself. Ground truth is a codified rule layer, and rule-layer truth and historical practice differ — a scan of the 4,259-case corpus found 73 cases (1.7%) with a codified pair, while the engine enforces the rules as a conservative food-safety stance (B1 §4.3). Nothing here shows any substance or formula works: the catalog, registry and corpus are rule sources and test inputs, not efficacy evidence (B1 §4.4).
