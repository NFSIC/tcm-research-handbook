# For health professionals: what this registry is, and what it is not

> **Draft page.** It has not been reviewed by a clinician or pharmacist. It must be read by one
> before this book is published. It is not medical advice.

### What kind of evidence this is

The registry is built from **historical real-world data**: physicians' own records of
consultations, symptoms, patterns and prescriptions, from 28 Chinese case books spanning the
Ming and Qing periods to the early Republican era. It is observed practice, not a designed
experiment. It complements trial-based grading; it does not replace it.

The study itself states its purpose: to sort 102 listed substances by how concentrated their
historical record is, and to identify which ones are worth targeted laboratory or clinical
follow-up. It is a prioritisation input, not a verdict on safety or efficacy.

### What the registry gives you, and what it does not

| It gives you | It does not give you |
|---|---|
| How many of 4,259 cases name each substance ("support") | Dose or duration (processed forms appear only as alias names) |
| Substance–symptom associations that pass a fixed counting rule ("registry pairs") | Outcomes, adverse effects, or causal inference |
| A grade A–D under a stated rule | Any measure of clinical effectiveness |
| Stated uncertainty for the main results (not for each substance's grade) | Safety data, or interactions |
| Recomputable numbers (an independent re-implementation reproduced all 102 support counts) | Information about modern products |

### Four numbers to keep in mind when reading any result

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

### How to read a "registry pair"

A pair enters the registry when a substance and a symptom appear together in at least 3 cases
with a lift of at least 3. The rule is a descriptive filter fixed in advance, not a significance
test; no correction for multiple comparisons was applied across the 102 × 208 associations.
Pairs are described by the authors as curated associations and candidates for investigation.

Always read lift with the count of cases behind it. A high lift on a small number of cases is a
lead, not a conclusion.

### Structural properties that are easy to misread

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

### Limits the authors state

- The corpus is weighted toward the Jiangzhe (Jiangsu–Zhejiang) school and the Ming–Qing to
  early Republican period. Pre-Ming practice is not covered.
- The symptom vocabulary is bounded by 208 Shang Han Lun terms. Only 30 percent of the 1,429
  symptom words in the case corpus can be mapped to it.
- The alias table is deliberately conservative, which may undercount (the bias runs toward C and D).
- The analysis plan was locked internally before analysis, but carries **no independent
  timestamp**. The authors do not use the word "preregistered".
- The records hold prescriptions, not doses and not outcomes.

### A data caveat

The project website's data dictionary describes the case record's columns differently from the
preprint (B2). Appendix A sets out both lists. The two have not yet been reconciled. Use the
preprint's description when checking the grades in this book.

### In one sentence

This is a transparent, reproducible description of historical prescribing patterns with its
uncertainties quantified. It is not evidence of effectiveness, and it should not be used to
support a therapeutic decision.
