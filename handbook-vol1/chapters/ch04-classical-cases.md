# Ch. — Classical cases: what the 4,259 structured cases look like

> status: DRAFT — compiled from the case corpus (v65) + parent handbook Ch.2/6 + B2; awaiting expert review (owner: domain window; bilingual QA + publication: International Division)

## Locked sources

- B2 registry
- Sample case translations TO COMPILE by domain window

## Beats (suggested structure)

- From classical text to structured record: the extraction path
- Two or three fully translated sample cases
- What 'support' (sup) counts, and what it does not

Guardrail that applies to every chapter: this volume teaches the domain; audit/benchmark material
appears only where the source asset requires it, labeled as instrumentation.

## From a case record to a structured row

A case book is a doctor's record of patients. In this corpus each consultation has been turned
into a row with six parts, and the evidence grades of Chapters 2, 3 and 5 are counts over those columns (Handbook Ch.2 §2.1):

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

## The corpus at a glance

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

## Three sample cases, translated

The three rows below are reproduced verbatim from the source pack, field by field: book,
symptoms, pulse, pattern, formula, herbs. The English after each row is a literal rendering, not
a diagnosis. Every herb is given with its Chinese name, its pinyin and a standard English
name; every formula with its Chinese name, pinyin and a literal name.

Translations below are machine drafts and have not yet been reviewed by an expert; the Chinese
row is the record of reference.

### Sample 1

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

### Sample 2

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

### Sample 3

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

## What "support" counts, and what it does not

For a given substance, its **support** is the number of distinct cases matched to it (B2 §2.3).
Case-level deduplication applies: a case that mentions the same substance twice counts once, so
support measures distinct consultations rather than how verbose any single case is (B2 §2.3). A
support count is therefore a statement about the written record — how often a substance occurs
in matched cases — and not a statement about effect.

Support also cannot reach past the columns it is built from. The corpus records herb lists but
not dosage, so two prescriptions with the same herbs and different doses are indistinguishable
(Handbook Ch.6 §6.3). It records what was prescribed, not what happened, because the outcome
column (转归) is not systematically present in classical case books (Handbook Ch.6 §6.4).

## Closing caution

These cases are historical records of what was prescribed. They are not evidence that any
treatment worked, and nothing in this chapter is medical advice. The corpus records
prescriptions but not dosage (Handbook Ch.6 §6.3), and what was prescribed but not what happened
(Handbook Ch.6 §6.4); a count of cases is a count of records, and should be read that way.

