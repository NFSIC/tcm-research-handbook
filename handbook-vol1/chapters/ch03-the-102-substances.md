# Ch. 3 — The 102 substances, grouped by tier

> status: DRAFT (owner: domain window; bilingual QA + publication: International Division)

## Locked source

- `../data/substances.json` (102 entries; tiers 21 A / 51 B / 17 C / 13 D)

Guardrail that applies to every chapter: this volume teaches the domain; audit/benchmark material
appears only where the source asset requires it, labeled as instrumentation.

## Guardrails carried by this chapter

- Educational description of a research corpus only. This chapter contains **no clinical or medical
  advice and no treatment recommendations**.
- The data are **provisional**; corpus statements are **not hand-verified**.
- Monographs are compiled strictly from `data/substances.json`; Chinese field values are reproduced
  verbatim from the registry, and no external claims are added.
- Grouping decision (domain window): monographs are grouped by evidence tier A → B → C → D, in
  registry array order within each tier. The tier is a band of historical evidence, not a ranking
  of value or usefulness (see Chapter 5).
- Entries whose English name is flagged uncertain carry `"confidence": "review"` in the JSON and a
  visible ⚠ marker below.

## How to read a monograph

Each monograph gives the English common name, pinyin, and Chinese headword (`item_zh`), followed by
the evidence tier and descriptor, `support_n`, recorded aliases, top symptom pairs (`symptom_zh`,
`lift`, `n`, and optional `formula_zh` / `basis_zh`), top formulas, top patterns, and any recorded
caution or note string. Symptom pairs and rationale sentences are machine-extracted corpus
statements, **not hand-verified**; they are listed for study of the corpus, not as advice.

Three limits of the card data, stated once here:

- **At most four symptom pairs per substance.** The ID-card registry stores the top four pairs at
  most, so a card cannot show how many pairs a substance has in total. Where preprint B2 lists
  more (for example five for kudzu root, 葛根, in its Table 2), the card shows only four.
- **Formula names, patterns, aliases, notes and cautions are given in Chinese only.** They are
  reproduced as the registry stores them and have not been translated; the caution strings
  (`caution_zh`) in particular are safety-relevant and should be read with Chinese help or with
  the registry app. Symptom terms are glossed in the table below.
- **Two Chinese scripts appear.** Headwords and most fields are in simplified characters; the
  registry's own descriptors and the symptom terms are in traditional characters. Both are kept
  as stored.

## Symptom gloss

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

## Tier A — evidenced fingerprint (實證指紋) — 21 substances

### A01. fresh ginger (生姜, shengjiang)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 190
- **Aliases (alias_names_zh):** 以干姜易生姜; 煨生姜; 生姜; 老生姜; 连皮生姜; 鲜生姜
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.9, n 19; formula `桂枝汤`; basis: "桂枝汤中生姜可温中止呕，适用于腹痛症状。"
  - `嘔吐` (vomiting) — lift 3.69, n 9
  - `頭痛` (headache) — lift 3.08, n 15; formula `桂枝汤`; basis: "桂枝汤方中生姜温中止呕，散寒解表，头痛为外感风寒所致，生姜可解头痛"
- **Top formulas (top_formulas_zh):** 小建中汤; 小柴胡汤; 桂枝汤; 温胆汤
- **Top patterns (top_patterns_zh):** 证型未提及; 证型; 痰饮内阻; 积痰郁滞于肺

### A02. donkey-hide gelatin (阿胶, ejiao)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 178
- **Aliases (alias_names_zh):** 上清阿胶; 清阿胶; 炒阿胶; 生阿胶; 盐水炒阿胶; 真二泉阿胶; 真阿胶; 蛤粉拌炒真阿胶; 蛤粉炒阿胶; 阿胶
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.94, n 18; formula `无`; basis: "阿胶在伤寒论中主要用于治疗血虚，如血虚发热、血虚腹痛等，与头痛症状无直接对应关系。"
  - `嘔吐` (vomiting) — lift 3.07, n 7
  - `不得臥` (cannot lie down to sleep)* — lift 3.07, n 7; formula `无`; basis: "无"
- **Top formulas (top_formulas_zh):** 紫雪丹; 小半夏汤; 桂苓五味甘草汤; 黄连阿胶汤
- **Top patterns (top_patterns_zh):** 证型; 肝风; 肝郁脾虚; 阴液亏耗，血不养筋，血虚生热，筋热则酸，络热则痛

### A03. dried ginger (干姜, ganjiang)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 177
- **Aliases (alias_names_zh):** 干姜; 泡淡生干姜; 淡干姜; 炒干姜; 炒淡干姜; 炒黄干姜; 炮干姜; 生干姜; 生淡干姜; 蜜炙干姜
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 8.37, n 19; formula `理中丸`; basis: "理中丸中干姜能温中散寒，止呕止泻，用于治疗呕吐。"
  - `腹痛` (abdominal pain) — lift 5.51, n 25; formula `四逆汤`; basis: "四逆汤中干姜温中散寒，以治腹痛"
  - `不得臥` (cannot lie down to sleep)* — lift 3.97, n 9; formula `干姜人参汤`; basis: "干姜味辛，性温，能温中止呕，散寒止痛，故可用于治疗不得卧。"
  - `不欲飲食` (poor appetite) — lift 3.08, n 7
- **Top formulas (top_formulas_zh):** 生姜泻心汤; 温胆汤; 都气丸; 香砂枳术丸
- **Top patterns (top_patterns_zh):** 证型; 痰饮内阻; 阳气欲尽，浊阴冲逆; 肝胃同治
- **Note (note_zh):** 2002 目錄「生薑（或乾薑）」之乾薑分列;炮薑/薑炭未併入

### A04. peach kernel (桃仁, taoren)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 168
- **Aliases (alias_names_zh):** 单桃仁; 杏桃仁; 桃仁; 炒桃仁; 熟桃仁; 生桃仁; 研桃仁; 胡桃仁
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.71, n 16; formula `桃核承气汤`; basis: "桃仁苦甘平，破血行瘀，腹痛因瘀血所致，桃仁可活血化瘀"
  - `不欲飲食` (poor appetite) — lift 3.25, n 7; formula `桃核承气汤`; basis: "桃仁苦甘平，破血行瘀，不欲饮食因瘀血所致，桃仁可活血化瘀"
  - `嘔吐` (vomiting) — lift 3.25, n 7
- **Top formulas (top_formulas_zh):** 千金苇茎汤; 栀子豉汤; 真武汤; 二陈汤加芩、连、白术、桃仁、郁李仁、泽泻
- **Top patterns (top_patterns_zh):** 证型未提及; 肺痈; 证型; 瘀血
- **Caution (caution_zh):** 孕婦禁用(活血逐瘀)

### A05. cinnamon bark (肉桂, rougui)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 131
- **Aliases (alias_names_zh):** 上官桂; 上桂心; 上肉桂; 去皮浓肉桂; 官桂; 桂心; 肉桂; 肉桂心
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 6.85, n 23
  - `不欲飲食` (poor appetite) — lift 3.57, n 6
  - `不得臥` (cannot lie down to sleep)* — lift 3.57, n 6
  - `嘔吐` (vomiting) — lift 3.57, n 6
- **Top formulas (top_formulas_zh):** 真武汤; 生鹿角; 川芎 当归 肉桂 生艾 小茴 茯苓 生香附 南山楂 益母膏丸; 八味丸
- **Top patterns (top_patterns_zh):** 证型; 气虚; 虚寒; 证型未提及
- **Caution (caution_zh):** 孕婦慎用

### A06. Chinese flowering quince fruit (木瓜, mugua) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 109
- **Aliases (alias_names_zh):** 宣州木瓜; 宣木瓜; 木瓜; 炒宣木瓜; 炒木瓜; 陈木瓜
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 6.44, n 18
  - `心悸` (palpitations)* — lift 4.29, n 12
  - `不得臥` (cannot lie down to sleep)* — lift 4.29, n 6
  - `不欲飲食` (poor appetite) — lift 3.58, n 5
- **Top formulas (top_formulas_zh):** 方名或空; 桂苓五味甘草汤; 蚕矢汤; 人参 茯苓 木瓜 炒乌梅 赤石脂 余粮石
- **Top patterns (top_patterns_zh):** 证型; 少阴阳虚; 肝风胃虚; 暑湿

### A07. germinated barley (麦芽, maiya)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 103
- **Aliases (alias_names_zh):** 大麦芽; 淮麦芽; 炒熟麦芽; 炒谷麦芽; 炒麦芽; 焦谷麦芽; 焦麦芽; 谷麦芽; 麦芽
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 6.06, n 8
  - `腹痛` (abdominal pain) — lift 4.54, n 12
  - `嘔吐` (vomiting) — lift 3.79, n 5
- **Top formulas (top_formulas_zh):** 六君子汤; 桂七味丸; 二陈汤; 六味去萸加 豆皮
- **Top patterns (top_patterns_zh):** 证型; 心肾不交; 肝胃同治; 督脉空虚

### A08. fragrant Solomon's seal rhizome (玉竹, yuzhu)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 88
- **Aliases (alias_names_zh):** 囫囵大葳蕤; 壮玉竹; 整玉竹; 桂枝汤加玉竹; 炒玉竹; 炒香玉竹; 玉竹; 生玉竹; 肥玉竹; 葳蕤
- **Top symptom pairs (top_symptom_pairs):**
  - `心悸` (palpitations)* — lift 5.76, n 13
  - `不欲飲食` (poor appetite) — lift 4.43, n 5
  - `心中煩` (inner vexation)* — lift 3.55, n 4
  - `咽乾` (dry throat)* — lift 3.55, n 4
- **Top formulas (top_formulas_zh):** 真武丸; 真武汤; 方名或空; 温胆汤
- **Top patterns (top_patterns_zh):** 证型; 阴亏; 阴液亏耗，虚火上炎; 寒邪

### A09. chrysanthemum flower (菊花, juhua)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 87
- **Aliases (alias_names_zh):** 干菊花; 杭菊花; 池菊花; 浙菊花; 滁菊花; 炒菊花; 甘菊花; 白菊花; 茶菊花; 菊花
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 9.41, n 21
  - `頭眩` (dizziness or vertigo)* — lift 3.59, n 4
  - `嘔吐` (vomiting) — lift 3.59, n 4
- **Top formulas (top_formulas_zh):** 辛以散之，凉以清之; 辛凉解散，清泄厥少; 壮水柔肝，以熄风火; 天麻 钩藤 菊花 橘红 半夏曲 茯苓 山栀 花粉
- **Top patterns (top_patterns_zh):** 肝风; 风邪客于阳明之经; 阴分本亏，风邪化热; 肝阳化火，上扰清空
- **Note (note_zh):** 杭菊/甘菊/黃甘菊屬級合併

### A10. kudzu root (葛根, gegen)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 85
- **Aliases (alias_names_zh):** 煨葛根; 粉葛根; 葛根
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 22.02, n 24; formula `葛根汤`; basis: "葛根味甘辛平，主消渴，止呕吐，利小便，故能解肌发表，升津液而止口燥渴。"
  - `嘔吐` (vomiting) — lift 7.34, n 8; formula `葛根汤`; basis: "葛根甘辛，能解肌发表，升阳止泻，故用葛根以止吐。"
  - `頭痛` (headache) — lift 5.51, n 12; formula `葛根汤`; basis: "葛根汤中葛根解肌发表，以治头痛"
  - `不欲飲食` (poor appetite) — lift 5.51, n 6; formula `葛根汤`; basis: "葛根甘辛，能解肌发表，升阳止泻，故用葛根以治不欲饮食。"
- **Top formulas (top_formulas_zh):** 小柴胡汤; 端本丸; 辛以散之，凉以清之; 二陈汤
- **Top patterns (top_patterns_zh):** 三阳合病; 桂枝羚羊; 风邪客于阳明之经; 脾气弱，饮食不消

### A11. gastrodia rhizome (天麻, tianma)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 81
- **Aliases (alias_names_zh):** 天麻; 明天麻; 煨天麻; 煨明天麻
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 6.74, n 7
  - `頭眩` (dizziness or vertigo)* — lift 5.78, n 6
  - `頭痛` (headache) — lift 4.81, n 10
- **Top formulas (top_formulas_zh):** 柔肝潜阳， 和胃化痰; 天麻 钩藤 菊花 橘红 半夏曲 茯苓 山栀 花粉; 二陈加术白蒺藜钩藤天麻; 明天麻 白蒺藜 桂枝木 半夏 橘红 茯苓 苡仁 炙草
- **Top patterns (top_patterns_zh):** 阴虚风热; 风热之邪，干于上焦气分; （肝肾虚内风动）; 痰火风在上

### A12. patchouli herb (藿香, huoxiang) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 75
- **Aliases (alias_names_zh):** 广藿香; 藿香; 鲜藿香
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 7.28, n 7
  - `腹痛` (abdominal pain) — lift 5.2, n 10
  - `頭痛` (headache) — lift 5.2, n 10
  - `四肢厥冷` (cold extremities)* — lift 3.12, n 3
- **Top formulas (top_formulas_zh):** 藿香正气散; 苦辛寒法; 六君子汤; 人参 藿香 炒浓朴 木瓜 川连 茯苓 炒扁豆 泽泻 章
- **Top patterns (top_patterns_zh):** 证型; 湿热; 暑湿; 湿温

### A13. white hyacinth bean (白扁豆, baibiandou)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 74
- **Aliases (alias_names_zh):** 扁豆; 炒扁豆; 生扁豆; 生白扁豆; 白扁豆
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 4.22, n 4
  - `嘔吐` (vomiting) — lift 4.22, n 4
  - `心中煩` (inner vexation)* — lift 3.16, n 3
- **Top formulas (top_formulas_zh):** 六君子汤; 方名或空; 人参 藿香 炒浓朴 木瓜 川连 茯苓 炒扁豆 泽泻 章; 紫雪丹
- **Top patterns (top_patterns_zh):** 证型; 疏补中焦; 三焦俱损; 暑厥

### A14. fennel fruit (小茴香, xiaohuixiang)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 62
- **Aliases (alias_names_zh):** 大茴香; 小茴香; 炒小茴香; 炒焦小茴香; 炒黑小茴香; 舶茴香; 茴香
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 6.29, n 5
  - `腹痛` (abdominal pain) — lift 4.4, n 7
  - `不得臥` (cannot lie down to sleep)* — lift 3.77, n 3
  - `心悸` (palpitations)* — lift 3.15, n 5
- **Top formulas (top_formulas_zh):** 真武丸; 补中益气汤; 苦辛通法; 和阳明兼驱浊阴法
- **Top patterns (top_patterns_zh):** 证型未提及; 证型; 疏补中焦; 冲脉袭受寒邪
- **Note (note_zh):** 「茴香」7 案未細分者歸小茴香

### A15. lotus seed (莲子, lianzi)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 62
- **Aliases (alias_names_zh):** 建莲子; 建莲肉; 新鲜粗莲子; 旱莲子; 湘莲子; 湘莲肉; 石壳莲肉; 石莲子; 石莲肉; 莲子
- **Top symptom pairs (top_symptom_pairs):**
  - `咽乾` (dry throat)* — lift 5.03, n 4
  - `腹痛` (abdominal pain) — lift 4.4, n 7
  - `不欲飲食` (poor appetite) — lift 3.77, n 3
  - `心悸` (palpitations)* — lift 3.15, n 5
- **Top formulas (top_formulas_zh):** 补中益气汤; 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜; 方名或空; 鲜省头草 鲜莲子 茯神 大麦仁 川斛 炒知母
- **Top patterns (top_patterns_zh):** 疏补中焦; 证型; 三焦俱损; 湿热气虚下陷

### A16. fermented soybean (淡豆豉, dandouchi)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 59
- **Aliases (alias_names_zh):** 淡豆豉; 炒豆豉; 豆豉; 香豆豉
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 6.61, n 10
  - `煩躁` (irritability and restlessness)* — lift 6.61, n 5
  - `口燥渴` (dry-mouth-thirst) — lift 5.29, n 4
  - `心下痞` (epigastric stuffiness)* — lift 3.08, n 7
- **Top formulas (top_formulas_zh):** 化邪法; 苓桂术姜汤; 汗解化滞方; 疏达伏邪，化痰滞
- **Top patterns (top_patterns_zh):** 风伤卫; 寒邪兼湿; 风温; 阳证阴脉

### A17. euryale seed (芡实, qianshi)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 54
- **Aliases (alias_names_zh):** 剪芡实; 杜芡实; 芡实; 鲜芡实
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.61, n 5
  - `心悸` (palpitations)* — lift 3.61, n 5
  - `頭痛` (headache) — lift 3.61, n 5
- **Top formulas (top_formulas_zh):** 六味丸; 仿金实无声议治; 温胆汤; 当归桂枝汤去芍加茯苓
- **Top patterns (top_patterns_zh):** 三焦俱损; 心肾不交; 阴虚; 阴虚阳动

### A18. smoked plum (乌梅, wumei)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 51
- **Aliases (alias_names_zh):** 乌梅; 炒乌梅; 炙乌梅
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 7.65, n 5; formula `乌梅丸`; basis: "乌梅味酸，能安蛔，又能止吐，故用乌梅以止吐逆。"
  - `口燥渴` (dry-mouth-thirst) — lift 6.12, n 4
  - `腹痛` (abdominal pain) — lift 5.35, n 7; formula `乌梅丸`; basis: "乌梅酸涩收敛，可安蛔止痛，适用于腹痛、呕吐等症状。"
  - `不欲飲食` (poor appetite) — lift 4.59, n 3
- **Top formulas (top_formulas_zh):** 补中益气汤; 六君子汤; 人参 茯苓 木瓜 炒乌梅 赤石脂 余粮石; 人参 川连 黄芩 藿香梗 广皮 生白芍 乌梅
- **Top patterns (top_patterns_zh):** 证型; 三阴疟; 湿热气虚下陷; 气虚下陷

### A19. hemp seed (火麻仁, huomaren)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 50
- **Aliases (alias_names_zh):** 大麻仁; 火麻仁; 麻仁; 麻子仁
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 6.24, n 8
  - `便秘` (constipation)* — lift 5.46, n 7
  - `嘔吐` (vomiting) — lift 4.68, n 3
- **Top formulas (top_formulas_zh):** 紫雪丹; 鲜生地 麦冬 知母 竹叶心 火麻仁 银花; 复脉法; 定风珠
- **Top patterns (top_patterns_zh):** 邪少虚多; 邪毒深居血分; 厥阴头痛; 肝风鸱张，阳盛并于上，阳火有余，小肠火腑，痰亦因之而降，会厌庶可得利，阳升阴络，机不灵，颊肿，客气，心体之虚，心用之强，间日举发，卯中乙木盛时，风木司天，木火相煽，咳嗽痰块，形貌怯弱，色白而嫩，脉亦不壮

### A20. sharpleaf galangal fruit (益智仁, yizhiren) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 49
- **Aliases (alias_names_zh):** 煨益智仁; 生益智仁; 益智仁
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 6.37, n 8
  - `不得臥` (cannot lie down to sleep)* — lift 6.37, n 4
  - `心悸` (palpitations)* — lift 4.78, n 6
  - `嘔吐` (vomiting) — lift 4.78, n 3
- **Top formulas (top_formulas_zh):** 既济丹; 通补脏腑之阳法; 黄土汤; 汤药
- **Top patterns (top_patterns_zh):** 证型; 脾胃虚腑气不和; 阳虚损症; 小肠寒湿

### A21. clove (丁香, dingxiang)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 34
- **Aliases (alias_names_zh):** 丁香; 公丁香; 母丁香
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 9.18, n 4
  - `腹痛` (abdominal pain) — lift 4.59, n 4
  - `脈微` (faint pulse)* — lift 3.44, n 3
- **Top formulas (top_formulas_zh):** 通补脏腑之阳法; 温络法; 桂苓五味甘草汤加胡桃肉; 小半夏汤
- **Top patterns (top_patterns_zh):** 阳虚损症; 宜急温之，兼与行太阴之湿; 燥金感后，所伤者阳气; 金来克木，木受病，未有不克土者

## Tier B — preliminary fingerprint (初步指紋) — 51 substances

### B01. poria (茯苓, fuling)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 947
- **Aliases (alias_names_zh):** 云白茯苓; 云苓; 云茯苓; 土茯苓; 块茯苓; 大茯苓; 小建中汤去姜.加茯苓; 带皮茯苓; 朱茯苓; 浙茯苓
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 3.62, n 44; formula `无`; basis: "茯苓在伤寒论中主要用于治疗太阳病，如太阳中风、太阳伤寒等，与呕吐症状无直接对应关系。"
- **Top formulas (top_formulas_zh):** 小建中汤; 六君子汤; 真武汤; 补中益气汤
- **Top patterns (top_patterns_zh):** 证型; 证型未提及; 疏补中焦; 湿热

### B02. licorice root (甘草, gancao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 912
- **Aliases (alias_names_zh):** 不去节甘草; 土炒粉草; 大甘草; 水炙黑小甘草; 清炙甘草; 清炙草; 炙甘草; 炙草; 炙黑甘草; 甘草
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 3.25, n 38; formula `甘草汤`; basis: "甘草甘平，能生津止渴，适用于口燥渴等症。"
- **Top formulas (top_formulas_zh):** 小建中汤; 玉女煎; 补中益气汤; 羚羊角散
- **Top patterns (top_patterns_zh):** 证型; 证型未提及; 肺痈; 风温

### B03. Chinese angelica root (当归, danggui)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 584
- **Aliases (alias_names_zh):** 全当归; 净归身; 土炒当归; 小茴香拌炒当归; 归身; 当归; 当归尾; 当归身; 炒全当归; 炒归身
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.87, n 58; formula `当归芍药散`; basis: "当归养血调经，腹痛为血虚所致"
- **Top formulas (top_formulas_zh):** 六君子汤; 小续命汤加减; 二陈汤; 补中益气汤
- **Top patterns (top_patterns_zh):** 证型; 证型未提及; 乳岩; 阳虚痰阻
- **Note (note_zh):** 2019 年公告新增;歸身/歸尾同基原併入

### B04. apricot kernel (杏仁, xingren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 503
- **Aliases (alias_names_zh):** 不去皮尖杏仁; 光杏仁; 叭哒杏仁; 大杏仁; 带皮杏仁; 扁杏仁; 杏仁; 泡白杏仁; 炒杏仁; 甜杏仁
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.41, n 44; formula `麻黄汤`; basis: "杏仁与麻黄同用，杏仁可降气平喘，头痛因肺气不宣所致，杏仁主之。"
- **Top formulas (top_formulas_zh):** 都气丸; 温胆汤; 栀子豉汤; 未提及
- **Top patterns (top_patterns_zh):** 证型; 风温; 温邪; 风温外袭肺卫
- **Caution (caution_zh):** 嬰幼兒及苦杏仁苷敏感者遵醫囑

### B05. tangerine peel (橘皮, jupi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 402
- **Aliases (alias_names_zh):** 上陈皮; 加陈皮; 参贝陈皮; 土炒陈皮; 带白陈皮; 广橘皮; 广陈皮; 梨汁制陈皮; 橘皮; 炒陈皮
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 4.75, n 49
  - `嘔吐` (vomiting) — lift 4.27, n 22
- **Top formulas (top_formulas_zh):** 六君子汤; 黄土汤; 补中益气汤; 清暑益气汤例而增减之，以人参二钱或三钱，白术、白芍、麦门冬、茯苓各一钱，生地、当归身各八分，黄柏、知母、陈皮、神曲各七分，甘草五分
- **Top patterns (top_patterns_zh):** 证型未提及; 证型; 脾气弱，饮食不消; 气虚

### B06. platycodon root (桔梗, jiegeng)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 352
- **Aliases (alias_names_zh):** 桔梗; 甜桔梗; 白桔梗; 苦桔梗; 草桔梗
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.66, n 33; formula `桔梗汤`; basis: "桔梗汤中桔梗可宣肺利咽，治疗头痛"
  - `口燥渴` (dry-mouth-thirst) — lift 3.55, n 16; formula `桔梗汤`; basis: "桔梗汤中桔梗开肺气，肺气开则津液上承，口燥渴自愈。"
- **Top formulas (top_formulas_zh):** 代赈普济散; 羚羊角散; 千金苇茎汤; 二陈汤
- **Top patterns (top_patterns_zh):** 证型; 肺痈; 风温; 少阳阳明之热毒

### B07. coix seed (薏苡仁, yiyiren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 333
- **Aliases (alias_names_zh):** 炒米仁; 炒苡仁; 焦苡仁; 生熟米仁; 生熟苡仁; 生米仁; 生苡仁; 米仁; 苡仁; 苡米仁
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 3.05, n 13
- **Top formulas (top_formulas_zh):** 六君子汤; 千金苇茎汤; 未提及; 苦辛通法
- **Top patterns (top_patterns_zh):** 证型; 肺痈; 疏补中焦; 肺痿
- **Caution (caution_zh):** 孕婦慎用

### B08. red tangerine peel (橘红, juhong) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 315
- **Aliases (alias_names_zh):** 广橘红; 橘红; 浓橘红; 炙橘红; 盐水炒橘红; 盐水炙橘红; 薄橘红; 蜜水炒橘红; 蜜炒橘红; 蜜炙橘红
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 3.47, n 14
  - `心悸` (palpitations)* — lift 3.22, n 26
- **Top formulas (top_formulas_zh):** 都气丸; 真武汤; 二诊方; 温胆汤
- **Top patterns (top_patterns_zh):** 证型; 风邪犯肺; 痰火; 积痰郁滞于肺

### B09. mulberry leaf (桑叶, sangye)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 276
- **Aliases (alias_names_zh):** 冬桑叶; 干桑叶; 桑叶; 水炙桑叶; 炙桑叶; 经霜桑叶; 老桑叶; 蜜炙桑叶; 霜桑叶; 鲜桑叶
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 4.8, n 34
- **Top formulas (top_formulas_zh):** 羚羊角散; 玉女煎; 代赈普济散; 真武丸
- **Top patterns (top_patterns_zh):** 风温; 证型; 风温外袭肺卫; 风邪犯肺

### B10. oyster shell (牡蛎, muli)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 267
- **Aliases (alias_names_zh):** 六味汤去萸加牡蛎; 左牡蛎; 左顾牡蛎; 牡蛎; 生左牡蛎; 生牡蛎; 盐水炒牡蛎; 醋牡蛎
- **Top symptom pairs (top_symptom_pairs):**
  - `心悸` (palpitations)* — lift 3.65, n 25; formula `桂枝甘草龙骨牡蛎汤`; basis: "桂枝甘草龙骨牡蛎汤中牡蛎可镇惊安神，治疗心悸"
  - `頭痛` (headache) — lift 3.21, n 22; formula `牡蛎散`; basis: "牡蛎为君药，重镇安神，头痛为肝阳上亢所致，牡蛎能平肝潜阳止痛。"
- **Top formulas (top_formulas_zh):** 桂苓五味甘草汤; 玉女煎; 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜; 紫雪丹
- **Top patterns (top_patterns_zh):** 证型; 防血溢; 甘苦合化阴气法; 肝风

### B11. Dendrobium officinale stem (铁皮石斛, tiepishihu)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 226
- **Aliases (alias_names_zh):** 加细子芩北沙参金石斛; 川石斛; 川金石斛; 整石斛; 真石斛; 石斛; 细川石斛; 金石斛; 金钗川石斛; 钗石斛
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 桂七味丸; 茯苓桂枝五味甘草汤; 桂苓五味甘草汤; 方名或空
- **Top patterns (top_patterns_zh):** 证型; 养肺阴，清阳明; 金水同治; 阴液亏耗，血不养筋，血虚生热，筋热则酸，络热则痛
- **Note (note_zh):** 庫內石斛屬統稱(川石斛/金石斛等),屬級合併

### B12. sour jujube seed (酸枣仁, suanzaoren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 169
- **Aliases (alias_names_zh):** 枣仁; 炒枣仁; 炒酸枣仁; 炙枣仁; 猪胆汁炒酸枣仁; 生枣仁; 红枣仁; 胆汁炒枣仁; 酸枣仁
- **Top symptom pairs (top_symptom_pairs):**
  - `心悸` (palpitations)* — lift 6.69, n 29; formula `酸枣仁汤`; basis: "酸枣仁汤中酸枣仁养心宁神，以治心悸"
  - `不欲飲食` (poor appetite) — lift 3.23, n 7
- **Top formulas (top_formulas_zh):** 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜; 真武丸; 桂苓五味甘草汤; 六君子汤
- **Top patterns (top_patterns_zh):** 证型; 心脾二经不足; 养血柔肝，而潜厥阳; 滋肾水以柔肝木，潜浮阳而安 心神

### B13. honeysuckle flower (金银花, jinyinhua)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 165
- **Aliases (alias_names_zh):** 净银花; 剂银花; 济银花; 炒金银花; 炒银花; 蜜银花; 金银花; 银花
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 代赈普济散; 羚羊角散; 玉女煎; 鲜生地 麦冬 知母 竹叶心 火麻仁 银花
- **Top patterns (top_patterns_zh):** 证型; 少阳阳明之热毒; 风温; 气血两燔

### B14. goji berry (枸杞子, gouqizi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 151
- **Aliases (alias_names_zh):** 杞子; 枸杞; 枸杞子; 炒杞子; 炒甘杞子; 甘杞子
- **Top symptom pairs (top_symptom_pairs):**
  - `頭眩` (dizziness or vertigo)* — lift 3.62, n 7
  - `嘔吐` (vomiting) — lift 3.62, n 7
- **Top formulas (top_formulas_zh):** 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜; 桂七味丸; 真武汤; 炒生地 蔓荆子 黄甘菊 茯苓 炒杞子 冬桑叶 炒丹皮 川斛
- **Top patterns (top_patterns_zh):** 证型; 心脾二经不足; （肝肾虚内风动）; 肝阴虚

### B15. mint herb (薄荷, bohe)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 137
- **Aliases (alias_names_zh):** 炒薄荷; 苏薄荷; 薄荷
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 4.27, n 15
- **Top formulas (top_formulas_zh):** 代赈普济散; 羚羊角散; 辛温解散; 柴胡 薄荷 丹皮 郁金 山栀 神曲 广皮 茯苓 生姜
- **Top patterns (top_patterns_zh):** 风温; 证型; 阳证阴脉; 风邪客于阳位

### B16. Chinese yam (山药, shanyao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 134
- **Aliases (alias_names_zh):** 山药; 干山药; 怀山药; 杯山药; 淮山药; 炒山药; 炒黄山药; 生山药
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 六君子汤; 既济丹; 通补奇经丸; 仿金实无声议治
- **Top patterns (top_patterns_zh):** 证型; 肺肾二经之不足; 养肺阴，清阳明; 证型未提及

### B17. jujube (大枣, dazao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 134
- **Aliases (alias_names_zh):** 大枣; 大红枣; 红枣; 肥大枣; 黑大枣
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 4.07, n 14; formula `小建中汤`; basis: "小建中汤中大枣补中益气，以治腹痛"
  - `嘔吐` (vomiting) — lift 3.49, n 6
- **Top formulas (top_formulas_zh):** 小建中汤; 小柴胡汤; 桂枝汤; 桂枝加附子汤
- **Top patterns (top_patterns_zh):** 证型未提及; 痰饮内阻; 太阳阳明为病; 气血两虚

### B18. villous amomum fruit (砂仁, sharen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 122
- **Aliases (alias_names_zh):** 原砂仁; 原粒砂仁; 大砂仁; 带壳砂仁; 整砂仁; 春砂仁; 炒砂仁; 砂仁; 缩砂仁; 除砂仁
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 6.39, n 20
- **Top formulas (top_formulas_zh):** 六君子汤; 二陈汤; 细子芩 知母 苏梗 砂仁 橘红 当归 生白芍; 苓姜术桂汤
- **Top patterns (top_patterns_zh):** 痰气郁于肝胃之络; 恶阻; 心肾不交; 证型

### B19. codonopsis root (党参, dangshen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 113
- **Aliases (alias_names_zh):** 上党参; 上潞党参; 元米炒西党参; 党参; 奎党参; 文党参; 潞党参; 炒潞党参; 生潞党参; 西党参
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.11, n 9
- **Top formulas (top_formulas_zh):** 六君子汤; 连理汤加味; 小柴胡汤加味; 少阴之阴已伤，阳明之邪不解
- **Top patterns (top_patterns_zh):** 证型; 心脾两虚; 温养脾胃，抑木和中; 正虚邪伏募原，少阳枢机为病

### B20. fresh reed rhizome (鲜芦根, xianlugen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 103
- **Aliases (alias_names_zh):** 姜汁拌芦根; 干芦根; 活水芦根; 活芦根; 白芦根; 芦根; 茅芦根; 鲜活水芦根; 鲜芦根
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.79, n 10
  - `煩躁` (irritability and restlessness)* — lift 3.03, n 4
- **Top formulas (top_formulas_zh):** 千金苇茎汤; 西瓜衣 鲜芦根 苡仁 通草 煎送腊矾丸; 芦根 苡仁 桃仁 丝瓜子 葶苈 大枣; ['麻杏石甘汤', '清音汤', '小建中汤', '理肺', '外台茯苓饮']
- **Top patterns (top_patterns_zh):** 证型; 肺痈; 风温; 上中湿热

### B21. lotus leaf (荷叶, heye)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 68
- **Aliases (alias_names_zh):** 卷心荷叶; 卷荷叶; 嫩荷叶; 干荷叶; 苏薄荷叶; 荷叶; 薄荷叶; 金丝荷叶; 鲜荷叶; 鲜金丝荷叶
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.44, n 6
  - `嘔吐` (vomiting) — lift 3.44, n 3
- **Top formulas (top_formulas_zh):** 辛温解散; 壮水柔肝，以熄风火; 干荷叶 薄荷 象贝 连翘 钩藤 生石膏末; 六味去萸加二至海参湘莲麦冬川斛
- **Top patterns (top_patterns_zh):** 风邪客于阳位; 肝阳化火，上扰清空; 邪毒深居血分; 肝风

### B22. hawthorn fruit (山楂, shanzha)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 67
- **Aliases (alias_names_zh):** 南山楂; 山楂; 炒山楂; 炒黑山楂
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 10.48, n 18
  - `口燥渴` (dry-mouth-thirst) — lift 3.49, n 3
- **Top formulas (top_formulas_zh):** 二陈汤; 川连 芦荟 莱菔子 炒山楂 广皮 川楝子 山栀 浓朴（姜汁炒） 青皮; 川芎 当归 肉桂 生艾 小茴 茯苓 生香附 南山楂 益母膏丸; 四物加乳、没，参、芍补脾，熟地、归身滋肾，黄柏、知母、麦冬清心，山楂、陈皮行滞，人乳、童便出入加减，独参汤，二陈加芩、楂、曲，小承气汤，蜜煎导，大承气汤
- **Top patterns (top_patterns_zh):** 证型未提及; （大便闭郁热燥结）; 愁郁气血滞; 新产恶露瘀滞
- **Caution (caution_zh):** 孕婦慎用

### B23. cornelian cherry fruit (山茱萸, shanzhuyu)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 67
- **Aliases (alias_names_zh):** 山茱萸; 山萸肉; 炒萸肉; 萸肉
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 温胆汤; 枇杷叶 半夏 广橘红 青竹茹 茯苓 白粳米 桑叶 花粉 南沙参 川贝 杏仁 生甘草 熟地 牛膝 紫石英 泽泻 茯苓 川斛 沉香汁 萸肉 熟地 牡蛎 丹皮 山药 茯苓 川斛 泽泻 牛膝 玉竹 南沙参 白花粉 川贝 霍石斛 生甘草 桂枝汤去芍加茯苓杏仁 茯苓桂枝汤去芍加米仁 谷芽 半夏曲 广橘白 茯苓 宣木瓜 煨生姜 薄荷 象贝 桔梗 连轺 花粉 生草 桂苓五味甘草汤加紫衣胡桃肉 熟地 天冬 知母 茯神 麦冬 川斛; 桂苓五味甘草汤加胡桃肉; 六味去萸加 豆皮
- **Top patterns (top_patterns_zh):** 证型; 肺肾二经之不足; 肝阴虚; 肾精损伤，收纳失职

### B24. gardenia fruit (栀子, zhizi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 64
- **Aliases (alias_names_zh):** 姜汁炒栀子; 山栀子; 栀子; 炒黑栀子; 焦栀子
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 8.53, n 7
  - `煩躁` (irritability and restlessness)* — lift 3.66, n 3
- **Top formulas (top_formulas_zh):** 小柴胡汤; 二陈汤; 生津甘露饮子; 四物汤加柴胡、葛根、升麻、甘草、栀子、黄芩、黄柏
- **Top patterns (top_patterns_zh):** 清少阳为主; 燥热之气胜; 伏火; 瘅疟

### B25. cistanche stem (肉苁蓉, roucongrong)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 54
- **Aliases (alias_names_zh):** 咸苁蓉; 干苁蓉; 淡苁蓉; 肉苁蓉; 苁蓉; 鲜苁蓉
- **Top symptom pairs (top_symptom_pairs):**
  - `頭眩` (dizziness or vertigo)* — lift 5.78, n 4
  - `腹痛` (abdominal pain) — lift 3.61, n 5
- **Top formulas (top_formulas_zh):** 温胆汤; 小温中丸; 真武汤; 茯苓桂枝五味甘草汤加胡桃肉
- **Top patterns (top_patterns_zh):** 证型; 中厥; 下焦痿; 心肾不交

### B26. dahurian angelica root (白芷, baizhi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 53
- **Aliases (alias_names_zh):** 白芷; 香白芷
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 5.89, n 4
  - `頭痛` (headache) — lift 5.15, n 7
- **Top formulas (top_formulas_zh):** 通圣散; 升麻汤; 生津甘露饮子; 四物汤加条芩、防风、荆芥、白芷、槐花，橡斗烧灰二钱七分
- **Top patterns (top_patterns_zh):** 证型; 三阳合病; 邪处于中，阳气不司流行; 风中阳明经之表证

### B27. lophatherum herb (淡竹叶, danzhuye)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 43
- **Aliases (alias_names_zh):** 淡竹叶
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 萆、淡竹叶、瞿麦、赤苓、细木通、蓄; 萆、淡竹叶、木通、赤苓、茵陈、海金沙、魏; 真武汤; 桂苓五味甘草汤
- **Top patterns (top_patterns_zh):** 温病; 清少阳为主; （湿热）; 湿热
- **Note (note_zh):** 庫內另見「竹葉」35 案(經典竹葉),基原有別未合併

### B28. fresh cogongrass rhizome (鲜白茅根, xianbaimaogen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 42
- **Aliases (alias_names_zh):** 加茅根; 白茅根; 茅根; 茅根汁; 茅根肉; 鲜茅根
- **Top symptom pairs (top_symptom_pairs):**
  - `煩躁` (irritability and restlessness)* — lift 5.57, n 3
  - `頭痛` (headache) — lift 4.64, n 5
- **Top formulas (top_formulas_zh):** 越婢加术汤，半夏泻心汤，苦辛淡法，越婢加术法，凉开膀胱法，大青龙汤，治上焦法，凉肺以开膀胱法，溢饮例; 竹叶石膏汤加味; 从阳疸例治之; 生津而不滋，化湿而不燥，清宣淡渗，通利三焦
- **Top patterns (top_patterns_zh):** 风热袭入血分; 邪毒深居血分; 水气，湿中生热，酒毒，脾阳不醒; 暑湿化热，蕴蒸阳明之里

### B29. American ginseng (西洋参, xiyangshen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 41
- **Aliases (alias_names_zh):** 制西洋参; 西洋参
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 地黄饮子合竹沥饮化裁; 归脾汤法; 归脾法合滋肾丸; 生脉汤
- **Top patterns (top_patterns_zh):** 阴液亏耗，血不养筋，血虚生热，筋热则酸，络热则痛; 阴分大伤，肝阳化风，痰热阻于廉泉; 三阴亏耗，脾胃生气受戕; 阴分素亏，君相之火内炽，逼冲任之血妄行，假肺胃为出路。肺受火刑，肺炎叶举，清肃之令，不得下行，颇虑血涌暴脱之险

### B30. tsaoko fruit (草果, caoguo)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 39
- **Aliases (alias_names_zh):** 煨草果; 生草果; 草果; 草果仁
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 4.0, n 4
  - `心下痞` (epigastric stuffiness)* — lift 3.33, n 5
- **Top formulas (top_formulas_zh):** 五积散; 劫法; 四苓加椒目 浓朴 益智 广皮白 三疟劫截; 真武汤
- **Top patterns (top_patterns_zh):** 湿疟; 证型未提及; 证型; 脾寒厥
- **Note (note_zh):** 2019 年公告新增

### B31. Sichuan pepper (花椒, huajiao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 38
- **Aliases (alias_names_zh):** 川椒; 川花椒; 开口真川椒; 开口花椒; 炒川椒; 炒蜀椒; 炒黑川椒; 花椒; 蜀椒; 黑川椒
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 18.47, n 9; formula `小柴胡汤`; basis: "川椒性温，味辛，能温中散寒，止呕逆，故可用于治疗呕吐。"
  - `腹痛` (abdominal pain) — lift 11.29, n 11; formula `四逆散`; basis: "川椒性温，味辛，能温中散寒，止呕逆，故可用于治疗腹痛。"
- **Top formulas (top_formulas_zh):** 温通络脉法; 苦辛热法; 桂枝黄连汤; 疏肝散
- **Top patterns (top_patterns_zh):** 胃虚肝乘; 寒厥; 证型未提及; 肝厥

### B32. black sesame seed (黑芝麻, heizhima)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 31
- **Aliases (alias_names_zh):** 三角胡麻; 大胡麻; 小胡麻; 炒小胡麻; 碧胡麻; 胡麻; 黑芝麻
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 6.29, n 5
  - `心悸` (palpitations)* — lift 3.77, n 3
- **Top formulas (top_formulas_zh):** 壮水柔肝，以熄风火; 定风珠; 大补阴汤; 盐水煮石决明三钱，经霜桑叶二钱，丹皮一钱，黑栀一钱，三角黑胡麻二钱，细生地三钱
- **Top patterns (top_patterns_zh):** 麻风; 肝阳化火，上扰清空; 养血柔肝，而潜厥阳; 滋肾水以柔肝木，潜浮阳而安 心神

### B33. perilla leaf (紫苏, zisu)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 29
- **Aliases (alias_names_zh):** 紫苏; 紫苏叶; 苏叶
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 10.76, n 4
  - `頭痛` (headache) — lift 5.38, n 4
- **Top formulas (top_formulas_zh):** 越婢加术汤，半夏泻心汤，苦辛淡法，越婢加术法，凉开膀胱法，大青龙汤，治上焦法，凉肺以开膀胱法，溢饮例; 麻黄加术汤; 老姜紫苏; 以黄芩 陈皮、木通各一钱五分。苏叶、麻黄、桂枝各一钱。生姜、黄连各五分。甘草二分。
- **Top patterns (top_patterns_zh):** 三阳合病; 梅核气症; 水气，湿中生热，酒毒，脾阳不醒; 风湿

### B34. mosla herb (香薷, xiangru)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 28
- **Aliases (alias_names_zh):** 夏佐香薷; 细香薷; 陈香薷; 香薷
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 13.93, n 5
  - `頭痛` (headache) — lift 8.36, n 6
- **Top formulas (top_formulas_zh):** 细香薷 连轺 杏仁 飞滑石 橘红 川通; 杏仁桂枝汤去芍加茯苓; 五苓散; 黄连香薷饮加减
- **Top patterns (top_patterns_zh):** 暑温伏邪; 法宜和之; 邪滞互郁，胃气不得下降; 外受风凉，内蕴伏暑，暑必夹湿，湿与滞阻，阳明为病

### B35. chicken gizzard membrane (鸡内金, jineijin)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 22
- **Aliases (alias_names_zh):** 炒鸡内金; 炙鸡内金; 炙鸡金; 鸡内金
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 分消; 通阳; 栀楝萸连元胡乌药旋枳鸡金鳖甲茹橘苓夏等药; 顺气和中
- **Top patterns (top_patterns_zh):** 疏补中焦; 暑热内着; 产后臌胀; 和胃醒脾

### B36. lily bulb (百合, baihe)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 21
- **Aliases (alias_names_zh):** 川百合; 白百合; 百合; 苦百合
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 百合地黄汤; 闭关静养; 虎潜意; 西洋参生黄 龙骨牡蛎玉竹百合甘草麦冬生苡仁生扁豆石斛木瓜桑叶蔗浆
- **Top patterns (top_patterns_zh):** 养阳明之阴; 湿火; 证型; 百合病

### B37. radish seed (莱菔子, laifuzi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 20
- **Aliases (alias_names_zh):** 炒莱菔子; 莱菔子; 陈莱菔子
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 川连 芦荟 莱菔子 炒山楂 广皮 川楝子 山栀 浓朴（姜汁炒） 青皮; 真武汤; 苦梗、莱菔子、白蔻仁、橘红、山栀仁、川芎、生姜、葱、莱菔子、蜂蜜、二陈汤加白术、旋复花、麦芽; 温药和之
- **Top patterns (top_patterns_zh):** （大便闭郁热燥结）; 积痰郁滞于肺; 仿金匮痰饮之病; 湿郁化热

### B38. galangal rhizome (高良姜, gaoliangjiang)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 20
- **Aliases (alias_names_zh):** 良姜; 高良姜
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 通补脏腑之阳法; 苦辛热法; 通阳泄浊法; 和阳明兼驱浊阴法
- **Top patterns (top_patterns_zh):** 脾寒厥; 阳虚损症; 肝厥; 宜急温之，兼与行太阴之湿

### B39. longan aril (龙眼肉, longyanrou)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 19
- **Aliases (alias_names_zh):** 桂元肉; 桂圆肉; 龙眼肉
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 大补阴汤; 香砂枳术丸; 甘缓益虚; 阿魏丸（一名鳖甲丸）
- **Top patterns (top_patterns_zh):** 心脾二经不足; 少阴肾真空虚; 证型; 无一非阴枯阳炽也，此肝火上冒耳，肺胃不降耳，此高年阴血槁枯，少阴肾气不摄，势欲为奔豚，风侵作咳身热，湿痰阴于中焦耳，营枯气阻胃痛，阴亏阳动失血，热伤气，作之咳，劳损嗽甚，气急

### B40. longstamen onion bulb (薤白, xiebai) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 18
- **Aliases (alias_names_zh):** 薤白; 西薤白; 鲜薤白
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 蒌薤旋赭杏贝栀苑兜铃海竹沥; 白虎法; 大剂清热涤痰药吞当归龙荟丸; 薤蒌枳杏旋赭橘半菀茹芦根蛤粉雪羹
- **Top patterns (top_patterns_zh):** 胸脘清阳不运; 胸痹症; 感受金凉; 郁损

### B41. fingered citron (佛手, foshou)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 17
- **Aliases (alias_names_zh):** 佛手; 佛手柑; 陈佛手; 鲜佛手
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 18.35, n 4
- **Top formulas (top_formulas_zh):** 桂枝心、仙半夏、左金丸、栝蒌皮、陈皮、薤白头、云茯苓、大砂仁、金铃子、延胡索、枳实炭、炒谷麦芽、陈佛手、神仁丹; 炒白芍、金铃子、延胡索、云茯苓、仙半夏、陈广皮、栝蒌皮、薤白头、紫丹参、大砂仁、紫石英、陈佛手、炒谷麦芽; 开清阳而化浊阴，平肝气而化痰瘀; 化肝消毒汤、柴胡清肝汤、复元通气散、六味地黄汤、八珍汤、清肝活瘀汤、疏肝流气饮、舒郁涤痰汤、加味金铃子散
- **Top patterns (top_patterns_zh):** 新寒外受，引动厥气上逆，食滞交阻中宫，胃气不得下降; 营血本虚，肝气肝阳上升，湿滞未楚，脾胃运化无权; 伏梁; 证型

### B42. pagoda tree flower (槐花, huaihua)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 16
- **Aliases (alias_names_zh):** 槐花; 炒枯六味汤加柿饼炭炒槐花; 炒槐花; 炒黑槐花
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 桂七味汤; 四物汤加条芩、防风、荆芥、白芷、槐花，橡斗烧灰二钱七分; 大黄酒浸九蒸九晒二两，木耳二两，槐花三两，郁李仁、皂角子、象牙屑、条芩各一两，血余灰、升麻、荆芥各五钱，为末，炼蜜丸，外以四物汤加蒲黄各一两为衣
- **Top patterns (top_patterns_zh):** 湿火; 胃寒肠热; 清养肺肾，取金水相生之义; 属远血也

### B43. turmeric (姜黄, jianghuang)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 16
- **Aliases (alias_names_zh):** 姜黄
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 六味去萸加 豆皮; 建中汤; 姜黄; 大腹皮、茯苓皮、姜黄、苍术、浓朴、泽泻、木香、乌药、陈皮
- **Top patterns (top_patterns_zh):** 纯阴之象; 邪退阴亏; 痰火症; 痰积下行
- **Note (note_zh):** 2019 年公告新增;片薑黃(溫郁金)明確排除

### B44. citron (香橼, xiangyuan)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 15
- **Aliases (alias_names_zh):** 陈香橼; 陈香橼皮; 香橼皮
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 葛仙翁颠倒木金散法加减; 青皮 郁金 蒲公英 香橼皮 制香附 川芎 枳壳 白芷 制半夏; 制半夏 白蒺藜 青皮 香附 枳壳 云茯苓 川贝母 香橼皮 郁金 砂仁; 制方
- **Top patterns (top_patterns_zh):** 肝强土弱; 肝气失疏; 气郁; 湿食寒交阻不运

### B45. rice bean (赤小豆, chixiaodou)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 14
- **Aliases (alias_names_zh):** 杜赤小豆; 赤小豆
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 分消; 中下分消; 五虎汤; 麻黄连翘赤小豆汤
- **Top patterns (top_patterns_zh):** 黄胆; 暑热内着; 气虚中满; 湿漫三焦

### B46. Chinese dwarf cherry seed (郁李仁, yuliren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 14
- **Aliases (alias_names_zh):** 郁李仁
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 二陈汤加芩、连、白术、桃仁、郁李仁、泽泻; 小温中丸; 大黄酒浸九蒸九晒二两，木耳二两，槐花三两，郁李仁、皂角子、象牙屑、条芩各一两，血余灰、升麻、荆芥各五钱，为末，炼蜜丸，外以四物汤加蒲黄各一两为衣; 生津清热，下则存阴
- **Top patterns (top_patterns_zh):** 胃气不降，肠中不通，腑失传导变化之司; 胃寒肠热; 证型未提及; 湿热

### B47. Chinese raspberry fruit (覆盆子, fupenzi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 13
- **Aliases (alias_names_zh):** 覆盆子
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 固本汤; 温胆汤
- **Top patterns (top_patterns_zh):** 阴虚阳动; 下焦痿; 阴损; 气弱阳微，脾胃少于运化，湿郁生痰，致气机不能灵动

### B48. long pepper fruit (荜茇, biba)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 12
- **Aliases (alias_names_zh):** 荜茇
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 吴萸、半夏、荜茇、淡干姜、生姜汁、广皮白、陈; 温之; 苦辛通法; 辛香流气法
- **Top patterns (top_patterns_zh):** 胃阳式微; 浊阴上攻厥阴，克阳明; 里寒; 浊阴上攻
- **Note (note_zh):** 2019 年公告新增;蓽撥併入

### B49. field thistle herb (小蓟, xiaoji)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 11
- **Aliases (alias_names_zh):** 小蓟; 炒小蓟
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 八味丸
- **Top patterns (top_patterns_zh):** 酒后忿怒，瘀血痰饮，积于胸膈为病; 上焦热盛; 上盛下虚; 瘀血痰饮症

### B50. Chinese olive (青果, qingguo)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 10
- **Aliases (alias_names_zh):** 藏青果; 青果; 鲜青果
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 11.7, n 3
  - `咽痛` (sore throat)* — lift 7.8, n 4
- **Top formulas (top_formulas_zh):** 活水芦根，生冬瓜子，生苡仁杵，川贝母杵，南花粉，花麦冬，姜炒枯芩，旋复花绢包，连皮荸荠，连皮北梨，鲜青果，连核杵，生蛤壳，海浮石; 整肃肺胃方，凉肾舒肝法; 当归龙荟丸; 西洋参 麦冬 甘草 青果 六味丸
- **Top patterns (top_patterns_zh):** 培土生金，养肺化痰; 阴虚肝阳偏盛; 痰湿为窠巢，阴亏阳扰; 热伏厥阴，误治而肺亦壅塞

### B51. dandelion (蒲公英, pugongying)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 10
- **Aliases (alias_names_zh):** 蒲公英
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 白虎汤去米草加生地蒲公英益母草黄柏木瓜丝瓜络薏苡; 加味神效栝蒌散; 大栝蒌四钱，当归尾二钱，甘草节、蒲公英、贝母、连翘各一钱二分，青皮、柴胡各八分，橘叶五片; 青皮 郁金 蒲公英 香橼皮 制香附 川芎 枳壳 白芷 制半夏
- **Top patterns (top_patterns_zh):** 乳岩; 肝胃之火素盛，热复侵荣; 已成脓; 证型未提及

## Tier C — scarce (記錄稀缺) — 17 substances

### C01. mulberry fruit (桑椹, sangshen)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 9
- **Aliases (alias_names_zh):** 桑椹子
- **Top symptom pairs (top_symptom_pairs):**
  - `頭眩` (dizziness or vertigo)* — lift 26.0, n 3
- **Top formulas (top_formulas_zh):** 真元饮; 栝蒌桂枝汤; 旋复花汤; 宜通补阳明，舒筋养血
- **Top patterns (top_patterns_zh):** 下焦痿; 肾阴亏虚，心肾不交; 肝气失疏; 湿痰素盛

### C02. cassia seed (决明子, juemingzi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 8
- **Aliases (alias_names_zh):** 决明子; 草决明
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 芩连栀楝滑石丹皮砂仁延胡楂曲银花草决明; 炒川连、炒白芍、白头翁、北秦皮、赤茯苓、枳壳、青木香、草决明、炒驴胶、荆芥炭、通草、荷叶
- **Top patterns (top_patterns_zh):** 化浊熄肝; 风温; 木火上郁; 中厥
- **Caution (caution_zh):** 便溏者慎用

### C03. pagoda tree flower bud (槐米, huaimi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 7
- **Aliases (alias_names_zh):** 净槐米; 槐米; 炒槐米; 黑槐米
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 茅术 川连 黄芩 浓朴 地榆 槐米; 补中益气，育阴清化; 调益气阴，清化湿热
- **Top patterns (top_patterns_zh):** 湿热; 气虚，阴虚湿热下注，大肠不清; 气阴两虚，大肠湿热留恋; 气弱阳微，脾胃少于运化，湿郁生痰，致气机不能灵动

### C04. kelp (昆布, kunbu)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 6
- **Aliases (alias_names_zh):** 昆布; 淡昆布
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 柴胡、当归、连翘、黄芩、黄连、牛蒡、三棱、桔梗、花粉、红花十余剂，黄连、海藻、昆布、干葛、石膏、山栀、龙胆、连翘、花粉为丸，六味地黄丸; 橘核、昆布各四两，川椒、山栀子炒黑，山楂核各二两，柴胡、小茴香各一两，哺鸡子壳三两，曲糊为丸
- **Top patterns (top_patterns_zh):** 肝肾虚热; 痰气结聚; 气瘿; 疟疾

### C05. sword bean (刀豆, daodou)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 5
- **Aliases (alias_names_zh):** 刀豆子; 磨刀豆子
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 葛仙翁颠倒木金散法加减; 指迷茯苓
- **Top patterns (top_patterns_zh):** 气郁; 暑湿热秽浊之气

### C06. nutmeg (肉豆蔻, roudoukou)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 肉豆蔻
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 苓姜术桂汤; 参苓白术散
- **Top patterns (top_patterns_zh):** 产中劳力以伤其胃; 寒湿之痰凝滞

### C07. boat-fruited sterculia seed (胖大海, pangdahai)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 胖大海
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** 风邪犯肺; 清燥以育阴; 阴虚
- **Caution (caution_zh):** 便溏者慎用

### C08. Siberian Solomon's seal rhizome (黄精, huangjing)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 制黄精; 黄精
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 若内伤累及于肺而致咳者; 甘缓益虚
- **Top patterns (top_patterns_zh):** 证型; 阴液亏耗，虚火上炎

### C09. astragalus root (黄芪, huangqi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 黄芪
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 归脾汤去木香，及大补丸煎; 补中益气汤; 补中益气及地黄丸
- **Top patterns (top_patterns_zh):** 神消于上精消于下; 气虚; 宜补中益气以滋化源

### C10. saffron (西红花, xihonghua)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 藏红花
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 藿香梗 仙半夏 姜川连 两头尖 淡吴萸 赤茯苓 枳实炭 延胡索 生蒲黄 藏红花 五灵脂 福泽泻 荸荠梗 滋肾通关丸; 和营去瘀，化湿通络
- **Top patterns (top_patterns_zh):** 通阴络法; 病本湿温，寒凉郁遏，湿浊阻于中宫，旧瘀积于下焦; 蕴湿凝结厥阴之络，营卫不从，缠绵之症
- **Note (note_zh):** 2019 年公告新增;藏紅花併入

### C11. star anise (八角茴香, bajiaohuixiang)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 2
- **Aliases (alias_names_zh):** 大茴香
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** 下焦痿; 证型

### C12. purslane herb (马齿苋, machixian)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 2
- **Aliases (alias_names_zh):** 马齿苋
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 羚羊角散; 育阴化疠汤
- **Top patterns (top_patterns_zh):** 毒疠; 阴虚湿热

### C13. black pepper (黑胡椒, heihujiao)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 2
- **Aliases (alias_names_zh):** 白胡椒; 胡椒
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 胡椒汤; 二陈汤
- **Top patterns (top_patterns_zh):** none recorded in the registry
- **Note (note_zh):** 「胡椒」古醫案未分黑白,已合併計數

### C14. ginkgo seed (白果, baiguo)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 白果肉
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### C15. white hyacinth bean flower (白扁豆花, baibiandouhua)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 扁豆花
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 黄金汤
- **Top patterns (top_patterns_zh):** 暑湿内侵，腑气阻遏

### C16. honey (蜂蜜, fengmi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 蜂蜜
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 苦梗、莱菔子、白蔻仁、橘红、山栀仁、川芎、生姜、葱、莱菔子、蜂蜜、二陈汤加白术、旋复花、麦芽
- **Top patterns (top_patterns_zh):** 积痰郁滞于肺
- **Caution (caution_zh):** 嬰兒禁用;糖尿病控制攝入

### C17. torreya seed (榧子, feizi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 榧子
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

## Tier D — no record in corpus (全庫無記錄) — 13 substances

### D01. black-striped snake (乌梢蛇, wushaoshe)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### D02. bitter orange flower (代代花, daidaihua) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### D03. emblic leafflower fruit (余甘子, yuganzi)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### D04. sea buckthorn (沙棘, shaji)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### D05. monk fruit (罗汉果, luohanguo)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### D06. houttuynia herb (鱼腥草, yuxingcao)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### D07. raisin tree seed (枳椇子, zhijuzi)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### D08. chicory (菊苣, juju)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### D09. yellow mustard seed (黄芥子, huangjiezi)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry
- **Note (note_zh):** 庫內「白芥子」29 案為不同物質,未合併

### D10. pit viper (蝮蛇, fushe)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### D11. reishi mushroom (灵芝, lingzhi)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### D12. eucommia leaf (杜仲叶, duzhongye)

- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry
- **Note (note_zh):** 目錄品為葉;庫內「杜仲」為樹皮入藥約 128 案,屬藥材,未計入

### D13. sand ginger rhizome (山柰, shannai) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry
- **Note (note_zh):** 2019 年公告新增

> Guardrail carried by every chapter: this volume teaches the domain; audit/benchmark material
> appears only where the source asset requires it, labeled as instrumentation.
