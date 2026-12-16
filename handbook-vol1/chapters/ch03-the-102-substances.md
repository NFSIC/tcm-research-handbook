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
- **Aliases (alias_names_zh):** 以干姜易生姜 (yi gan jiang yi sheng jiang); 煨生姜 (wei sheng jiang); 生姜 (sheng jiang); 老生姜 (lao sheng jiang); 连皮生姜 (lian pi sheng jiang); 鲜生姜 (xian sheng jiang)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.9, n 19; formula `桂枝汤` (gui zhi tang, "Cinnamon Twig Decoction"); basis: "桂枝汤中生姜可温中止呕，适用于腹痛症状。" — English (draft translation of the registry sentence, not advice): "In Gui Zhi Tang, Sheng Jiang can warm the middle and stop vomiting, and is suitable for symptoms of abdominal pain."
  - `嘔吐` (vomiting) — lift 3.69, n 9
  - `頭痛` (headache) — lift 3.08, n 15; formula `桂枝汤` (gui zhi tang, "Cinnamon Twig Decoction"); basis: "桂枝汤方中生姜温中止呕，散寒解表，头痛为外感风寒所致，生姜可解头痛" — English (draft translation of the registry sentence, not advice): "In the formula Gui Zhi Tang, Sheng Jiang warms the middle and stops vomiting, disperses cold and releases the exterior; headache is caused by externally contracted wind-cold; Sheng Jiang can relieve headache"
- **Top formulas (top_formulas_zh):** 小建中汤 (xiao jian zhong tang, "Minor Construct the Middle Decoction"); 小柴胡汤 (xiao chai hu tang, "Minor Bupleurum Decoction"); 桂枝汤 (gui zhi tang, "Cinnamon Twig Decoction"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction")
- **Top patterns (top_patterns_zh):** 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 证型 (zheng xing, "pattern type"); 痰饮内阻 (tan yin nei zu, "internal obstruction of phlegm-rheum"); 积痰郁滞于肺 (ji tan yu zhi yu fei, "accumulated phlegm stagnating in the lung")

### A02. donkey-hide gelatin (阿胶, ejiao)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 178
- **Aliases (alias_names_zh):** 上清阿胶 (shang qing e jiao); 清阿胶 (qing e jiao); 炒阿胶 (chao e jiao); 生阿胶 (sheng e jiao); 盐水炒阿胶 (yan shui chao e jiao); 真二泉阿胶 (zhen er quan e jiao); 真阿胶 (zhen e jiao); 蛤粉拌炒真阿胶 (ge fen ban chao zhen e jiao); 蛤粉炒阿胶 (ge fen chao e jiao); 阿胶 (e jiao)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.94, n 18; formula `无`; basis: "阿胶在伤寒论中主要用于治疗血虚，如血虚发热、血虚腹痛等，与头痛症状无直接对应关系。" — English (draft translation of the registry sentence, not advice): "In the Shang Han Lun, E Jiao is mainly used to treat blood deficiency, such as blood-deficiency fever and blood-deficiency abdominal pain; it has no direct correspondence with symptoms of headache."
  - `嘔吐` (vomiting) — lift 3.07, n 7
  - `不得臥` (cannot lie down to sleep)* — lift 3.07, n 7; formula `无`; basis: "无" — English (draft translation of the registry sentence, not advice): "None"
- **Top formulas (top_formulas_zh):** 紫雪丹 (zi xue dan, "Purple Snow Elixir"); 小半夏汤 (xiao ban xia tang, "Minor Pinellia Decoction"); 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction"); 黄连阿胶汤 (huang lian e jiao tang, "Coptis and Donkey-Hide Gelatin Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肝风 (gan feng, "liver wind"); 肝郁脾虚 (gan yu pi xu, "liver stagnation and spleen deficiency"); 阴液亏耗，血不养筋，血虚生热，筋热则酸，络热则痛 (yin ye kui hao xue bu yang jin xue xu sheng re jin re ze suan luo re ze tong, "yin fluids depleted, blood failing to nourish the sinews, blood deficiency generating heat, sinew heat causing soreness, collateral heat causing pain")

### A03. dried ginger (干姜, ganjiang)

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

### A04. peach kernel (桃仁, taoren)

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

### A05. cinnamon bark (肉桂, rougui)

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

### A06. Chinese flowering quince fruit (木瓜, mugua) ⚠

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

### A07. germinated barley (麦芽, maiya)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 103
- **Aliases (alias_names_zh):** 大麦芽 (da mai ya); 淮麦芽 (huai mai ya); 炒熟麦芽 (chao shu mai ya); 炒谷麦芽 (chao gu mai ya); 炒麦芽 (chao mai ya); 焦谷麦芽 (jiao gu mai ya); 焦麦芽 (jiao mai ya); 谷麦芽 (gu mai ya); 麦芽 (mai ya)
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 6.06, n 8
  - `腹痛` (abdominal pain) — lift 4.54, n 12
  - `嘔吐` (vomiting) — lift 3.79, n 5
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 桂七味丸 (gui qi wei wan, "Cinnamon Seven-Ingredient Pill; as recorded"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction"); 六味去萸加 豆皮 (liu wei qu yu jia dou pi, "Six-Ingredient [Pill] without cornus, with bean bark; as recorded")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 心肾不交 (xin shen bu jiao, "heart-kidney non-interaction"); 肝胃同治 (gan wei tong zhi, "liver and stomach treated together"); 督脉空虚 (du mai kong xu, "governing vessel emptiness")

### A08. fragrant Solomon's seal rhizome (玉竹, yuzhu)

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

### A09. chrysanthemum flower (菊花, juhua)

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

### A10. kudzu root (葛根, gegen)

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

### A11. gastrodia rhizome (天麻, tianma)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 81
- **Aliases (alias_names_zh):** 天麻 (tian ma); 明天麻 (ming tian ma); 煨天麻 (wei tian ma); 煨明天麻 (wei ming tian ma)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 6.74, n 7
  - `頭眩` (dizziness or vertigo)* — lift 5.78, n 6
  - `頭痛` (headache) — lift 4.81, n 10
- **Top formulas (top_formulas_zh):** 柔肝潜阳， 和胃化痰 (English draft: "treatment principle recorded in the case: softening the liver and submerging yang, harmonizing the stomach and transforming phlegm"); 天麻 钩藤 菊花 橘红 半夏曲 茯苓 山栀 花粉 (English draft: "Gastrodia tuber, uncaria hooks, chrysanthemum flowers, red outer tangerine peel, pinellia leaven, poria, gardenia fruit, trichosanthes root"); 二陈加术白蒺藜钩藤天麻 (er chen jia zhu bai ji li gou teng tian ma, "Two Aged [Herbs] Decoction with atractylodes, tribulus, uncaria and gastrodia"); 明天麻 白蒺藜 桂枝木 半夏 橘红 茯苓 苡仁 炙草 (English draft: "Bright gastrodia tuber, tribulus fruit, cinnamon twig wood, pinellia tuber, red outer tangerine peel, poria, coix seeds, honey-prepared licorice root")
- **Top patterns (top_patterns_zh):** 阴虚风热 (yin xu feng re, "yin deficiency with wind-heat"); 风热之邪，干于上焦气分 (feng re zhi xie gan yu shang jiao qi fen, "wind-heat pathogen assailing the upper jiao qi level"); （肝肾虚内风动） (gan shen xu nei feng dong, "(liver and kidney deficiency with internal wind stirring)"); 痰火风在上 (tan huo feng zai shang, "phlegm, fire and wind in the upper part")

### A12. patchouli herb (藿香, huoxiang) ⚠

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

### A13. white hyacinth bean (白扁豆, baibiandou)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 74
- **Aliases (alias_names_zh):** 扁豆 (bian dou); 炒扁豆 (chao bian dou); 生扁豆 (sheng bian dou); 生白扁豆 (sheng bai bian dou); 白扁豆 (bai bian dou)
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 4.22, n 4
  - `嘔吐` (vomiting) — lift 4.22, n 4
  - `心中煩` (inner vexation)* — lift 3.16, n 3
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 方名或空 (fang ming huo kong, "formula name, or left blank": a column-heading fragment from the registry, not a formula); 人参 藿香 炒浓朴 木瓜 川连 茯苓 炒扁豆 泽泻 章 (English draft: "Ginseng, patchouli, stir-fried magnolia bark, Chinese quince, Sichuan coptis rhizome, poria, stir-fried hyacinth bean, alisma rhizome, 章 (truncated) (name truncated in the registry) (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 紫雪丹 (zi xue dan, "Purple Snow Elixir")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 疏补中焦 (shu bu zhong jiao, "soothe and supplement the middle jiao"); 三焦俱损 (san jiao ju sun, "damage to all three jiaos"); 暑厥 (shu jue, "summer collapse")

### A14. fennel fruit (小茴香, xiaohuixiang)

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

### A15. lotus seed (莲子, lianzi)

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

### A16. fermented soybean (淡豆豉, dandouchi)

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

### A17. euryale seed (芡实, qianshi)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 54
- **Aliases (alias_names_zh):** 剪芡实 (jian qian shi); 杜芡实 (du qian shi); 芡实 (qian shi); 鲜芡实 (xian qian shi)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.61, n 5
  - `心悸` (palpitations)* — lift 3.61, n 5
  - `頭痛` (headache) — lift 3.61, n 5
- **Top formulas (top_formulas_zh):** 六味丸 (liu wei wan, "Six-Ingredient Pill"); 仿金实无声议治 (English draft: "treatment principle recorded in the case: treatment planning by analogy with the saying 'solid metal makes no sound'"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 当归桂枝汤去芍加茯苓 (dang gui gui zhi tang qu shao jia fu ling, "Angelica and Cinnamon Twig Decoction without peony, with poria")
- **Top patterns (top_patterns_zh):** 三焦俱损 (san jiao ju sun, "damage to all three jiaos"); 心肾不交 (xin shen bu jiao, "heart-kidney non-interaction"); 阴虚 (yin xu, "yin deficiency"); 阴虚阳动 (yin xu yang dong, "yin deficiency with yang stirring")

### A18. smoked plum (乌梅, wumei)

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

### A19. hemp seed (火麻仁, huomaren)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 50
- **Aliases (alias_names_zh):** 大麻仁 (da ma ren); 火麻仁 (huo ma ren); 麻仁 (ma ren); 麻子仁 (ma zi ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 6.24, n 8
  - `便秘` (constipation)* — lift 5.46, n 7
  - `嘔吐` (vomiting) — lift 4.68, n 3
- **Top formulas (top_formulas_zh):** 紫雪丹 (zi xue dan, "Purple Snow Elixir"); 鲜生地 麦冬 知母 竹叶心 火麻仁 银花 (English draft: "Fresh rehmannia root, ophiopogon root, anemarrhena rhizome, bamboo leaf hearts, hemp seeds, honeysuckle flowers"); 复脉法; 定风珠 (ding feng zhu, "Wind-Settling Pearl")
- **Top patterns (top_patterns_zh):** 邪少虚多 (xie shao xu duo, "pathogen scant, deficiency abundant"); 邪毒深居血分 (xie du shen ju xue fen, "pathogenic toxin deeply lodged in the blood level"); 厥阴头痛 (jue yin tou tong, "jue yin headache"); 肝风鸱张，阳盛并于上，阳火有余，小肠火腑，痰亦因之而降，会厌庶可得利，阳升阴络，机不灵，颊肿，客气，心体之虚，心用之强，间日举发，卯中乙木盛时，风木司天，木火相煽，咳嗽痰块，形貌怯弱，色白而嫩，脉亦不壮 (gan feng chi zhang yang sheng bing yu shang yang huo you yu xiao chang huo fu tan yi yin zhi er jiang hui yan shu ke de li yang sheng yin luo ji bu ling jia zhong ke qi xin ti zhi xu xin yong zhi qiang jian ri ju fa mao zhong yi mu sheng shi feng mu si tian mu huo xiang shan ke sou tan kuai xing mao qie ruo se bai er nen mai yi bu zhuang, "liver wind spreading fiercely, yang exuberance converging above, yang fire in excess, the small intestine as a fire fu, phlegm also descending because of this, the epiglottis perhaps may be relieved, yang rising in the yin collaterals, the mechanism not nimble, cheek swelling, guest qi, deficiency of the heart substance, strength of heart function, attacks every other day, at the mao hour when yi wood is flourishing, wind wood presiding over heaven, wood and fire fanning each other, coughing with phlegm clumps, a timid and weak appearance, a pale and tender complexion, the pulse also not robust")

### A20. sharpleaf galangal fruit (益智仁, yizhiren) ⚠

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

### A21. clove (丁香, dingxiang)

- **Tier:** A — evidenced fingerprint (實證指紋)
- **support_n:** 34
- **Aliases (alias_names_zh):** 丁香 (ding xiang); 公丁香 (gong ding xiang); 母丁香 (mu ding xiang)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 9.18, n 4
  - `腹痛` (abdominal pain) — lift 4.59, n 4
  - `脈微` (faint pulse)* — lift 3.44, n 3
- **Top formulas (top_formulas_zh):** 通补脏腑之阳法 (English draft: "treatment principle recorded in the case: unblocking and supplementing the yang of the solid and hollow organs"); 温络法; 桂苓五味甘草汤加胡桃肉 (gui ling wu wei gan cao tang jia hu tao rou, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction with Walnut"); 小半夏汤 (xiao ban xia tang, "Minor Pinellia Decoction")
- **Top patterns (top_patterns_zh):** 阳虚损症 (yang xu sun zheng, "yang-deficiency damage pattern"); 宜急温之，兼与行太阴之湿 (yi ji wen zhi jian yu xing tai yin zhi shi, "warm it urgently, and also dispel the dampness of taiyin"); 燥金感后，所伤者阳气 (zao jin gan hou suo shang zhe yang qi, "after contracting dry metal, what is harmed is the yang qi"); 金来克木，木受病，未有不克土者 (jin lai ke mu mu shou bing wei you bu ke tu zhe, "metal coming to overcome wood; when wood is diseased, there is none that does not overcome earth")

## Tier B — preliminary fingerprint (初步指紋) — 51 substances

### B01. poria (茯苓, fuling)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 947
- **Aliases (alias_names_zh):** 云白茯苓 (yun bai fu ling); 云苓 (yun ling); 云茯苓 (yun fu ling); 土茯苓 (tu fu ling); 块茯苓 (kuai fu ling); 大茯苓 (da fu ling); 小建中汤去姜 (xiao jian zhong tang qu jiang, "Minor Center-Building Decoction without ginger").加茯苓 (xiao jian zhong tang qu jiang. jia fu ling); 带皮茯苓 (dai pi fu ling); 朱茯苓 (zhu fu ling); 浙茯苓 (zhe fu ling)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 3.62, n 44; formula `无`; basis: "茯苓在伤寒论中主要用于治疗太阳病，如太阳中风、太阳伤寒等，与呕吐症状无直接对应关系。" — English (draft translation of the registry sentence, not advice): "In the Shang Han Lun, Fu Ling is mainly used to treat Tai Yang disease, such as Tai Yang wind stroke and Tai Yang cold damage; it has no direct correspondence with symptoms of vomiting."
- **Top formulas (top_formulas_zh):** 小建中汤 (xiao jian zhong tang, "Minor Construct the Middle Decoction"); 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 真武汤 (zhen wu tang, "True Warrior Decoction"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 疏补中焦 (shu bu zhong jiao, "soothe and supplement the middle jiao"); 湿热 (shi re, "damp-heat")

### B02. licorice root (甘草, gancao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 912
- **Aliases (alias_names_zh):** 不去节甘草 (bu qu jie gan cao); 土炒粉草 (tu chao fen cao); 大甘草 (da gan cao); 水炙黑小甘草 (shui zhi hei xiao gan cao); 清炙甘草 (qing zhi gan cao); 清炙草 (qing zhi cao); 炙甘草 (zhi gan cao); 炙草 (zhi cao); 炙黑甘草 (zhi hei gan cao); 甘草 (gan cao)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 3.25, n 38; formula `甘草汤` (gan cao tang, "Licorice Decoction"); basis: "甘草甘平，能生津止渴，适用于口燥渴等症。" — English (draft translation of the registry sentence, not advice): "Gan Cao is sweet and neutral, can generate fluids and stop thirst, and is suitable for conditions such as dry mouth and thirst."
- **Top formulas (top_formulas_zh):** 小建中汤 (xiao jian zhong tang, "Minor Construct the Middle Decoction"); 玉女煎 (yu nv jian, "Jade Maiden Decoction"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction"); 羚羊角散 (ling yang jiao san, "Antelope Horn Powder")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 肺痈 (fei yong, "lung abscess"); 风温 (feng wen, "wind-warmth")

### B03. Chinese angelica root (当归, danggui)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 584
- **Aliases (alias_names_zh):** 全当归 (quan dang gui); 净归身 (jing gui shen); 土炒当归 (tu chao dang gui); 小茴香拌炒当归 (xiao hui xiang ban chao dang gui); 归身 (gui shen); 当归 (dang gui); 当归尾 (dang gui wei); 当归身 (dang gui shen); 炒全当归 (chao quan dang gui); 炒归身 (chao gui shen)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.87, n 58; formula `当归芍药散` (dang gui shao yao san, "Angelica and Peony Powder"); basis: "当归养血调经，腹痛为血虚所致" — English (draft translation of the registry sentence, not advice): "Dang Gui nourishes the blood and regulates menstruation; abdominal pain is caused by blood deficiency"
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 小续命汤加减 (xiao xu ming tang jia jian, "Minor Life-Prolonging Decoction, modified"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 乳岩 (ru yan, "breast rock"); 阳虚痰阻 (yang xu tan zu, "yang deficiency with phlegm obstruction")
- **Note (note_zh):** 2019 年公告新增;歸身/歸尾同基原併入 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement; Gui Shen / Gui Wei, being of the same botanical origin, were merged in"

### B04. apricot kernel (杏仁, xingren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 503
- **Aliases (alias_names_zh):** 不去皮尖杏仁 (bu qu pi jian xing ren); 光杏仁 (guang xing ren); 叭哒杏仁 (ba da xing ren); 大杏仁 (da xing ren); 带皮杏仁 (dai pi xing ren); 扁杏仁 (bian xing ren); 杏仁 (xing ren); 泡白杏仁 (pao bai xing ren); 炒杏仁 (chao xing ren); 甜杏仁 (tian xing ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.41, n 44; formula `麻黄汤` (ma huang tang, "Ephedra Decoction"); basis: "杏仁与麻黄同用，杏仁可降气平喘，头痛因肺气不宣所致，杏仁主之。" — English (draft translation of the registry sentence, not advice): "Xing Ren is used together with Ma Huang; Xing Ren can descend qi and calm wheezing; headache is due to lung qi not being dispersed; Xing Ren is the principal for it."
- **Top formulas (top_formulas_zh):** 都气丸 (du qi wan, "Qi-Holding Pill"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 栀子豉汤 (zhi zi chi tang, "Gardenia and Fermented Soybean Decoction"); 未提及
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 风温 (feng wen, "wind-warmth"); 温邪 (wen xie, "warm pathogen"); 风温外袭肺卫 (feng wen wai xi fei wei, "wind-warmth externally attacking the lung defensive level")
- **Caution (caution_zh):** 嬰幼兒及苦杏仁苷敏感者遵醫囑 (English draft: "registry caution string: physician-directed administration specified for infants, young children, and those sensitive to amygdalin") — ⚠ English (draft translation, awaiting expert review): "follow medical advice in infants and young children and in those sensitive to amygdalin"

### B05. tangerine peel (橘皮, jupi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 402
- **Aliases (alias_names_zh):** 上陈皮 (shang chen pi); 加陈皮 (jia chen pi); 参贝陈皮 (shen bei chen pi); 土炒陈皮 (tu chao chen pi); 带白陈皮 (dai bai chen pi); 广橘皮 (guang ju pi); 广陈皮 (guang chen pi); 梨汁制陈皮 (li zhi zhi chen pi); 橘皮 (ju pi); 炒陈皮 (chao chen pi)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 4.75, n 49
  - `嘔吐` (vomiting) — lift 4.27, n 22
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 黄土汤 (huang tu tang, "Yellow Earth Decoction"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction"); 清暑益气汤例而增减之，以人参二钱或三钱，白术、白芍、麦门冬、茯苓各一钱，生地、当归身各八分，黄柏、知母、陈皮、神曲各七分，甘草五分 (English draft: "prescription text with weights, as recorded: a modification of Clear Summerheat and Boost Qi Decoction; ginseng, 2 or 3 qian; white atractylodes rhizome, white peony root, ophiopogon root, and poria, 1 qian each; raw rehmannia root and Chinese angelica root body, 8 fen each; phellodendron bark, anemarrhena rhizome, aged tangerine peel, and medicated leaven, 7 fen each; licorice root, 5 fen")
- **Top patterns (top_patterns_zh):** 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 证型 (zheng xing, "pattern type"); 脾气弱，饮食不消 (pi qi ruo yin shi bu xiao, "spleen qi weak, food not digested"); 气虚 (qi xu, "qi deficiency")

### B06. platycodon root (桔梗, jiegeng)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 352
- **Aliases (alias_names_zh):** 桔梗 (jie geng); 甜桔梗 (tian jie geng); 白桔梗 (bai jie geng); 苦桔梗 (ku jie geng); 草桔梗 (cao jie geng)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.66, n 33; formula `桔梗汤` (jie geng tang, "Platycodon Decoction"); basis: "桔梗汤中桔梗可宣肺利咽，治疗头痛" — English (draft translation of the registry sentence, not advice): "In Jie Geng Tang, Jie Geng can diffuse the lung and benefit the throat, treating headache"
  - `口燥渴` (dry-mouth-thirst) — lift 3.55, n 16; formula `桔梗汤` (jie geng tang, "Platycodon Decoction"); basis: "桔梗汤中桔梗开肺气，肺气开则津液上承，口燥渴自愈。" — English (draft translation of the registry sentence, not advice): "In Jie Geng Tang, Jie Geng opens the lung qi; when the lung qi is opened, fluids ascend, and dry mouth and thirst heal by themselves."
- **Top formulas (top_formulas_zh):** 代赈普济散 (dai zhen pu ji san, "Universal Relief Powder for Relief of the Poor"); 羚羊角散 (ling yang jiao san, "Antelope Horn Powder"); 千金苇茎汤 (qian jin wei jing tang, "Reed Rhizome Decoction from the Thousand Golden [Prescriptions]"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肺痈 (fei yong, "lung abscess"); 风温 (feng wen, "wind-warmth"); 少阳阳明之热毒 (shao yang yang ming zhi re du, "heat toxin of shaoyang and yangming")

### B07. coix seed (薏苡仁, yiyiren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 333
- **Aliases (alias_names_zh):** 炒米仁 (chao mi ren); 炒苡仁 (chao yi ren); 焦苡仁 (jiao yi ren); 生熟米仁 (sheng shu mi ren); 生熟苡仁 (sheng shu yi ren); 生米仁 (sheng mi ren); 生苡仁 (sheng yi ren); 米仁 (mi ren); 苡仁 (yi ren); 苡米仁 (yi mi ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `不欲飲食` (poor appetite) — lift 3.05, n 13
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 千金苇茎汤 (qian jin wei jing tang, "Reed Rhizome Decoction from the Thousand Golden [Prescriptions]"); 未提及; 苦辛通法 (English draft: "treatment principle recorded in the case: unblocking with bitter and acrid medicines")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肺痈 (fei yong, "lung abscess"); 疏补中焦 (shu bu zhong jiao, "soothe and supplement the middle jiao"); 肺痿 (fei wei, "lung atrophy")
- **Caution (caution_zh):** 孕婦慎用 (English draft: "registry caution string: caution advised in pregnancy") — ⚠ English (draft translation, awaiting expert review): "use with caution in pregnancy"

### B08. red tangerine peel (橘红, juhong) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 315
- **Aliases (alias_names_zh):** 广橘红 (guang ju hong); 橘红 (ju hong); 浓橘红 (nong ju hong); 炙橘红 (zhi ju hong); 盐水炒橘红 (yan shui chao ju hong); 盐水炙橘红 (yan shui zhi ju hong); 薄橘红 (bo ju hong); 蜜水炒橘红 (mi shui chao ju hong); 蜜炒橘红 (mi chao ju hong); 蜜炙橘红 (mi zhi ju hong)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 3.47, n 14
  - `心悸` (palpitations)* — lift 3.22, n 26
- **Top formulas (top_formulas_zh):** 都气丸 (du qi wan, "Qi-Holding Pill"); 真武汤 (zhen wu tang, "True Warrior Decoction"); 二诊方; 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 风邪犯肺 (feng xie fan fei, "wind pathogen attacking the lung"); 痰火 (tan huo, "phlegm fire"); 积痰郁滞于肺 (ji tan yu zhi yu fei, "accumulated phlegm stagnating in the lung")

### B09. mulberry leaf (桑叶, sangye)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 276
- **Aliases (alias_names_zh):** 冬桑叶 (dong sang ye); 干桑叶 (gan sang ye); 桑叶 (sang ye); 水炙桑叶 (shui zhi sang ye); 炙桑叶 (zhi sang ye); 经霜桑叶 (jing shuang sang ye); 老桑叶 (lao sang ye); 蜜炙桑叶 (mi zhi sang ye); 霜桑叶 (shuang sang ye); 鲜桑叶 (xian sang ye)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 4.8, n 34
- **Top formulas (top_formulas_zh):** 羚羊角散 (ling yang jiao san, "Antelope Horn Powder"); 玉女煎 (yu nv jian, "Jade Maiden Decoction"); 代赈普济散 (dai zhen pu ji san, "Universal Relief Powder for Relief of the Poor"); 真武丸 (zhen wu wan, "True Warrior Pill")
- **Top patterns (top_patterns_zh):** 风温 (feng wen, "wind-warmth"); 证型 (zheng xing, "pattern type"); 风温外袭肺卫 (feng wen wai xi fei wei, "wind-warmth externally attacking the lung defensive level"); 风邪犯肺 (feng xie fan fei, "wind pathogen attacking the lung")

### B10. oyster shell (牡蛎, muli)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 267
- **Aliases (alias_names_zh):** 六味汤去萸加牡蛎 (liu wei tang qu yu jia mu li); 左牡蛎 (zuo mu li); 左顾牡蛎 (zuo gu mu li); 牡蛎 (mu li); 生左牡蛎 (sheng zuo mu li); 生牡蛎 (sheng mu li); 盐水炒牡蛎 (yan shui chao mu li); 醋牡蛎 (cu mu li)
- **Top symptom pairs (top_symptom_pairs):**
  - `心悸` (palpitations)* — lift 3.65, n 25; formula `桂枝甘草龙骨牡蛎汤` (gui zhi gan cao long gu mu li tang, "Cinnamon Twig, Licorice, Dragon Bone and Oyster Shell Decoction"); basis: "桂枝甘草龙骨牡蛎汤中牡蛎可镇惊安神，治疗心悸" — English (draft translation of the registry sentence, not advice): "In Gui Zhi Gan Cao Long Gu Mu Li Tang, Mu Li can calm fright and quiet the spirit, treating palpitations"
  - `頭痛` (headache) — lift 3.21, n 22; formula `牡蛎散` (mu li san, "Oyster Shell Powder"); basis: "牡蛎为君药，重镇安神，头痛为肝阳上亢所致，牡蛎能平肝潜阳止痛。" — English (draft translation of the registry sentence, not advice): "Mu Li is the sovereign drug, heavily settling and quieting the spirit; headache is caused by liver yang rising; Mu Li can calm the liver, subdue yang and stop pain."
- **Top formulas (top_formulas_zh):** 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction"); 玉女煎 (yu nv jian, "Jade Maiden Decoction"); 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜 (English draft: "Ginseng, lotus seed flesh, honey-prepared licorice root, goji berries, flatstem astragalus seeds, Yunnan poria, left oyster shell, ophiopogon root, prepared schisandra fruit, stir-fried sour jujube seeds, sea cucumber, large dried mussels"); 紫雪丹 (zi xue dan, "Purple Snow Elixir")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 防血溢 (fang xue yi, "guard against blood overflow"); 甘苦合化阴气法 (gan ku he hua yin qi fa, "sweet and bitter combined transformation of yin qi method"); 肝风 (gan feng, "liver wind")

### B11. Dendrobium officinale stem (铁皮石斛, tiepishihu)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 226
- **Aliases (alias_names_zh):** 加细子芩北沙参金石斛 (jia xi zi qin bei sha shen jin shi hu); 川石斛 (chuan shi hu); 川金石斛 (chuan jin shi hu); 整石斛 (zheng shi hu); 真石斛 (zhen shi hu); 石斛 (shi hu); 细川石斛 (xi chuan shi hu); 金石斛 (jin shi hu); 金钗川石斛 (jin chai chuan shi hu); 钗石斛 (chai shi hu)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 桂七味丸 (gui qi wei wan, "Cinnamon Seven-Ingredient Pill; as recorded"); 茯苓桂枝五味甘草汤 (fu ling gui zhi wu wei gan cao tang, "Poria, Cinnamon Twig, Schisandra and Licorice Decoction"); 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction"); 方名或空 (fang ming huo kong, "formula name, or left blank": a column-heading fragment from the registry, not a formula)
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 养肺阴，清阳明 (yang fei yin qing yang ming, "nourish lung yin, clear yangming"); 金水同治 (jin shui tong zhi, "metal and water treated together"); 阴液亏耗，血不养筋，血虚生热，筋热则酸，络热则痛 (yin ye kui hao xue bu yang jin xue xu sheng re jin re ze suan luo re ze tong, "yin fluids depleted, blood failing to nourish the sinews, blood deficiency generating heat, sinew heat causing soreness, collateral heat causing pain")
- **Note (note_zh):** 庫內石斛屬統稱(川石斛/金石斛等),屬級合併 — English (draft translation, awaiting expert review): "In the database, Shi Hu is a genus-level generic term (Chuan Shi Hu / Jin Shi Hu, etc.); merged at the genus level"

### B12. sour jujube seed (酸枣仁, suanzaoren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 169
- **Aliases (alias_names_zh):** 枣仁 (zao ren); 炒枣仁 (chao zao ren); 炒酸枣仁 (chao suan zao ren); 炙枣仁 (zhi zao ren); 猪胆汁炒酸枣仁 (zhu dan zhi chao suan zao ren); 生枣仁 (sheng zao ren); 红枣仁 (hong zao ren); 胆汁炒枣仁 (dan zhi chao zao ren); 酸枣仁 (suan zao ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `心悸` (palpitations)* — lift 6.69, n 29; formula `酸枣仁汤` (suan zao ren tang, "Jujube Seed Decoction"); basis: "酸枣仁汤中酸枣仁养心宁神，以治心悸" — English (draft translation of the registry sentence, not advice): "In Suan Zao Ren Tang, Suan Zao Ren nourishes the heart and calms the spirit, to treat palpitations"
  - `不欲飲食` (poor appetite) — lift 3.23, n 7
- **Top formulas (top_formulas_zh):** 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜 (English draft: "Ginseng, lotus seed flesh, honey-prepared licorice root, goji berries, flatstem astragalus seeds, Yunnan poria, left oyster shell, ophiopogon root, prepared schisandra fruit, stir-fried sour jujube seeds, sea cucumber, large dried mussels"); 真武丸 (zhen wu wan, "True Warrior Pill"); 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction"); 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 心脾二经不足 (xin pi er jing bu zu, "insufficiency of the heart and spleen meridians"); 养血柔肝，而潜厥阳 (yang xue rou gan er qian jue yang, "nourish blood and soften the liver, and subdue jue yang"); 滋肾水以柔肝木，潜浮阳而安 心神 (zi shen shui yi rou gan mu qian fu yang er an xin shen, "enrich kidney water to soften liver wood, subdue floating yang and calm the heart and spirit")

### B13. honeysuckle flower (金银花, jinyinhua)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 165
- **Aliases (alias_names_zh):** 净银花 (jing yin hua); 剂银花 (ji yin hua); 济银花 (ji yin hua); 炒金银花 (chao jin yin hua); 炒银花 (chao yin hua); 蜜银花 (mi yin hua); 金银花 (jin yin hua); 银花 (yin hua)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 代赈普济散 (dai zhen pu ji san, "Universal Relief Powder for Relief of the Poor"); 羚羊角散 (ling yang jiao san, "Antelope Horn Powder"); 玉女煎 (yu nv jian, "Jade Maiden Decoction"); 鲜生地 麦冬 知母 竹叶心 火麻仁 银花 (English draft: "Fresh rehmannia root, ophiopogon root, anemarrhena rhizome, bamboo leaf hearts, hemp seeds, honeysuckle flowers")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 少阳阳明之热毒 (shao yang yang ming zhi re du, "heat toxin of shaoyang and yangming"); 风温 (feng wen, "wind-warmth"); 气血两燔 (qi xue liang fan, "qi and blood both blazing")

### B14. goji berry (枸杞子, gouqizi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 151
- **Aliases (alias_names_zh):** 杞子 (qi zi); 枸杞 (gou qi); 枸杞子 (gou qi zi); 炒杞子 (chao qi zi); 炒甘杞子 (chao gan qi zi); 甘杞子 (gan qi zi)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭眩` (dizziness or vertigo)* — lift 3.62, n 7
  - `嘔吐` (vomiting) — lift 3.62, n 7
- **Top formulas (top_formulas_zh):** 人参、莲肉、炙甘草、枸杞、沙蒺藜、云茯苓、左牡蛎、麦冬、熟五味子、炒枣仁、海参、大淡菜 (English draft: "Ginseng, lotus seed flesh, honey-prepared licorice root, goji berries, flatstem astragalus seeds, Yunnan poria, left oyster shell, ophiopogon root, prepared schisandra fruit, stir-fried sour jujube seeds, sea cucumber, large dried mussels"); 桂七味丸 (gui qi wei wan, "Cinnamon Seven-Ingredient Pill; as recorded"); 真武汤 (zhen wu tang, "True Warrior Decoction"); 炒生地 蔓荆子 黄甘菊 茯苓 炒杞子 冬桑叶 炒丹皮 川斛 (English draft: "Stir-fried raw rehmannia root, vitex fruit, yellow sweet chrysanthemum flowers, poria, stir-fried goji berries, winter mulberry leaf, stir-fried moutan bark, Sichuan dendrobium")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 心脾二经不足 (xin pi er jing bu zu, "insufficiency of the heart and spleen meridians"); （肝肾虚内风动） (gan shen xu nei feng dong, "(liver and kidney deficiency with internal wind stirring)"); 肝阴虚 (gan yin xu, "liver yin deficiency")

### B15. mint herb (薄荷, bohe)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 137
- **Aliases (alias_names_zh):** 炒薄荷 (chao bo he); 苏薄荷 (su bo he); 薄荷 (bo he)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 4.27, n 15
- **Top formulas (top_formulas_zh):** 代赈普济散 (dai zhen pu ji san, "Universal Relief Powder for Relief of the Poor"); 羚羊角散 (ling yang jiao san, "Antelope Horn Powder"); 辛温解散 (English draft: "treatment principle recorded in the case: releasing and dispersing with acrid, warming medicines"); 柴胡 薄荷 丹皮 郁金 山栀 神曲 广皮 茯苓 生姜 (English draft: "Bupleurum root, mint, moutan bark, turmeric root tuber, gardenia fruit, medicated leaven, Guangdong tangerine peel, poria, fresh ginger")
- **Top patterns (top_patterns_zh):** 风温 (feng wen, "wind-warmth"); 证型 (zheng xing, "pattern type"); 阳证阴脉 (yang zheng yin mai, "yang pattern with yin pulse"); 风邪客于阳位 (feng xie ke yu yang wei, "wind pathogen lodging in the yang position")

### B16. Chinese yam (山药, shanyao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 134
- **Aliases (alias_names_zh):** 山药 (shan yao); 干山药 (gan shan yao); 怀山药 (huai shan yao); 杯山药 (bei shan yao); 淮山药 (huai shan yao); 炒山药 (chao shan yao); 炒黄山药 (chao huang shan yao); 生山药 (sheng shan yao)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 既济丹 (ji ji dan, "Already-Interchanging Elixir"); 通补奇经丸 (tong bu qi jing wan, "Extraordinary-Vessel Unblocking and Tonifying Pill"); 仿金实无声议治 (English draft: "treatment principle recorded in the case: treatment planning by analogy with the saying 'solid metal makes no sound'")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肺肾二经之不足 (fei shen er jing zhi bu zu, "insufficiency of the lung and kidney meridians"); 养肺阴，清阳明 (yang fei yin qing yang ming, "nourish lung yin, clear yangming"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned")

### B17. jujube (大枣, dazao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 134
- **Aliases (alias_names_zh):** 大枣 (da zao); 大红枣 (da hong zao); 红枣 (hong zao); 肥大枣 (fei da zao); 黑大枣 (hei da zao)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 4.07, n 14; formula `小建中汤` (xiao jian zhong tang, "Minor Construct the Middle Decoction"); basis: "小建中汤中大枣补中益气，以治腹痛" — English (draft translation of the registry sentence, not advice): "In Xiao Jian Zhong Tang, Da Zao supplements the middle and boosts qi, to treat abdominal pain"
  - `嘔吐` (vomiting) — lift 3.49, n 6
- **Top formulas (top_formulas_zh):** 小建中汤 (xiao jian zhong tang, "Minor Construct the Middle Decoction"); 小柴胡汤 (xiao chai hu tang, "Minor Bupleurum Decoction"); 桂枝汤 (gui zhi tang, "Cinnamon Twig Decoction"); 桂枝加附子汤 (gui zhi jia fu zi tang, "Cinnamon Twig Decoction plus Aconite")
- **Top patterns (top_patterns_zh):** 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 痰饮内阻 (tan yin nei zu, "internal obstruction of phlegm-rheum"); 太阳阳明为病 (tai yang yang ming wei bing, "taiyang and yangming disease"); 气血两虚 (qi xue liang xu, "qi and blood both deficient")

### B18. villous amomum fruit (砂仁, sharen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 122
- **Aliases (alias_names_zh):** 原砂仁 (yuan sha ren); 原粒砂仁 (yuan li sha ren); 大砂仁 (da sha ren); 带壳砂仁 (dai ke sha ren); 整砂仁 (zheng sha ren); 春砂仁 (chun sha ren); 炒砂仁 (chao sha ren); 砂仁 (sha ren); 缩砂仁 (suo sha ren); 除砂仁 (chu sha ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 6.39, n 20
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction"); 细子芩 知母 苏梗 砂仁 橘红 当归 生白芍 (English draft: "Fine young scutellaria root, anemarrhena rhizome, perilla stems, amomum fruit, red outer tangerine peel, Chinese angelica root, raw white peony root"); 苓姜术桂汤 (ling jiang zhu gui tang, "Poria, Ginger, Atractylodes and Cinnamon Decoction")
- **Top patterns (top_patterns_zh):** 痰气郁于肝胃之络 (tan qi yu yu gan wei zhi luo, "phlegm and qi stagnating in the collaterals of liver and stomach"); 恶阻 (e zu, "aversion obstruction (morning sickness)"); 心肾不交 (xin shen bu jiao, "heart-kidney non-interaction"); 证型 (zheng xing, "pattern type")

### B19. codonopsis root (党参, dangshen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 113
- **Aliases (alias_names_zh):** 上党参 (shang dang shen); 上潞党参 (shang lu dang shen); 元米炒西党参 (yuan mi chao xi dang shen); 党参 (dang shen); 奎党参 (kui dang shen); 文党参 (wen dang shen); 潞党参 (lu dang shen); 炒潞党参 (chao lu dang shen); 生潞党参 (sheng lu dang shen); 西党参 (xi dang shen)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 3.11, n 9
- **Top formulas (top_formulas_zh):** 六君子汤 (liu jun zi tang, "Six Gentlemen Decoction"); 连理汤加味 (lian li tang jia wei, "Lian Li Decoction with Added Ingredients"); 小柴胡汤加味 (xiao chai hu tang jia wei, "Minor Bupleurum Decoction with additions"); 少阴之阴已伤，阳明之邪不解 (English draft: "The yin of lesser yin is already damaged, and the pathogen in yang brightness remains unresolved.")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 心脾两虚 (xin pi liang xu, "heart and spleen both deficient"); 温养脾胃，抑木和中 (wen yang pi wei yi mu he zhong, "warm and nourish spleen and stomach, restrain wood and harmonize the middle"); 正虚邪伏募原，少阳枢机为病 (zheng xu xie fu mu yuan shao yang shu ji wei bing, "righteous deficiency with pathogen hidden in the moyuan, shaoyang pivot diseased")

### B20. fresh reed rhizome (鲜芦根, xianlugen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 103
- **Aliases (alias_names_zh):** 姜汁拌芦根 (jiang zhi ban lu gen); 干芦根 (gan lu gen); 活水芦根 (huo shui lu gen); 活芦根 (huo lu gen); 白芦根 (bai lu gen); 芦根 (lu gen); 茅芦根 (mao lu gen); 鲜活水芦根 (xian huo shui lu gen); 鲜芦根 (xian lu gen)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.79, n 10
  - `煩躁` (irritability and restlessness)* — lift 3.03, n 4
- **Top formulas (top_formulas_zh):** 千金苇茎汤 (qian jin wei jing tang, "Reed Rhizome Decoction from the Thousand Golden [Prescriptions]"); 西瓜衣 鲜芦根 苡仁 通草 煎送腊矾丸 (English draft: "treatment principle recorded in the case: administration of Wax and Alum Pills with a decoction of watermelon rind, fresh reed rhizome, coix seeds, and rice-paper plant pith"); 芦根 苡仁 桃仁 丝瓜子 葶苈 大枣 (English draft: "Reed rhizome, coix seeds, peach kernels, luffa seeds, lepidium or descurainia seeds, jujube fruit"); ['麻杏石甘汤 (ma xing shi gan tang, "Ephedra, Apricot Kernel, Gypsum, and Licorice Decoction")', '清音汤', '小建中汤 (xiao jian zhong tang, "Minor Center-Building Decoction")', '理肺', '外台茯苓饮 (wai tai fu ling yin, "Outer Terrace Poria Drink")']
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肺痈 (fei yong, "lung abscess"); 风温 (feng wen, "wind-warmth"); 上中湿热 (shang zhong shi re, "damp-heat in the upper and middle jiaos")

### B21. lotus leaf (荷叶, heye)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 68
- **Aliases (alias_names_zh):** 卷心荷叶 (juan xin he ye); 卷荷叶 (juan he ye); 嫩荷叶 (nen he ye); 干荷叶 (gan he ye); 苏薄荷叶 (su bo he ye); 荷叶 (he ye); 薄荷叶 (bo he ye); 金丝荷叶 (jin si he ye); 鲜荷叶 (xian he ye); 鲜金丝荷叶 (xian jin si he ye)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 3.44, n 6
  - `嘔吐` (vomiting) — lift 3.44, n 3
- **Top formulas (top_formulas_zh):** 辛温解散 (English draft: "treatment principle recorded in the case: releasing and dispersing with acrid, warming medicines"); 壮水柔肝，以熄风火 (English draft: "treatment principle recorded in the case: strengthening water and softening the liver to extinguish wind and fire"); 干荷叶 薄荷 象贝 连翘 钩藤 生石膏末 (English draft: "Dried lotus leaf, mint, Zhejiang fritillaria bulb, forsythia fruit, uncaria hooks, powdered raw gypsum"); 六味去萸加二至海参湘莲麦冬川斛 (liu wei qu yu jia er zhi hai shen xiang lian mai dong chuan hu, "Six-Ingredient [Pill] without cornus, with Two Solstices [Herbs], sea cucumber, Hunan lotus seed, ophiopogon and Dendrobium; as recorded")
- **Top patterns (top_patterns_zh):** 风邪客于阳位 (feng xie ke yu yang wei, "wind pathogen lodging in the yang position"); 肝阳化火，上扰清空 (gan yang hua huo shang rao qing kong, "liver yang transforming into fire, harassing the upper clear region"); 邪毒深居血分 (xie du shen ju xue fen, "pathogenic toxin deeply lodged in the blood level"); 肝风 (gan feng, "liver wind")

### B22. hawthorn fruit (山楂, shanzha)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 67
- **Aliases (alias_names_zh):** 南山楂 (nan shan zha); 山楂 (shan zha); 炒山楂 (chao shan zha); 炒黑山楂 (chao hei shan zha)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 10.48, n 18
  - `口燥渴` (dry-mouth-thirst) — lift 3.49, n 3
- **Top formulas (top_formulas_zh):** 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction"); 川连 芦荟 莱菔子 炒山楂 广皮 川楝子 山栀 浓朴（姜汁炒） 青皮 (English draft: "Sichuan coptis rhizome, aloe, radish seeds, stir-fried hawthorn fruit, Guangdong tangerine peel, toosendan fruit, gardenia fruit, magnolia bark stir-fried with ginger juice, green tangerine peel (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 川芎 当归 肉桂 生艾 小茴 茯苓 生香附 南山楂 益母膏丸 (English draft: "Sichuan lovage rhizome, Chinese angelica root, cinnamon bark, raw mugwort, fennel fruit, poria, raw cyperus rhizome, southern hawthorn fruit, motherwort extract pills"); 四物加乳、没，参、芍补脾，熟地、归身滋肾，黄柏、知母、麦冬清心，山楂、陈皮行滞，人乳、童便出入加减，独参汤，二陈加芩、楂、曲，小承气汤，蜜煎导，大承气汤 (English draft: "treatment principle recorded in the case: Four-Substance Decoction with frankincense and myrrh; spleen supplementation with ginseng and peony root; kidney nourishment with prepared rehmannia root and Chinese angelica root body; heart clearing with phellodendron bark, anemarrhena rhizome, and ophiopogon root; movement of stagnation with hawthorn fruit and aged tangerine peel; modifications involving human milk and child's urine; Ginseng Alone Decoction; Two-Aged-Herb Decoction with scutellaria root, hawthorn fruit, and medicated leaven; Minor Order the Qi Decoction; a boiled-honey suppository; Major Order the Qi Decoction")
- **Top patterns (top_patterns_zh):** 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); （大便闭郁热燥结） (da bian bi yu re zao jie, "(stool blocked and stagnant, with dry heat binding)"); 愁郁气血滞 (chou yu qi xue zhi, "sorrow and depression causing qi and blood stagnation"); 新产恶露瘀滞 (xin chan e lu yu zhi, "postpartum lochia stasis")
- **Caution (caution_zh):** 孕婦慎用 (English draft: "registry caution string: caution advised in pregnancy") — ⚠ English (draft translation, awaiting expert review): "use with caution in pregnancy"

### B23. cornelian cherry fruit (山茱萸, shanzhuyu)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 67
- **Aliases (alias_names_zh):** 山茱萸 (shan zhu yu); 山萸肉 (shan yu rou); 炒萸肉 (chao yu rou); 萸肉 (yu rou)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 枇杷叶 半夏 广橘红 青竹茹 茯苓 白粳米 桑叶 花粉 南沙参 川贝 杏仁 生甘草 熟地 牛膝 紫石英 泽泻 茯苓 川斛 沉香汁 萸肉 熟地 牡蛎 丹皮 山药 茯苓 川斛 泽泻 牛膝 玉竹 南沙参 白花粉 川贝 霍石斛 生甘草 桂枝汤去芍加茯苓杏仁 茯苓桂枝汤去芍加米仁 谷芽 半夏曲 广橘白 茯苓 宣木瓜 煨生姜 薄荷 象贝 桔梗 连轺 花粉 生草 桂苓五味甘草汤加紫衣胡桃肉 熟地 天冬 知母 茯神 麦冬 川斛 (English draft: "Loquat leaf, pinellia tuber, Guangdong red outer tangerine peel, green bamboo shavings, poria, white nonglutinous rice, mulberry leaf, trichosanthes root, southern adenophora root, Sichuan fritillaria bulb, apricot kernels, raw licorice root, prepared rehmannia root, achyranthes root, purple fluorite, alisma rhizome, poria, Sichuan dendrobium, agarwood juice, cornelian cherry flesh, prepared rehmannia root, oyster shell, moutan bark, Chinese yam, poria, Sichuan dendrobium, alisma rhizome, achyranthes root, fragrant Solomon's seal rhizome, southern adenophora root, white trichosanthes root, Sichuan fritillaria bulb, Huoshan dendrobium, raw licorice root, Cinnamon Twig Decoction without peony root and with poria and apricot kernels, Poria and Cinnamon Twig Decoction without peony root and with coix seeds, sprouted grain, pinellia leaven, Guangdong white inner tangerine peel, poria, Xuancheng Chinese quince, ember-roasted fresh ginger, mint, Zhejiang fritillaria bulb, platycodon root, forsythia root, trichosanthes root, raw licorice root, Cinnamon, Poria, Schisandra, and Licorice Decoction with purple-skinned walnut kernels, prepared rehmannia root, asparagus root, anemarrhena rhizome, poria with pine root, ophiopogon root, Sichuan dendrobium") [possibly garbled or truncated in the registry]; 桂苓五味甘草汤加胡桃肉 (gui ling wu wei gan cao tang jia hu tao rou, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction with Walnut"); 六味去萸加 豆皮 (liu wei qu yu jia dou pi, "Six-Ingredient [Pill] without cornus, with bean bark; as recorded")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 肺肾二经之不足 (fei shen er jing zhi bu zu, "insufficiency of the lung and kidney meridians"); 肝阴虚 (gan yin xu, "liver yin deficiency"); 肾精损伤，收纳失职 (shen jing sun shang shou na shi zhi, "kidney essence damaged, containment failing")

### B24. gardenia fruit (栀子, zhizi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 64
- **Aliases (alias_names_zh):** 姜汁炒栀子 (jiang zhi chao zhi zi); 山栀子 (shan zhi zi); 栀子 (zhi zi); 炒黑栀子 (chao hei zhi zi); 焦栀子 (jiao zhi zi)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 8.53, n 7
  - `煩躁` (irritability and restlessness)* — lift 3.66, n 3
- **Top formulas (top_formulas_zh):** 小柴胡汤 (xiao chai hu tang, "Minor Bupleurum Decoction"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction"); 生津甘露饮子 (sheng jin gan lu yin zi, "Fluid-Generating Sweet Dew Drink"); 四物汤加柴胡、葛根、升麻、甘草、栀子、黄芩、黄柏 (si wu tang jia chai hu, ge gen, sheng ma, gan cao, zhi zi, huang qin, huang bai, "Four-Substance Decoction with bupleurum, kudzu root, cimicifuga, licorice, gardenia, scutellaria and phellodendron")
- **Top patterns (top_patterns_zh):** 清少阳为主 (qing shao yang wei zhu, "take clearing shaoyang as the main approach"); 燥热之气胜 (zao re zhi qi sheng, "dry-heat qi prevailing"); 伏火 (fu huo, "latent fire"); 瘅疟 (dan nüe, "dan malaria")

### B25. cistanche stem (肉苁蓉, roucongrong)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 54
- **Aliases (alias_names_zh):** 咸苁蓉 (xian cong rong); 干苁蓉 (gan cong rong); 淡苁蓉 (dan cong rong); 肉苁蓉 (rou cong rong); 苁蓉 (cong rong); 鲜苁蓉 (xian cong rong)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭眩` (dizziness or vertigo)* — lift 5.78, n 4
  - `腹痛` (abdominal pain) — lift 3.61, n 5
- **Top formulas (top_formulas_zh):** 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction"); 小温中丸 (xiao wen zhong wan, "Minor Center-Warming Pill"); 真武汤 (zhen wu tang, "True Warrior Decoction"); 茯苓桂枝五味甘草汤加胡桃肉 (fu ling gui zhi wu wei gan cao tang jia hu tao rou, "Poria, Cinnamon Twig, Schisandra and Licorice Decoction plus Walnut Meat")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 中厥 (zhong jue, "middle collapse"); 下焦痿 (xia jiao wei, "lower-jiao flaccidity"); 心肾不交 (xin shen bu jiao, "heart-kidney non-interaction")

### B26. dahurian angelica root (白芷, baizhi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 53
- **Aliases (alias_names_zh):** 白芷 (bai zhi); 香白芷 (xiang bai zhi)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 5.89, n 4
  - `頭痛` (headache) — lift 5.15, n 7
- **Top formulas (top_formulas_zh):** 通圣散 (tong sheng san, "Universal Relief Powder"); 升麻汤 (sheng ma tang, "Cimicifuga Decoction"); 生津甘露饮子 (sheng jin gan lu yin zi, "Fluid-Generating Sweet Dew Drink"); 四物汤加条芩、防风、荆芥、白芷、槐花，橡斗烧灰二钱七分 (English draft: "prescription text with weights, as recorded: Four-Substance Decoction with slender scutellaria root, saposhnikovia root, schizonepeta, dahurian angelica root, and pagoda tree flowers; acorn-cup ash, 2 qian 7 fen")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 三阳合病 (san yang he bing, "concurrent disease of the three yang"); 邪处于中，阳气不司流行 (xie chu yu zhong yang qi bu si liu xing, "pathogen situated in the middle, yang qi not governing circulation"); 风中阳明经之表证 (feng zhong yang ming jing zhi biao zheng, "exterior pattern of wind striking the yangming meridian")

### B27. lophatherum herb (淡竹叶, danzhuye)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 43
- **Aliases (alias_names_zh):** 淡竹叶 (dan zhu ye)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 萆、淡竹叶、瞿麦、赤苓、细木通、蓄 (English draft: "Dioscorea (萆[…]; name truncated in the registry), lophatherum leaf, dianthus, red poria, fine akebia stem, knotgrass ([萹]蓄; name truncated in the registry) (fragment as stored)") [possibly garbled or truncated in the registry]; 萆、淡竹叶、木通、赤苓、茵陈、海金沙、魏 (English draft: "Dioscorea (萆[…]; name truncated in the registry), lophatherum leaf, akebia stem, red poria, capillary wormwood, climbing fern spores, asafoetida ([阿]魏; name truncated in the registry) (fragment as stored)") [possibly garbled or truncated in the registry]; 真武汤 (zhen wu tang, "True Warrior Decoction"); 桂苓五味甘草汤 (gui ling wu wei gan cao tang, "Cinnamon Twig, Poria, Five Flavors and Licorice Decoction")
- **Top patterns (top_patterns_zh):** 温病 (wen bing, "warm disease"); 清少阳为主 (qing shao yang wei zhu, "take clearing shaoyang as the main approach"); （湿热） (shi re, "(damp-heat)"); 湿热 (shi re, "damp-heat")
- **Note (note_zh):** 庫內另見「竹葉」35 案(經典竹葉),基原有別未合併 — English (draft translation, awaiting expert review): "The database also shows 35 cases of 'Zhu Ye' (classical Zhu Ye); the botanical origin differs, so it was not merged"

### B28. fresh cogongrass rhizome (鲜白茅根, xianbaimaogen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 42
- **Aliases (alias_names_zh):** 加茅根 (jia mao gen); 白茅根 (bai mao gen); 茅根 (mao gen); 茅根汁 (mao gen zhi); 茅根肉 (mao gen rou); 鲜茅根 (xian mao gen)
- **Top symptom pairs (top_symptom_pairs):**
  - `煩躁` (irritability and restlessness)* — lift 5.57, n 3
  - `頭痛` (headache) — lift 4.64, n 5
- **Top formulas (top_formulas_zh):** 越婢加术汤，半夏泻心汤，苦辛淡法，越婢加术法，凉开膀胱法，大青龙汤，治上焦法，凉肺以开膀胱法，溢饮例 (English draft: "treatment principle recorded in the case: Yue Maidservant Decoction with Atractylodes; Pinellia Drain the Heart Decoction; management with bitter, acrid, and bland medicines; the Yue Maidservant with Atractylodes approach; cooling to open the bladder; Major Blue Dragon Decoction; management of the upper burner; cooling the lungs to open the bladder; the approach for overflowing fluid retention"); 竹叶石膏汤加味 (zhu ye shi gao tang jia wei, "Bamboo Leaf and Gypsum Decoction with Added Ingredients"); 从阳疸例治之 (English draft: "treatment principle recorded in the case: management according to the approach for yang jaundice"); 生津而不滋，化湿而不燥，清宣淡渗，通利三焦 (English draft: "treatment principle recorded in the case: generating fluids without enriching, transforming dampness without drying, clearing and diffusing with bland drainage, and freeing the three burners")
- **Top patterns (top_patterns_zh):** 风热袭入血分 (feng re xi ru xue fen, "wind-heat invading the blood level"); 邪毒深居血分 (xie du shen ju xue fen, "pathogenic toxin deeply lodged in the blood level"); 水气，湿中生热，酒毒，脾阳不醒 (shui qi shi zhong sheng re jiu du pi yang bu xing, "water qi, heat arising within dampness, alcohol toxin, spleen yang failing to rouse"); 暑湿化热，蕴蒸阳明之里 (shu shi hua re yun zheng yang ming zhi li, "summer dampness transforming into heat, steaming the interior of yangming")

### B29. American ginseng (西洋参, xiyangshen)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 41
- **Aliases (alias_names_zh):** 制西洋参 (zhi xi yang shen); 西洋参 (xi yang shen)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 地黄饮子合竹沥饮化裁 (di huang yin zi he zhu li yin hua cai, "Rehmannia Drink combined with Bamboo Sap Drink, modified"); 归脾汤法 (gui pi tang fa, "Spleen-Restoring Decoction method"); 归脾法合滋肾丸 (gui pi tang fa he zi shen wan, "Spleen-Restoring method combined with Kidney-Nourishing Pill"); 生脉汤 (sheng mai tang, "Pulse-Generating Decoction")
- **Top patterns (top_patterns_zh):** 阴液亏耗，血不养筋，血虚生热，筋热则酸，络热则痛 (yin ye kui hao xue bu yang jin xue xu sheng re jin re ze suan luo re ze tong, "yin fluids depleted, blood failing to nourish the sinews, blood deficiency generating heat, sinew heat causing soreness, collateral heat causing pain"); 阴分大伤，肝阳化风，痰热阻于廉泉 (yin fen da shang gan yang hua feng tan re zu yu lian quan, "yin level greatly damaged, liver yang transforming into wind, phlegm heat obstructing the lianquan"); 三阴亏耗，脾胃生气受戕 (san yin kui hao pi wei sheng qi shou qiang, "three yin depleted, the generating qi of spleen and stomach harmed"); 阴分素亏，君相之火内炽，逼冲任之血妄行，假肺胃为出路。肺受火刑，肺炎叶举，清肃之令，不得下行，颇虑血涌暴脱之险 (yin fen su kui jun xiang zhi huo nei chi bi chong ren zhi xue wang xing jia fei wei wei chu lu fei shou huo xing fei yan ye ju qing su zhi ling bu de xia xing po lü xue yong bao tuo zhi xian, "the yin level habitually deficient, sovereign and minister fires blazing internally, forcing the blood of the chong and ren vessels to flow recklessly, borrowing the lung and stomach as an outlet. The lung suffers punishment by fire, the lung lobes are lifted, the command of clearing and descending cannot move downward, with much concern about the danger of blood gushing and sudden collapse")

### B30. tsaoko fruit (草果, caoguo)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 39
- **Aliases (alias_names_zh):** 煨草果 (wei cao guo); 生草果 (sheng cao guo); 草果 (cao guo); 草果仁 (cao guo ren)
- **Top symptom pairs (top_symptom_pairs):**
  - `腹痛` (abdominal pain) — lift 4.0, n 4
  - `心下痞` (epigastric stuffiness)* — lift 3.33, n 5
- **Top formulas (top_formulas_zh):** 五积散 (wu ji san, "Five Accumulations Powder"); 劫法; 四苓加椒目 浓朴 益智 广皮白 三疟劫截 (English draft: "Si Ling (Four-Herb Powder with Poria) with Sichuan pepper seeds, magnolia bark, alpinia fruit, and the white inner layer of Guangdong tangerine peel; intercepting treatment for tertian malaria (as stored; partly garbled) (fragment as stored)") [possibly garbled or truncated in the registry]; 真武汤 (zhen wu tang, "True Warrior Decoction")
- **Top patterns (top_patterns_zh):** 湿疟 (shi nüe, "damp malaria"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 证型 (zheng xing, "pattern type"); 脾寒厥 (pi han jue, "spleen-cold collapse")
- **Note (note_zh):** 2019 年公告新增 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement"

### B31. Sichuan pepper (花椒, huajiao)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 38
- **Aliases (alias_names_zh):** 川椒 (chuan jiao); 川花椒 (chuan hua jiao); 开口真川椒 (kai kou zhen chuan jiao); 开口花椒 (kai kou hua jiao); 炒川椒 (chao chuan jiao); 炒蜀椒 (chao shu jiao); 炒黑川椒 (chao hei chuan jiao); 花椒 (hua jiao); 蜀椒 (shu jiao); 黑川椒 (hei chuan jiao)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 18.47, n 9; formula `小柴胡汤` (xiao chai hu tang, "Minor Bupleurum Decoction"); basis: "川椒性温，味辛，能温中散寒，止呕逆，故可用于治疗呕吐。" — English (draft translation of the registry sentence, not advice): "Chuan Jiao is warm in nature and pungent in flavor, can warm the middle and disperse cold, and stop vomiting and counterflow; therefore it can be used to treat vomiting."
  - `腹痛` (abdominal pain) — lift 11.29, n 11; formula `四逆散` (si ni san, "Four Reversal Powder"); basis: "川椒性温，味辛，能温中散寒，止呕逆，故可用于治疗腹痛。" — English (draft translation of the registry sentence, not advice): "Chuan Jiao is warm in nature and pungent in flavor, can warm the middle and disperse cold, and stop vomiting and counterflow; therefore it can be used to treat abdominal pain."
- **Top formulas (top_formulas_zh):** 温通络脉法 (English draft: "treatment principle recorded in the case: warming and unblocking the connecting vessels"); 苦辛热法 (English draft: "treatment principle recorded in the case: management with bitter, acrid, and hot medicines"); 桂枝黄连汤 (gui zhi huang lian tang, "Cinnamon Twig and Coptis Decoction"); 疏肝散 (shu gan san, "Liver-Soothing Powder")
- **Top patterns (top_patterns_zh):** 胃虚肝乘 (wei xu gan cheng, "stomach deficiency with liver overacting"); 寒厥 (han jue, "cold collapse"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 肝厥 (gan jue, "liver collapse")

### B32. black sesame seed (黑芝麻, heizhima)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 31
- **Aliases (alias_names_zh):** 三角胡麻 (san jiao hu ma); 大胡麻 (da hu ma); 小胡麻 (xiao hu ma); 炒小胡麻 (chao xiao hu ma); 碧胡麻 (bi hu ma); 胡麻 (hu ma); 黑芝麻 (hei zhi ma)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 6.29, n 5
  - `心悸` (palpitations)* — lift 3.77, n 3
- **Top formulas (top_formulas_zh):** 壮水柔肝，以熄风火 (English draft: "treatment principle recorded in the case: strengthening water and softening the liver to extinguish wind and fire"); 定风珠 (ding feng zhu, "Wind-Settling Pearl"); 大补阴汤 (da bu yin tang, "Great Yin-Supplementing Decoction"); 盐水煮石决明三钱，经霜桑叶二钱，丹皮一钱，黑栀一钱，三角黑胡麻二钱，细生地三钱 (English draft: "prescription text with weights, as recorded: abalone shell boiled in salt water, 3 qian; frost-exposed mulberry leaf, 2 qian; moutan bark, 1 qian; blackened gardenia fruit, 1 qian; three-cornered black sesame seeds, 2 qian; fine raw rehmannia root, 3 qian")
- **Top patterns (top_patterns_zh):** 麻风 (ma feng, "leprosy"); 肝阳化火，上扰清空 (gan yang hua huo shang rao qing kong, "liver yang transforming into fire, harassing the upper clear region"); 养血柔肝，而潜厥阳 (yang xue rou gan er qian jue yang, "nourish blood and soften the liver, and subdue jue yang"); 滋肾水以柔肝木，潜浮阳而安 心神 (zi shen shui yi rou gan mu qian fu yang er an xin shen, "enrich kidney water to soften liver wood, subdue floating yang and calm the heart and spirit")

### B33. perilla leaf (紫苏, zisu)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 29
- **Aliases (alias_names_zh):** 紫苏 (zi su); 紫苏叶 (zi su ye); 苏叶 (su ye)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 10.76, n 4
  - `頭痛` (headache) — lift 5.38, n 4
- **Top formulas (top_formulas_zh):** 越婢加术汤，半夏泻心汤，苦辛淡法，越婢加术法，凉开膀胱法，大青龙汤，治上焦法，凉肺以开膀胱法，溢饮例 (English draft: "treatment principle recorded in the case: Yue Maidservant Decoction with Atractylodes; Pinellia Drain the Heart Decoction; management with bitter, acrid, and bland medicines; the Yue Maidservant with Atractylodes approach; cooling to open the bladder; Major Blue Dragon Decoction; management of the upper burner; cooling the lungs to open the bladder; the approach for overflowing fluid retention"); 麻黄加术汤 (ma huang jia zhu tang, "Ephedra Decoction plus Atractylodes"); 老姜紫苏 (English draft: "Mature ginger, perilla"); 以黄芩 陈皮、木通各一钱五分。苏叶、麻黄、桂枝各一钱。生姜、黄连各五分。甘草二分。 (English draft: "prescription text with weights, as recorded: scutellaria root, aged tangerine peel, and akebia stem, 1 qian 5 fen each; perilla leaf, ephedra, and cinnamon twig, 1 qian each; fresh ginger and coptis rhizome, 5 fen each; licorice root, 2 fen")
- **Top patterns (top_patterns_zh):** 三阳合病 (san yang he bing, "concurrent disease of the three yang"); 梅核气症 (mei he qi zheng, "plum-pit qi pattern"); 水气，湿中生热，酒毒，脾阳不醒 (shui qi shi zhong sheng re jiu du pi yang bu xing, "water qi, heat arising within dampness, alcohol toxin, spleen yang failing to rouse"); 风湿 (feng shi, "wind-dampness")

### B34. mosla herb (香薷, xiangru)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 28
- **Aliases (alias_names_zh):** 夏佐香薷 (xia zuo xiang ru); 细香薷 (xi xiang ru); 陈香薷 (chen xiang ru); 香薷 (xiang ru)
- **Top symptom pairs (top_symptom_pairs):**
  - `口燥渴` (dry-mouth-thirst) — lift 13.93, n 5
  - `頭痛` (headache) — lift 8.36, n 6
- **Top formulas (top_formulas_zh):** 细香薷 连轺 杏仁 飞滑石 橘红 川通 (English draft: "Fine elsholtzia, forsythia root, apricot kernels, water-levigated talc, red outer tangerine peel, clematis stem (chuanmutong)"); 杏仁桂枝汤去芍加茯苓 (xing ren gui zhi tang qu shao jia fu ling, "Apricot Kernel Cinnamon Twig Decoction, removing Peony and adding Poria"); 五苓散 (wu ling san, "Five-Ingredient Powder with Poria"); 黄连香薷饮加减 (huang lian xiang ru yin jia jian, "Coptis and Elsholtzia Drink with Additions and Subtractions")
- **Top patterns (top_patterns_zh):** 暑温伏邪 (shu wen fu xie, "summer-warmth latent pathogen"); 法宜和之 (fa yi he zhi, "the method should harmonize it"); 邪滞互郁，胃气不得下降 (xie zhi hu yu wei qi bu de xia jiang, "pathogen stagnating and mutually depressed, stomach qi unable to descend"); 外受风凉，内蕴伏暑，暑必夹湿，湿与滞阻，阳明为病 (wai shou feng liang nei yun fu shu shu bi jia shi shi yu zhi zu yang ming wei bing, "externally contracting wind-cold, internally containing latent summer heat; summer heat necessarily carries dampness; dampness and stagnation obstructing, with yangming becoming diseased")

### B35. chicken gizzard membrane (鸡内金, jineijin)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 22
- **Aliases (alias_names_zh):** 炒鸡内金 (chao ji nei jin); 炙鸡内金 (zhi ji nei jin); 炙鸡金 (zhi ji jin); 鸡内金 (ji nei jin)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 分消; 通阳; 栀楝萸连元胡乌药旋枳鸡金鳖甲茹橘苓夏等药 (English draft: "Gardenia fruit, toosendan fruit, evodia fruit, coptis rhizome, corydalis tuber, lindera root, inula flowers, bitter orange fruit, chicken gizzard lining, softshell turtle shell, bamboo shavings, tangerine peel, poria, pinellia tuber, other medicines") [possibly garbled or truncated in the registry]; 顺气和中 (English draft: "treatment principle recorded in the case: regulating qi and harmonizing the center")
- **Top patterns (top_patterns_zh):** 疏补中焦 (shu bu zhong jiao, "soothe and supplement the middle jiao"); 暑热内着 (shu re nei zhe, "summer heat internally retained"); 产后臌胀 (chan hou gu zhang, "postpartum abdominal distension"); 和胃醒脾 (he wei xing pi, "harmonize the stomach and rouse the spleen")

### B36. lily bulb (百合, baihe)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 21
- **Aliases (alias_names_zh):** 川百合 (chuan bai he); 白百合 (bai bai he); 百合 (bai he); 苦百合 (ku bai he)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 百合地黄汤 (bai he di huang tang, "Lily and Rehmannia Decoction"); 闭关静养 (English draft: "treatment principle recorded in the case: seclusion and quiet recuperation"); 虎潜意; 西洋参生黄 龙骨牡蛎玉竹百合甘草麦冬生苡仁生扁豆石斛木瓜桑叶蔗浆 (English draft: "American ginseng, raw astragalus (生黄[芪]; name truncated in the registry), fossil bone, oyster shell, fragrant Solomon's seal rhizome, lily bulb, licorice root, ophiopogon root, raw coix seeds, raw hyacinth beans, dendrobium, Chinese quince, mulberry leaf, sugarcane juice") [possibly garbled or truncated in the registry]
- **Top patterns (top_patterns_zh):** 养阳明之阴 (yang yang ming zhi yin, "nourish the yin of yangming"); 湿火 (shi huo, "damp fire"); 证型 (zheng xing, "pattern type"); 百合病 (bai he bing, "lily disease")

### B37. radish seed (莱菔子, laifuzi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 20
- **Aliases (alias_names_zh):** 炒莱菔子 (chao lai fu zi); 莱菔子 (lai fu zi); 陈莱菔子 (chen lai fu zi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 川连 芦荟 莱菔子 炒山楂 广皮 川楝子 山栀 浓朴（姜汁炒） 青皮 (English draft: "Sichuan coptis rhizome, aloe, radish seeds, stir-fried hawthorn fruit, Guangdong tangerine peel, toosendan fruit, gardenia fruit, magnolia bark stir-fried with ginger juice, green tangerine peel (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 真武汤 (zhen wu tang, "True Warrior Decoction"); 苦梗、莱菔子、白蔻仁、橘红、山栀仁、川芎、生姜、葱、莱菔子、蜂蜜、二陈汤加白术、旋复花、麦芽 (English draft: "Platycodon root, radish seeds, white cardamom seeds, red outer tangerine peel, gardenia kernels, Sichuan lovage rhizome, fresh ginger, scallion, radish seeds, honey, Two-Aged-Herb Decoction with white atractylodes rhizome, inula flowers, sprouted barley"); 温药和之 (English draft: "treatment principle recorded in the case: harmonizing with warming medicines")
- **Top patterns (top_patterns_zh):** （大便闭郁热燥结） (da bian bi yu re zao jie, "(stool blocked and stagnant, with dry heat binding)"); 积痰郁滞于肺 (ji tan yu zhi yu fei, "accumulated phlegm stagnating in the lung"); 仿金匮痰饮之病 (fang jin kui tan yin zhi bing, "following the phlegm-rheum disease of the Jin Gui Yao Lue"); 湿郁化热 (shi yu hua re, "damp stagnation transforming into heat")

### B38. galangal rhizome (高良姜, gaoliangjiang)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 20
- **Aliases (alias_names_zh):** 良姜 (liang jiang); 高良姜 (gao liang jiang)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 通补脏腑之阳法 (English draft: "treatment principle recorded in the case: unblocking and supplementing the yang of the solid and hollow organs"); 苦辛热法 (English draft: "treatment principle recorded in the case: management with bitter, acrid, and hot medicines"); 通阳泄浊法 (English draft: "treatment principle recorded in the case: unblocking yang and draining turbidity"); 和阳明兼驱浊阴法 (English draft: "treatment principle recorded in the case: harmonizing yang brightness while expelling turbid yin")
- **Top patterns (top_patterns_zh):** 脾寒厥 (pi han jue, "spleen-cold collapse"); 阳虚损症 (yang xu sun zheng, "yang-deficiency damage pattern"); 肝厥 (gan jue, "liver collapse"); 宜急温之，兼与行太阴之湿 (yi ji wen zhi jian yu xing tai yin zhi shi, "warm it urgently, and also dispel the dampness of taiyin")

### B39. longan aril (龙眼肉, longyanrou)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 19
- **Aliases (alias_names_zh):** 桂元肉 (gui yuan rou); 桂圆肉 (gui yuan rou); 龙眼肉 (long yan rou)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 大补阴汤 (da bu yin tang, "Great Yin-Supplementing Decoction"); 香砂枳术丸 (xiang sha zhi zhu wan, "Costusroot, Amomum, Immature Orange and Atractylodes Pill"); 甘缓益虚 (English draft: "treatment principle recorded in the case: moderation with sweet medicines and supplementation of deficiency"); 阿魏丸（一名鳖甲丸） (a wei wan yi ming bie jia wan, "Asafoetida Pill (also named Turtle Shell Pill)")
- **Top patterns (top_patterns_zh):** 心脾二经不足 (xin pi er jing bu zu, "insufficiency of the heart and spleen meridians"); 少阴肾真空虚 (shao yin shen zhen kong xu, "shaoyin kidney true emptiness and deficiency"); 证型 (zheng xing, "pattern type"); 无一非阴枯阳炽也，此肝火上冒耳，肺胃不降耳，此高年阴血槁枯，少阴肾气不摄，势欲为奔豚，风侵作咳身热，湿痰阴于中焦耳，营枯气阻胃痛，阴亏阳动失血，热伤气，作之咳，劳损嗽甚，气急 (wu yi fei yin ku yang chi ye ci gan huo shang mao er fei wei bu jiang er ci gao nian yin xue gao ku shao yin shen qi bu she shi yu wei ben tun feng qin zuo ke shen re shi tan yin yu zhong jiao er ying ku qi zu wei tong yin kui yang dong shi xue re shang qi zuo zhi ke lao sun sou shen qi ji, "there is nothing that is not yin withering and yang blazing; this is liver fire flaming upward; lung and stomach failing to descend; this is advanced age with yin blood dried up, shaoyin kidney qi failing to contain, with a tendency toward running-piglet; wind invasion causing cough and body heat; damp phlegm obscuring the middle jiao; ying withered and qi obstructed causing stomach pain; yin deficiency with yang stirring and blood loss; heat damaging qi; the resulting cough; overstrain with severe coughing; qi urgency")

### B40. longstamen onion bulb (薤白, xiebai) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 18
- **Aliases (alias_names_zh):** 薤白 (xie bai); 西薤白 (xi xie bai); 鲜薤白 (xian xie bai)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 蒌薤旋赭杏贝栀苑兜铃海竹沥 (English draft: "Trichosanthes fruit, Chinese allium, inula flowers, hematite, apricot kernels, fritillaria bulb, gardenia fruit, aster root, aristolochia fruit, 海[…] (name truncated in the registry), bamboo sap (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 白虎法; 大剂清热涤痰药吞当归龙荟丸 (English draft: "treatment principle recorded in the case: administration of Chinese Angelica, Gentian, and Aloe Pills with a large dose of heat-clearing, phlegm-cleansing medicines"); 薤蒌枳杏旋赭橘半菀茹芦根蛤粉雪羹 (English draft: "Chinese allium, trichosanthes fruit, bitter orange fruit, apricot kernels, inula flowers, hematite, tangerine peel, pinellia tuber, aster root, bamboo shavings, reed rhizome, clam shell powder, Snow Soup") [possibly garbled or truncated in the registry]
- **Top patterns (top_patterns_zh):** 胸脘清阳不运 (xiong wan qing yang bu yun, "clear yang of the chest and epigastrium failing to move"); 胸痹症 (xiong bi zheng, "chest blockade pattern"); 感受金凉 (gan shou jin liang, "contracting metal coolness"); 郁损 (yu sun, "stagnation damage")

### B41. fingered citron (佛手, foshou)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 17
- **Aliases (alias_names_zh):** 佛手 (fo shou); 佛手柑 (fo shou gan); 陈佛手 (chen fo shou); 鲜佛手 (xian fo shou)
- **Top symptom pairs (top_symptom_pairs):**
  - `嘔吐` (vomiting) — lift 18.35, n 4
- **Top formulas (top_formulas_zh):** 桂枝心、仙半夏、左金丸、栝蒌皮、陈皮、薤白头、云茯苓、大砂仁、金铃子、延胡索、枳实炭、炒谷麦芽、陈佛手、神仁丹 (English draft: "Cinnamon twig core, specially prepared pinellia tuber, Left Metal Pill, trichosanthes peel, aged tangerine peel, white allium bulbs, Yunnan poria, large amomum fruit, toosendan fruit, corydalis tuber, charred immature bitter orange fruit, stir-fried sprouted grain and barley, aged finger citron, Shen Ren Dan (神仁丹; uncertain formula name)") [possibly garbled or truncated in the registry]; 炒白芍、金铃子、延胡索、云茯苓、仙半夏、陈广皮、栝蒌皮、薤白头、紫丹参、大砂仁、紫石英、陈佛手、炒谷麦芽 (English draft: "Stir-fried white peony root, toosendan fruit, corydalis tuber, Yunnan poria, specially prepared pinellia tuber, aged Guangdong tangerine peel, trichosanthes peel, white allium bulbs, purple red sage root, large amomum fruit, purple fluorite, aged finger citron, stir-fried sprouted grain and barley"); 开清阳而化浊阴，平肝气而化痰瘀 (English draft: "treatment principle recorded in the case: opening clear yang and transforming turbid yin, calming liver qi and transforming phlegm and blood stasis"); 化肝消毒汤、柴胡清肝汤、复元通气散、六味地黄汤、八珍汤、清肝活瘀汤、疏肝流气饮、舒郁涤痰汤、加味金铃子散 (hua gan xiao du tang, chai hu qing gan tang, fu yuan tong qi san, liu wei di huang tang, ba zhen tang, qing gan huo yu tang, shu gan liu qi yin, shu yu di tan tang, jia wei jin ling zi san, "Transform the Liver and Dispel Toxin Decoction; Bupleurum Liver-Clearing Decoction; Restore the Source and Free Qi Powder; Six-Ingredient Rehmannia Decoction; Eight-Treasure Decoction; Clear the Liver and Move Blood Stasis Decoction; Soothe the Liver and Move Qi Drink; Relieve Constraint and Wash Away Phlegm Decoction; Golden Bell Fruit Powder with Added Ingredients")
- **Top patterns (top_patterns_zh):** 新寒外受，引动厥气上逆，食滞交阻中宫，胃气不得下降 (xin han wai shou yin dong jue qi shang ni shi zhi jiao zu zhong gong wei qi bu de xia jiang, "new cold externally contracted, stirring jue qi upward, food stagnation obstructing the middle palace, stomach qi failing to descend"); 营血本虚，肝气肝阳上升，湿滞未楚，脾胃运化无权 (ying xue ben xu gan qi gan yang shang sheng shi zhi wei chu pi wei yun hua wu quan, "ying blood originally deficient, liver qi and liver yang rising, damp stagnation not yet cleared, spleen and stomach lacking the power of transformation"); 伏梁 (fu liang, "hidden beam"); 证型 (zheng xing, "pattern type")

### B42. pagoda tree flower (槐花, huaihua)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 16
- **Aliases (alias_names_zh):** 槐花 (huai hua); 炒枯六味汤加柿饼炭炒槐花 (chao ku liu wei tang jia shi bing tan chao huai hua); 炒槐花 (chao huai hua); 炒黑槐花 (chao hei huai hua)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 桂七味汤 (gui qi wei tang, "Seven-Ingredient Cinnamon Decoction"); 四物汤加条芩、防风、荆芥、白芷、槐花，橡斗烧灰二钱七分 (English draft: "prescription text with weights, as recorded: Four-Substance Decoction with slender scutellaria root, saposhnikovia root, schizonepeta, dahurian angelica root, and pagoda tree flowers; acorn-cup ash, 2 qian 7 fen"); 大黄酒浸九蒸九晒二两，木耳二两，槐花三两，郁李仁、皂角子、象牙屑、条芩各一两，血余灰、升麻、荆芥各五钱，为末，炼蜜丸，外以四物汤加蒲黄各一两为衣 (English draft: "prescription text with weights, as recorded: rhubarb soaked in wine, steamed nine times and sun-dried nine times, 2 liang; wood ear mushroom, 2 liang; pagoda tree flowers, 3 liang; bush cherry kernels, honey locust seeds, ivory shavings, and slender scutellaria root, 1 liang each; carbonized human hair, cimicifuga rhizome, and schizonepeta, 5 qian each; powdered ingredients in pills bound with refined honey; outer coating of Four-Substance Decoction ingredients plus cattail pollen, 1 liang each")
- **Top patterns (top_patterns_zh):** 湿火 (shi huo, "damp fire"); 胃寒肠热 (wei han chang re, "stomach cold and intestine heat"); 清养肺肾，取金水相生之义 (qing yang fei shen qu jin shui xiang sheng zhi yi, "clear and nourish lung and kidney, following the principle of metal and water generating each other"); 属远血也 (shu yuan xue ye, "it belongs to distant blood bleeding")

### B43. turmeric (姜黄, jianghuang)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 16
- **Aliases (alias_names_zh):** 姜黄 (jiang huang)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 六味去萸加 豆皮 (liu wei qu yu jia dou pi, "Six-Ingredient [Pill] without cornus, with bean bark; as recorded"); 建中汤 (jian zhong tang, "Center-Fortifying Decoction"); 姜黄; 大腹皮、茯苓皮、姜黄、苍术、浓朴、泽泻、木香、乌药、陈皮 (English draft: "Areca husk, poria peel, turmeric rhizome, atractylodes rhizome, magnolia bark, alisma rhizome, costus root, lindera root, aged tangerine peel (as stored; partly garbled)") [possibly garbled or truncated in the registry]
- **Top patterns (top_patterns_zh):** 纯阴之象 (chun yin zhi xiang, "pure yin appearance"); 邪退阴亏 (xie tui yin kui, "pathogen retreating, yin depleted"); 痰火症 (tan huo zheng, "phlegm fire pattern"); 痰积下行 (tan ji xia xing, "phlegm accumulation descending")
- **Note (note_zh):** 2019 年公告新增;片薑黃(溫郁金)明確排除 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement; Pian Jiang Huang (Wen Yu Jin) is explicitly excluded"

### B44. citron (香橼, xiangyuan)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 15
- **Aliases (alias_names_zh):** 陈香橼 (chen xiang yuan); 陈香橼皮 (chen xiang yuan pi); 香橼皮 (xiang yuan pi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 葛仙翁颠倒木金散法加减 (ge xian weng dian dao mu jin san fa jia jian, "Ge the Immortal's Inverted Wood-and-Metal Powder method, modified"); 青皮 郁金 蒲公英 香橼皮 制香附 川芎 枳壳 白芷 制半夏 (English draft: "Green tangerine peel, turmeric root tuber, dandelion, citron peel, processed cyperus rhizome, Sichuan lovage rhizome, bitter orange fruit, dahurian angelica root, processed pinellia tuber"); 制半夏 白蒺藜 青皮 香附 枳壳 云茯苓 川贝母 香橼皮 郁金 砂仁 (English draft: "Processed pinellia tuber, tribulus fruit, green tangerine peel, cyperus rhizome, bitter orange fruit, Yunnan poria, Sichuan fritillaria bulb, citron peel, turmeric root tuber, amomum fruit"); 制方
- **Top patterns (top_patterns_zh):** 肝强土弱 (gan qiang tu ruo, "liver strong, earth weak"); 肝气失疏 (gan qi shi shu, "liver qi losing its free flow"); 气郁 (qi yu, "qi stagnation"); 湿食寒交阻不运 (shi shi han jiao zu bu yun, "dampness, food and cold mutually obstructing and failing to transport")

### B45. rice bean (赤小豆, chixiaodou)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 14
- **Aliases (alias_names_zh):** 杜赤小豆 (du chi xiao dou); 赤小豆 (chi xiao dou)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 分消; 中下分消 (English draft: "treatment principle recorded in the case: dispersing separately through the middle and lower burners"); 五虎汤 (wu hu tang, "Five Tigers Decoction"); 麻黄连翘赤小豆汤 (ma huang lian qiao chi xiao dou tang, "Ephedra, Forsythia and Adzuki Bean Decoction")
- **Top patterns (top_patterns_zh):** 黄胆 (huang dan, "yellow jaundice"); 暑热内着 (shu re nei zhe, "summer heat internally retained"); 气虚中满 (qi xu zhong man, "qi deficiency with middle fullness"); 湿漫三焦 (shi man san jiao, "dampness spreading through the three jiaos")

### B46. Chinese dwarf cherry seed (郁李仁, yuliren)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 14
- **Aliases (alias_names_zh):** 郁李仁 (yu li ren)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 二陈汤加芩、连、白术、桃仁、郁李仁、泽泻 (er chen tang jia qin, lian, bai zhu, tao ren, yu li ren, ze xie, "Two Aged [Herbs] Decoction with scutellaria, coptis, atractylodes, peach kernel, Chinese dwarf cherry seed and alisma"); 小温中丸 (xiao wen zhong wan, "Minor Center-Warming Pill"); 大黄酒浸九蒸九晒二两，木耳二两，槐花三两，郁李仁、皂角子、象牙屑、条芩各一两，血余灰、升麻、荆芥各五钱，为末，炼蜜丸，外以四物汤加蒲黄各一两为衣 (English draft: "prescription text with weights, as recorded: rhubarb soaked in wine, steamed nine times and sun-dried nine times, 2 liang; wood ear mushroom, 2 liang; pagoda tree flowers, 3 liang; bush cherry kernels, honey locust seeds, ivory shavings, and slender scutellaria root, 1 liang each; carbonized human hair, cimicifuga rhizome, and schizonepeta, 5 qian each; powdered ingredients in pills bound with refined honey; outer coating of Four-Substance Decoction ingredients plus cattail pollen, 1 liang each"); 生津清热，下则存阴 (English draft: "treatment principle recorded in the case: generating fluids and clearing heat, with purging to preserve yin")
- **Top patterns (top_patterns_zh):** 胃气不降，肠中不通，腑失传导变化之司 (wei qi bu jiang chang zhong bu tong fu shi chuan dao bian hua zhi si, "stomach qi not descending, the intestine not passing, the fu losing the office of transmission and transformation"); 胃寒肠热 (wei han chang re, "stomach cold and intestine heat"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned"); 湿热 (shi re, "damp-heat")

### B47. Chinese raspberry fruit (覆盆子, fupenzi)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 13
- **Aliases (alias_names_zh):** 覆盆子 (fu pen zi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 固本汤 (gu ben tang, "Origin-Securing Decoction"); 温胆汤 (wen dan tang, "Gallbladder-Warming Decoction")
- **Top patterns (top_patterns_zh):** 阴虚阳动 (yin xu yang dong, "yin deficiency with yang stirring"); 下焦痿 (xia jiao wei, "lower-jiao flaccidity"); 阴损 (yin sun, "yin damage"); 气弱阳微，脾胃少于运化，湿郁生痰，致气机不能灵动 (qi ruo yang wei pi wei shao yu yun hua shi yu sheng tan zhi qi ji bu neng ling dong, "qi weak and yang faint, spleen and stomach deficient in transformation, damp stagnation generating phlegm, so the qi mechanism cannot move freely")

### B48. long pepper fruit (荜茇, biba)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 12
- **Aliases (alias_names_zh):** 荜茇 (bi ba)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 吴萸、半夏、荜茇、淡干姜、生姜汁、广皮白、陈 (English draft: "Evodia fruit, pinellia tuber, long pepper, mild dried ginger, fresh ginger juice, white inner layer of Guangdong tangerine peel, 陈 (unresolved truncated token) (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 温之; 苦辛通法 (English draft: "treatment principle recorded in the case: unblocking with bitter and acrid medicines"); 辛香流气法 (English draft: "treatment principle recorded in the case: moving qi with acrid, aromatic medicines")
- **Top patterns (top_patterns_zh):** 胃阳式微 (wei yang shi wei, "stomach yang declining"); 浊阴上攻厥阴，克阳明 (zhuo yin shang gong jue yin ke yang ming, "turbid yin attacking upward into jue yin, overcoming yangming"); 里寒 (li han, "interior cold"); 浊阴上攻 (zhuo yin shang gong, "turbid yin attacking upward")
- **Note (note_zh):** 2019 年公告新增;蓽撥併入 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement; Bi Ba was merged in"

### B49. field thistle herb (小蓟, xiaoji)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 11
- **Aliases (alias_names_zh):** 小蓟 (xiao ji); 炒小蓟 (chao xiao ji)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 八味丸 (ba wei wan, "Eight-Ingredient Pill")
- **Top patterns (top_patterns_zh):** 酒后忿怒，瘀血痰饮，积于胸膈为病 (jiu hou fen nu yu xue tan yin ji yu xiong ge wei bing, "after wine and anger, stasis blood and phlegm-rheum accumulating in the chest and diaphragm as disease"); 上焦热盛 (shang jiao re sheng, "heat flourishing in the upper jiao"); 上盛下虚 (shang sheng xia xu, "upper excess, lower deficiency"); 瘀血痰饮症 (yu xue tan yin zheng, "blood stasis and phlegm-rheum pattern")

### B50. Chinese olive (青果, qingguo)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 10
- **Aliases (alias_names_zh):** 藏青果 (zang qing guo); 青果 (qing guo); 鲜青果 (xian qing guo)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭痛` (headache) — lift 11.7, n 3
  - `咽痛` (sore throat)* — lift 7.8, n 4
- **Top formulas (top_formulas_zh):** 活水芦根，生冬瓜子，生苡仁杵，川贝母杵，南花粉，花麦冬，姜炒枯芩，旋复花绢包，连皮荸荠，连皮北梨，鲜青果，连核杵，生蛤壳，海浮石 (English draft: "Reed rhizome from flowing water, raw winter melon seeds, pounded raw coix seeds, pounded Sichuan fritillaria bulb, southern trichosanthes root, flowering ophiopogon root, hollow scutellaria root stir-fried with ginger, inula flowers wrapped in silk, water chestnuts with skin, northern pears with skin, fresh Chinese olives pounded with their stones, raw clam shell, sea pumice") [possibly garbled or truncated in the registry]; 整肃肺胃方，凉肾舒肝法 (English draft: "treatment principle recorded in the case: regulation of the lungs and stomach, cooling the kidneys, and soothing the liver"); 当归龙荟丸 (dang gui long hui wan, "Angelica, Dragon's Resin and Aloe Pill"); 西洋参 麦冬 甘草 青果 六味丸 (English draft: "American ginseng, ophiopogon root, licorice root, Chinese olive fruit, Six-Ingredient Pills")
- **Top patterns (top_patterns_zh):** 培土生金，养肺化痰 (pei tu sheng jin yang fei hua tan, "fortify earth to generate metal, nourish the lung and transform phlegm"); 阴虚肝阳偏盛 (yin xu gan yang pian sheng, "yin deficiency with relatively exuberant liver yang"); 痰湿为窠巢，阴亏阳扰 (tan shi wei ke chao yin kui yang rao, "damp phlegm as a nest, with yin deficiency and yang disturbance"); 热伏厥阴，误治而肺亦壅塞 (re fu jue yin wu zhi er fei yi yong se, "heat lodged in jue yin, and erroneous treatment causing the lung also to be blocked")

### B51. dandelion (蒲公英, pugongying)

- **Tier:** B — preliminary fingerprint (初步指紋)
- **support_n:** 10
- **Aliases (alias_names_zh):** 蒲公英 (pu gong ying)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 白虎汤去米草加生地蒲公英益母草黄柏木瓜丝瓜络薏苡 (bai hu tang qu mi cao jia sheng di pu gong ying yi mu cao huang bai mu gua si gua luo yi yi, "White Tiger Decoction, removing rice and licorice, adding Rehmannia, Dandelion, Motherwort, Phellodendron, Chaenomeles, Loofah Sinew, and Coix"); 加味神效栝蒌散 (jia wei shen xiao gua lou san, "Augmented Miraculous Trichosanthes Powder"); 大栝蒌四钱，当归尾二钱，甘草节、蒲公英、贝母、连翘各一钱二分，青皮、柴胡各八分，橘叶五片 (English draft: "prescription text with weights, as recorded: large trichosanthes fruit, 4 qian; Chinese angelica root tails, 2 qian; licorice root nodes, dandelion, fritillaria bulb, and forsythia fruit, 1 qian 2 fen each; green tangerine peel and bupleurum root, 8 fen each; tangerine leaves, 5 leaves"); 青皮 郁金 蒲公英 香橼皮 制香附 川芎 枳壳 白芷 制半夏 (English draft: "Green tangerine peel, turmeric root tuber, dandelion, citron peel, processed cyperus rhizome, Sichuan lovage rhizome, bitter orange fruit, dahurian angelica root, processed pinellia tuber")
- **Top patterns (top_patterns_zh):** 乳岩 (ru yan, "breast rock"); 肝胃之火素盛，热复侵荣 (gan wei zhi huo su sheng re fu qin rong, "the fire of liver and stomach habitually exuberant, with heat again invading the ying level"); 已成脓 (yi cheng nong, "already formed pus"); 证型未提及 (zheng xing wei ti ji, "pattern type not mentioned")

## Tier C — scarce (記錄稀缺) — 17 substances

### C01. mulberry fruit (桑椹, sangshen)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 9
- **Aliases (alias_names_zh):** 桑椹子 (sang shen zi)
- **Top symptom pairs (top_symptom_pairs):**
  - `頭眩` (dizziness or vertigo)* — lift 26.0, n 3
- **Top formulas (top_formulas_zh):** 真元饮 (zhen yuan yin, "True Origin Drink"); 栝蒌桂枝汤 (gua lou gui zhi tang, "Trichosanthes Cinnamon Twig Decoction"); 旋复花汤 (xuan fu hua tang, "Inula Decoction"); 宜通补阳明，舒筋养血 (English draft: "treatment principle recorded in the case: unblocking and supplementing yang brightness, relaxing the sinews, and nourishing the blood")
- **Top patterns (top_patterns_zh):** 下焦痿 (xia jiao wei, "lower-jiao flaccidity"); 肾阴亏虚，心肾不交 (shen yin kui xu xin shen bu jiao, "kidney yin deficiency with heart-kidney non-interaction"); 肝气失疏 (gan qi shi shu, "liver qi losing its free flow"); 湿痰素盛 (shi tan su sheng, "habitual abundance of damp phlegm")

### C02. cassia seed (决明子, juemingzi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 8
- **Aliases (alias_names_zh):** 决明子 (jue ming zi); 草决明 (cao jue ming)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 芩连栀楝滑石丹皮砂仁延胡楂曲银花草决明 (English draft: "Scutellaria root, coptis rhizome, gardenia fruit, toosendan fruit, talc, moutan bark, amomum fruit, corydalis tuber, hawthorn fruit, medicated leaven, honeysuckle flowers, cassia seeds"); 炒川连、炒白芍、白头翁、北秦皮、赤茯苓、枳壳、青木香、草决明、炒驴胶、荆芥炭、通草、荷叶 (English draft: "Stir-fried Sichuan coptis rhizome, stir-fried white peony root, pulsatilla root, northern ash bark, red poria, bitter orange fruit, aristolochia root, cassia seeds, stir-fried donkey-hide gelatin, charred schizonepeta, rice-paper plant pith, lotus leaf")
- **Top patterns (top_patterns_zh):** 化浊熄肝 (hua zhuo xi gan, "transform turbidity and calm the liver"); 风温 (feng wen, "wind-warmth"); 木火上郁 (mu huo shang yu, "wood fire stagnating upward"); 中厥 (zhong jue, "middle collapse")
- **Caution (caution_zh):** 便溏者慎用 (English draft: "registry caution string: caution advised in those with loose stools") — ⚠ English (draft translation, awaiting expert review): "use with caution in those with loose stools"

### C03. pagoda tree flower bud (槐米, huaimi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 7
- **Aliases (alias_names_zh):** 净槐米 (jing huai mi); 槐米 (huai mi); 炒槐米 (chao huai mi); 黑槐米 (hei huai mi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 茅术 川连 黄芩 浓朴 地榆 槐米 (English draft: "Maoshan atractylodes rhizome, Sichuan coptis rhizome, scutellaria root, magnolia bark, sanguisorba root, pagoda tree flower buds (as stored; partly garbled)") [possibly garbled or truncated in the registry]; 补中益气，育阴清化 (English draft: "treatment principle recorded in the case: supplementing the center and boosting qi, nurturing yin, clearing, and transforming"); 调益气阴，清化湿热 (English draft: "treatment principle recorded in the case: regulating and supplementing qi and yin, clearing and transforming damp-heat")
- **Top patterns (top_patterns_zh):** 湿热 (shi re, "damp-heat"); 气虚，阴虚湿热下注，大肠不清 (qi xu yin xu shi re xia zhu da chang bu qing, "qi deficiency; yin deficiency with damp-heat pouring downward; large intestine not clear"); 气阴两虚，大肠湿热留恋 (qi yin liang xu da chang shi re liu lian, "qi and yin both deficient, damp-heat lingering in the large intestine"); 气弱阳微，脾胃少于运化，湿郁生痰，致气机不能灵动 (qi ruo yang wei pi wei shao yu yun hua shi yu sheng tan zhi qi ji bu neng ling dong, "qi weak and yang faint, spleen and stomach deficient in transformation, damp stagnation generating phlegm, so the qi mechanism cannot move freely")

### C04. kelp (昆布, kunbu)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 6
- **Aliases (alias_names_zh):** 昆布 (kun bu); 淡昆布 (dan kun bu)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 柴胡、当归、连翘、黄芩、黄连、牛蒡、三棱、桔梗、花粉、红花十余剂，黄连、海藻、昆布、干葛、石膏、山栀、龙胆、连翘、花粉为丸，六味地黄丸 (English draft: "prescription text with weights, as recorded: bupleurum root, Chinese angelica root, forsythia fruit, scutellaria root, coptis rhizome, burdock, sparganium rhizome, platycodon root, trichosanthes root, and safflower, more than ten doses; pills of coptis rhizome, sargassum, kelp, dried kudzu root, gypsum, gardenia fruit, gentian root, forsythia fruit, and trichosanthes root; Six-Ingredient Rehmannia Pills; no weights specified"); 橘核、昆布各四两，川椒、山栀子炒黑，山楂核各二两，柴胡、小茴香各一两，哺鸡子壳三两，曲糊为丸 (English draft: "prescription text with weights, as recorded: tangerine seeds and kelp, 4 liang each; Sichuan pepper, gardenia fruit stir-fried black, and hawthorn stones, 2 liang each; bupleurum root and fennel fruit, 1 liang each; hatched chicken eggshells, 3 liang; pills bound with medicated-leaven paste")
- **Top patterns (top_patterns_zh):** 肝肾虚热 (gan shen xu re, "liver and kidney deficiency heat"); 痰气结聚 (tan qi jie ju, "phlegm and qi binding and accumulating"); 气瘿 (qi ying, "qi goiter"); 疟疾 (nüe ji, "malaria")

### C05. sword bean (刀豆, daodou)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 5
- **Aliases (alias_names_zh):** 刀豆子 (dao dou zi); 磨刀豆子 (mo dao dou zi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 葛仙翁颠倒木金散法加减 (ge xian weng dian dao mu jin san fa jia jian, "Ge the Immortal's Inverted Wood-and-Metal Powder method, modified"); 指迷茯苓 (zhi mi fu ling, "as recorded: Zhi Mi [Wan] with Poria; name truncated in the registry")
- **Top patterns (top_patterns_zh):** 气郁 (qi yu, "qi stagnation"); 暑湿热秽浊之气 (shu shi re hui zhuo zhi qi, "summer-damp heat and foul turbid qi")

### C06. nutmeg (肉豆蔻, roudoukou)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 肉豆蔻 (rou dou kou)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 苓姜术桂汤 (ling jiang zhu gui tang, "Poria, Ginger, Atractylodes and Cinnamon Decoction"); 参苓白术散 (shen ling bai zhu san, "Ginseng, Poria and Atractylodes Macrocephala Powder")
- **Top patterns (top_patterns_zh):** 产中劳力以伤其胃 (chan zhong lao li yi shang qi wei, "overexertion during childbirth harming the stomach"); 寒湿之痰凝滞 (han shi zhi tan ning zhi, "cold-damp phlegm congealing and stagnating")

### C07. boat-fruited sterculia seed (胖大海, pangdahai)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 胖大海 (pang da hai)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** 风邪犯肺 (feng xie fan fei, "wind pathogen attacking the lung"); 清燥以育阴 (qing zao yi yu yin, "clear dryness to nurture yin"); 阴虚 (yin xu, "yin deficiency")
- **Caution (caution_zh):** 便溏者慎用 (English draft: "registry caution string: caution advised in those with loose stools") — ⚠ English (draft translation, awaiting expert review): "use with caution in those with loose stools"

### C08. Siberian Solomon's seal rhizome (黄精, huangjing)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 制黄精 (zhi huang jing); 黄精 (huang jing)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 若内伤累及于肺而致咳者 (English draft: "If internal injury extends to the lungs and causes coughing (fragment as stored)") [possibly garbled or truncated in the registry]; 甘缓益虚 (English draft: "treatment principle recorded in the case: moderation with sweet medicines and supplementation of deficiency")
- **Top patterns (top_patterns_zh):** 证型 (zheng xing, "pattern type"); 阴液亏耗，虚火上炎 (yin ye kui hao xu huo shang yan, "yin fluids depleted, deficient fire flaming upward")

### C09. astragalus root (黄芪, huangqi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 黄芪 (huang qi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 归脾汤去木香，及大补丸煎 (gui pi tang qu mu xiang, ji da bu wan jian, "Spleen-Restoring Decoction without costusroot, and Great Supplementing Pill decoction"); 补中益气汤 (bu zhong yi qi tang, "Center-Supplementing Qi-Boosting Decoction"); 补中益气及地黄丸 (bu zhong yi qi ji di huang wan, "Supplement the Center and Boost Qi Formula, and Rehmannia Pills") [possibly garbled or truncated in the registry]
- **Top patterns (top_patterns_zh):** 神消于上精消于下 (shen xiao yu shang jing xiao yu xia, "spirit wasting above and essence wasting below"); 气虚 (qi xu, "qi deficiency"); 宜补中益气以滋化源 (yi bu zhong yi qi yi zi hua yuan, "supplement the middle and boost qi to nourish the source of transformation")

### C10. saffron (西红花, xihonghua)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 3
- **Aliases (alias_names_zh):** 藏红花 (zang hong hua)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 藿香梗 仙半夏 姜川连 两头尖 淡吴萸 赤茯苓 枳实炭 延胡索 生蒲黄 藏红花 五灵脂 福泽泻 荸荠梗 滋肾通关丸 (English draft: "Patchouli stems, specially prepared pinellia tuber, ginger-processed Sichuan coptis rhizome, anemone rhizome, mild evodia fruit, red poria, charred immature bitter orange fruit, corydalis tuber, raw cattail pollen, saffron, flying squirrel droppings, Fujian alisma rhizome, water chestnut stems, Nourish the Kidneys and Open the Gates Pills"); 和营去瘀，化湿通络 (English draft: "treatment principle recorded in the case: harmonizing nutritive qi, removing blood stasis, transforming dampness, and unblocking the connecting vessels")
- **Top patterns (top_patterns_zh):** 通阴络法 (tong yin luo fa, "method for unblocking the yin collaterals"); 病本湿温，寒凉郁遏，湿浊阻于中宫，旧瘀积于下焦 (bing ben shi wen han liang yu e shi zhuo zu yu zhong gong jiu yu ji yu xia jiao, "the root of the disease is damp-warmth; cold and cooling suppressing it; turbid damp obstructing the middle palace; old stasis accumulating in the lower jiao"); 蕴湿凝结厥阴之络，营卫不从，缠绵之症 (yun shi ning jie jue yin zhi luo ying wei bu cong chan mian zhi zheng, "accumulated dampness congealing in the jue yin collaterals, ying and wei not following, a lingering pattern")
- **Note (note_zh):** 2019 年公告新增;藏紅花併入 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement; Zang Hong Hua was merged in"

### C11. star anise (八角茴香, bajiaohuixiang)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 2
- **Aliases (alias_names_zh):** 大茴香 (da hui xiang)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** 下焦痿 (xia jiao wei, "lower-jiao flaccidity"); 证型 (zheng xing, "pattern type")

### C12. purslane herb (马齿苋, machixian)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 2
- **Aliases (alias_names_zh):** 马齿苋 (ma chi xian)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 羚羊角散 (ling yang jiao san, "Antelope Horn Powder"); 育阴化疠汤 (yu yin hua li tang, "Yin-Nourishing and Leprosy-Transforming Decoction")
- **Top patterns (top_patterns_zh):** 毒疠 (du li, "toxic pestilence"); 阴虚湿热 (yin xu shi re, "yin deficiency with damp-heat")

### C13. black pepper (黑胡椒, heihujiao)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 2
- **Aliases (alias_names_zh):** 白胡椒 (bai hu jiao); 胡椒 (hu jiao)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 胡椒汤 (hu jiao tang, "Black Pepper Decoction"); 二陈汤 (er chen tang, "Two Aged [Herbs] Decoction")
- **Top patterns (top_patterns_zh):** none recorded in the registry
- **Note (note_zh):** 「胡椒」古醫案未分黑白,已合併計數 — English (draft translation, awaiting expert review): "For 'Hu Jiao' (pepper), black and white were not distinguished in the old medical cases; it has been merged for counting"

### C14. ginkgo seed (白果, baiguo)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 白果肉 (bai guo rou)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry

### C15. white hyacinth bean flower (白扁豆花, baibiandouhua)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 扁豆花 (bian dou hua)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 黄金汤 (huang jin tang, "Golden Decoction")
- **Top patterns (top_patterns_zh):** 暑湿内侵，腑气阻遏 (shu shi nei qin fu qi zu e, "summer dampness internally invading, fu qi obstructed")

### C16. honey (蜂蜜, fengmi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 蜂蜜 (feng mi)
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** 苦梗、莱菔子、白蔻仁、橘红、山栀仁、川芎、生姜、葱、莱菔子、蜂蜜、二陈汤加白术、旋复花、麦芽 (English draft: "Platycodon root, radish seeds, white cardamom seeds, red outer tangerine peel, gardenia kernels, Sichuan lovage rhizome, fresh ginger, scallion, radish seeds, honey, Two-Aged-Herb Decoction with white atractylodes rhizome, inula flowers, sprouted barley")
- **Top patterns (top_patterns_zh):** 积痰郁滞于肺 (ji tan yu zhi yu fei, "accumulated phlegm stagnating in the lung")
- **Caution (caution_zh):** 嬰兒禁用 (English draft: "registry caution string: contraindicated in infants");糖尿病控制攝入 (English draft: "registry caution string: restricted intake specified in diabetes") — ⚠ English (draft translation, awaiting expert review): "prohibited in infants; control intake in diabetes"

### C17. torreya seed (榧子, feizi)

- **Tier:** C — scarce (記錄稀缺)
- **support_n:** 1
- **Aliases (alias_names_zh):** 榧子 (fei zi)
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
- **Note (note_zh):** 庫內「白芥子」29 案為不同物質,未合併 — English (draft translation, awaiting expert review): "The 29 cases of 'Bai Jie Zi' in the database are a different substance and were not merged"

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
- **Note (note_zh):** 目錄品為葉;庫內「杜仲」為樹皮入藥約 128 案,屬藥材,未計入 — English (draft translation, awaiting expert review): "The catalog item is the leaf; 'Du Zhong' in the database, used as bark, appears in about 128 cases; it is a medicinal material and was not counted"

### D13. sand ginger rhizome (山柰, shannai) ⚠

- ⚠ **Confidence: review** — English common name flagged for expert review (`confidence: "review"`).
- **Tier:** D — no record in corpus (全庫無記錄)
- **support_n:** 0
- **Aliases (alias_names_zh):** none recorded in the registry
- **Top symptom pairs (top_symptom_pairs):** none recorded in the registry
- **Top formulas (top_formulas_zh):** none recorded in the registry
- **Top patterns (top_patterns_zh):** none recorded in the registry
- **Note (note_zh):** 2019 年公告新增 — English (draft translation, awaiting expert review): "New addition in the 2019 announcement"

> Guardrail carried by every chapter: this volume teaches the domain; audit/benchmark material
> appears only where the source asset requires it, labeled as instrumentation.

## Index of the 102 substances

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

### The same index sorted by pinyin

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
