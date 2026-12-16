# Ch. 2 — How to read a substance ID card

> status: DRAFT (owner: domain window; bilingual QA + publication: International Division)
>
> QA note (International Division, 2026-12-16): after the first compile, §2–§5 were corrected against
> preprint B2 §2.3–§2.4. The grading rule, the field definitions and the English tier names are quoted
> from B2, not paraphrased from memory.

## Locked sources

- The ID-card app (site `apps/idcards`)
- B2 (*Evidence Grading of 102 Food–Medicine Homology Substances From 4,259 Classical Cases*), §2.3–§2.4

Guardrail that applies to every chapter: this volume teaches the domain; audit/benchmark material
appears only where the source asset requires it, labeled as instrumentation.

## Guardrails carried by this chapter

- Educational description of a research corpus only. This chapter contains **no clinical or medical
  advice and no treatment recommendations**.
- The ground truth and data shown here are **provisional**.
- Corpus statements reproduced from the registry are **not hand-verified**; they are quoted as data
  fields, not endorsed as fact.

## What an ID card is

A substance ID card in the FMH Digital Identity Cards registry is a compact, structured summary of
one substance's footprint in the machine-extracted corpus. It does not tell a reader what to take or
how to treat anything. It tells a reader **what the registry recorded**, how much support was found,
and which associations are worth inspecting in the underlying cases.

This chapter reads one card — dried ginger (干姜, *ganjiang*) — field by field. Every value below is
taken verbatim from `data/substances.json`, where dried ginger is entry 3 in the array.

## Worked example: dried ginger (干姜)

### 1. Identity fields

| Field | Value | What it means |
|---|---|---|
| `item_zh` | 干姜 | The Chinese headword used as the registry key. |
| `name_en` | dried ginger | The English common name filled for international readers. |
| `pinyin` | ganjiang | Hanyu pinyin without tone marks. |

The headword is the anchor: aliases, symptom pairs, formulas, and patterns are all attached to this
one entry. Sibling entries are kept separate where the registry treats them as distinct substances —
for example, fresh ginger (生姜, *shengjiang*, Tier A) is its own card, not merged into dried ginger.

### 2. Evidence tier and descriptor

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

### 3. `support_n` — how much support

Value: **177**.

`support_n` is the number of distinct classical cases in which the substance appears. B2 calls it
"support" and defines it as "the number of distinct cases matched to s" — a case that names the
substance twice counts once.
For context, dried ginger sits in Tier A with 177 supporting records; fresh ginger (生姜, *shengjiang*)
has 190, and poria (茯苓, *fuling*, Tier B) has 947. Support count and tier are related but not
identical: the tier is a graded footprint, while `support_n` is the raw count. A high number means
more corpus material to inspect, not stronger clinical proof.

### 4. `alias_names_zh` — aliases and processed forms

Dried ginger has ten recorded aliases:

干姜 (gan jiang); 泡淡生干姜 (pao dan sheng gan jiang); 淡干姜 (dan gan jiang); 炒干姜 (chao gan jiang); 炒淡干姜 (chao dan gan jiang); 炒黄干姜 (chao huang gan jiang); 炮干姜 (pao gan jiang); 生干姜 (sheng gan jiang); 生淡干姜 (sheng dan gan jiang); 蜜炙干姜 (mi zhi gan jiang).

Aliases matter because the corpus uses many historical and processing-specific names. The registry
groups those aliases under one card so that records naming 炒干姜 or 炮干姜 still count toward dried
ginger. The accompanying `note_zh` field records a grouping decision: the 2002 catalogue entry
「生薑（或乾薑）」 lists dried ginger separately, and processed ginger (炮薑) and ginger charcoal
(薑炭) were not merged in. Notes like this are the audit trail for what was and was not combined.

### 5. `top_symptom_pairs` — symptoms, lift, and n

Each card lists its top symptom pairs. Each pair carries the symptom term (`symptom_zh`), an
association score (`lift`), a supporting count (`n`), and optionally a formula (`formula_zh`) with a
short basis sentence (`basis_zh`). For dried ginger the four pairs are:

| Symptom (`symptom_zh`, with English gloss) | `lift` | `n` | `formula_zh` | `basis_zh` (verbatim, not hand-verified) |
|---|---|---|---|---|
| 嘔吐 (vomiting) | 8.37 | 19 | 理中丸 (li zhong wan, "Center-Regulating Pill") | 理中丸中干姜能温中散寒，止呕止泻，用于治疗呕吐。 — English (draft translation of the registry sentence, not advice): "In Li Zhong Wan, Gan Jiang can warm the middle and disperse cold, stop vomiting and stop diarrhea, and is used to treat vomiting." |
| 腹痛 (abdominal pain) | 5.51 | 25 | 四逆汤 (si ni tang, "Four Reversal Decoction") | 四逆汤中干姜温中散寒，以治腹痛 — English (draft translation of the registry sentence, not advice): "In Si Ni Tang, Gan Jiang warms the middle and disperses cold, to treat abdominal pain" |
| 不得臥 (cannot lie down to sleep)* | 3.97 | 9 | 干姜人参汤 (gan jiang ren shen tang, "Dried Ginger and Ginseng Decoction") | 干姜味辛，性温，能温中止呕，散寒止痛，故可用于治疗不得卧。 — English (draft translation of the registry sentence, not advice): "Gan Jiang is pungent in flavor and warm in nature, can warm the middle and stop vomiting, disperse cold and stop pain; therefore it can be used to treat inability to lie down." |
| 不欲飲食 (poor appetite) | 3.08 | 7 | — | — |

The English glosses in parentheses are reading aids, not clinical terminology. Where B2 has a
published rendering, the gloss in the table is B2's own; a gloss marked * is a proposed
translation with no published source and awaits expert sign-off. The full glossary for the
registry's sixteen symptom terms opens Chapter 3.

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

### 6. `top_formulas_zh` — associated formulas

Dried ginger's card lists four top formulas: 生姜泻心汤 (sheng jiang xie xin tang, "Fresh Ginger Heart-Draining Decoction"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 都气丸 (du qi wan, "Qi-Holding Pill"); 香砂枳术丸 (xiang sha zhi zhu wan, "Costusroot, Amomum, Immature Orange and Atractylodes Pill").

These are the formulas most frequently associated with the substance in the extracted records. The
list is a reading aid: it points to the formulas and cases a learner can examine next. It is raw
frequency-style summary data, not a prescribing list.

### 7. `top_patterns_zh` — associated patterns

The card lists: 证型 (zheng xing, "pattern type"); 痰饮内阻 (tan yin nei zu, "internal obstruction of phlegm-rheum"); 阳气欲尽，浊阴冲逆 (yang qi yu jin zhuo yin chong ni, "yang qi about to be exhausted, turbid yin rushing upward"); 肝胃同治 (gan wei tong zhi, "liver and stomach treated together").

Pattern fields summarize the pattern labels attached to associated cases. Some entries are generic
placeholders produced during extraction (for example, 证型 or 证型未提及 rather than a named
pattern); others carry a specific phrase from the source record. A reader should expect this mixture
in a machine-extracted corpus and treat each phrase as an unverified pointer back to the source case.

### 8. `caution_zh`, `note_zh`, and `source`

- For dried ginger, `caution_zh` is empty: the card records no caution string for this entry.
- `note_zh` is present and documents the catalogue/merging decision described in section 4.
- `source` stamps provenance: `FMH Digital Identity Cards v1 embedded registry (site apps/idcards),
  extracted 2026-12-16`.

Caution strings, where a card carries them, are registry annotations reproduced for completeness.
They are **not** medical advice or dosing guidance.

## Reading checklist

1. Read `item_zh`, `name_en`, and `pinyin` to fix the substance's identity.
2. Read `tier` with its bilingual descriptor to place the evidence band.
3. Read `support_n` to see how much corpus material stands behind the card.
4. Inspect `alias_names_zh` and `note_zh` to see what was merged or excluded.
5. Read `top_symptom_pairs` as (symptom, lift, n) triples; check `formula_zh` and `basis_zh` where present.
6. Read `top_formulas_zh` and `top_patterns_zh` as pointers into the cases.
7. Keep the labels in view: provisional data, **not hand-verified** corpus statements, and no
   clinical or treatment advice.

> Guardrail carried by every chapter: this volume teaches the domain; audit/benchmark material
> appears only where the source asset requires it, labeled as instrumentation.
