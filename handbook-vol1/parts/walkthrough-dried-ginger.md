# One substance, end to end: dried ginger

*This walkthrough uses only what is already in this book, plus one real case record from the
corpus file. Nothing in it is medical advice.*

This page follows one substance from the list, to its grade, to its card, to one case record, and
ends with what you can and cannot conclude. The card itself is read field by field in Chapter 3.

### Step 1 — The list

Dried ginger (干姜, *ganjiang*) is one of the 102 substances on China's food–medicine homology
list. Fresh ginger (生姜, *shengjiang*) is a separate entry with its own card. Being on the list
means the substance is admitted for food use. It says nothing about how much recorded experience
stands behind it.

### Step 2 — The grade

Dried ginger is **grade A**. The rule for A is: at least 30 cases **and** at least 3 "registry
pairs". Dried ginger has 177 cases and 4 pairs shown on its card, so it passes both conditions
with room to spare.

Check that against the grade's meaning. "A" does not mean dried ginger works, or is safe, or is
more valuable than another substance. It means: widely recorded, with a concentrated symptom
pattern.

### Step 3 — The count behind the grade

**Support: 177.** This is the number of distinct case records, out of 4,259, in which dried ginger
is named. A record naming it twice counts once.

The registry merges historical and processed names under one card — ten aliases in all, such as
炒干姜 (chao ganjiang, stir-fried dried ginger) and 炮干姜 (pao ganjiang, blast-fried dried ginger) —
so that records using those names still count.

For comparison: fresh ginger has 190 cases and poria (茯苓, *fuling*) has 947 and is grade B. More cases does not mean grade A.

### Step 4 — The symptom pairs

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

### Step 5 — The formulas and patterns

The card's field for the formulas most often associated with dried ginger lists four: 生姜泻心汤 (*Sheng Jiang Xie Xin Tang*, "Fresh Ginger Heart-Draining Decoction"), 温胆汤 (*Wen Dan Tang*, "Gallbladder-Warming Decoction"), 都气丸 (*Du Qi Wan*, "Qi-Holding Pill") and 香砂枳术丸 (*Xiang Sha Zhi Zhu Wan*, "Costusroot, Amomum, Immature Orange and Atractylodes Pill"). Separately, the symptom-pair table attaches a formula to two of its four pairs: 理中丸 (*Li Zhong Wan*, "Center-Regulating Pill") with vomiting, and 四逆汤 (*Si Ni Tang*, "Four Reversal Decoction") with abdominal pain. The card also lists the traditional patterns attached to those cases.

These are pointers. They tell a learner where to look next. They are not a prescribing list, and
some entries are placeholders left by the extraction program rather than real patterns.

### Step 6 — One real case record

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

### Step 7 — What is not in the record

Look at what the row does **not** contain:

- **No dose.** Six herbs are named; the amounts are not.
- **No outcome.** The record says what was prescribed, not what happened to the patient.
- **No confirmation by hand.** The row was extracted by machine. In the audit, about 82 percent of
  cases were free of extraction error; this row has not been individually checked against the book
  it came from.

### Step 8 — What you can and cannot conclude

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

### One loose end, reported as found

A plain text search of the corpus file for the two characters 干姜 finds **186** rows. The
registry's support for dried ginger is **177**. The difference is expected to come from the
matching rules (which names and processed forms are counted or merged — see the card's note), but
it has **not** been traced row by row. It is recorded here because a reader who counts will find
it, and an unexplained gap is worse than a stated one.

### Try it yourself

- Open the card of another grade A substance in the Reference catalogue. Find its support count
  and its pairs. Which pair has the largest count behind it? Which has the highest lift? Are they
  the same one?
- Licorice (甘草, *gancao*) is named in 912 cases and is grade B. Using Step 4 and the guide to
  numbers, explain why.
- Pick a grade D substance. From Chapter 2, what are the three possible reasons it might have no
  records, and which of them could be fixed by reading more books?
