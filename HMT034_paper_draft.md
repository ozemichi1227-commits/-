# HMT-034 論文用ドラフト（HDLEC メタボローム）

作成 2026-12-16、**2026-12-28 改訂**。数値はすべて GIFUU-HMT-034 測定データから本解析が再計算したもの。
**改訂版は HMT 追加提供ファイル `GIFUU-HMT-034_追加情報.xlsx`（生ピーク面積値＋内部標準値）のフル桁データに基づく。**
報告書 表2 の丸め値に由来する誤差は解消済み。詳細と限界は `HMT034_2axis_memo.md` §10 を参照。

---

## 0. 結論の格付け（日本語・編集方針）

この12検体のデータで**書けること**と**書けないこと**を先に固定する。

### A. 書ける（複数の独立した手法が一致、または FDR 通過）

| 主張 | 根拠 | 強さ |
|---|---|---|
| KRAS 発現により SAH が低下する | 0.39x, *P*=0.0011, **FDR q=0.050**（492中の q<0.10 通過12件）。leave-one-out でも全パターンで *P*<0.05（492中7件のみ） | 強 |
| SAH の低下は MEK 阻害で戻らない | trametinib/DMSO 1.04x, *P*=0.87 | 強 |
| trametinib は SAM を低下させる（対照 GFP より低い） | 0.43x *P*=0.0049／vs GFP 0.50x *P*=0.016。同一測定日（11/25）内でも trametinib 009 は DMSO 3検体すべてを下回る | 強 |
| KRAS で上昇し MEK 阻害で低下する代謝物群が存在する | 両対比 *P*<0.05 の16件のうち 14件が KRAS↑/tram↓、同方向は 0件、二項検定 *P*=0.0042 | 中 |
| S7P は MEK 依存 | trametinib 0.59x, *P*=0.00035, **FDR q=0.101**（閾値 0.10 のすぐ上）。leave-one-out は全パターンで *P*<0.05（492中3件のみ） | 中 |
| 糖ヌクレオチドが PC2（KRAS 軸）に沿ってまとまる | UDP-GlcA 4位, UDP-HexNAc 17位, CMP-NeuNAc 18位/492 | 中 |

### B. 書けない（データが支えない）

- ❌「MEK 阻害が KRAS 代謝リプログラミングを巻き戻す」
  → 492ピーク全体（両対比が計算できた351件）の log2 比の相関は Pearson *r* = −0.067 (*P*=0.21)、Spearman ρ = +0.016 (*P*=0.76)。全体としては巻き戻っていない。
- ❌「SAM/SAH 比が KRAS で上昇し MEK 阻害で正常化する」
  → 比は確かにそう動くが、分子と分母が別々の理由で動いた数値上の一致。SAM と SAH を分けて示す。
- ❌「UDP-HexNAc が有意に上昇する」
  → **フル桁で *P*=0.060、FDR q=0.27**。492ピークの中では個別に有意ではない。
  （旧ドラフトの *P*=0.053 は報告書の丸め値から計算した誤り。報告書記載の 0.060 が正しい。）
- ❌「ヘキソサミン生合成経路が活性化している」
  → 静的プール量であり、フラックスではない。GlcNAc-1P は不変（1.20x, *P*=0.46）。
- ❌「S7P 上昇＝ペントースリン酸経路の活性化」
  → R5P・Ru5P・6PG が動いていない。加えて S7P の KRAS 側は検体006に依存（除外で *P*=0.056）。
- ❌ KRAS 群と DMSO 群を合算した n=6 での検定
  → GFP がバッチA にしかないため交絡する。

### C. 査読で必ず突かれる点と、現時点の答え

1. **n=3、多重検定** → FDR を明示し、q<0.1 を通ったものだけを主張に使う。
2. **2つの独立実験（KRAS/GFP と trametinib/DMSO）のバッチ差** → PC1（34.2%）がバッチ軸。
   対比はバッチ内で完結させたことを Methods に明記する。
   **測定側の要因は除外済み**：アニオンモードは全12検体が 2026-11-26 の単一ラン（注入順との相関 ρ=−0.40, *P*=0.20）、
   カチオンモードの測定日差は内部標準正規化後に検出されない（アニオンを検体内対照とした日固有シフト *P*=0.20）。Figure S1 参照。
3. **対照群 GFP の検体006 が外れ値**（z>2 が87ピーク、他は0–18） → 感度分析を Supplementary に。
   SAH・UDP-HexNAc・ポリアミンは006非依存、S7P のみ依存。
   **原因は内部標準ではない**：006 の内部標準面積は平均より 6.7%(anion)／9.2%(cation) 低いだけで、
   実測の全体的な押し上げ（+0.45／+0.59 log2）の 22–24% しか説明しない（Figure S1d）。
   相対面積値が細胞数で正規化されていない（面積÷内部標準のみ）ため、**回収細胞数の差が最有力の候補**。回収時細胞数の実測値が要る。
4. **検体001 に夾雑物混入**（Nicotine, Phthalic acid, Triethanolamine 等が001で突出） → 同上。
5. **trametinib 群の群内不均一**（008 が DMSO 側にクラスタ） → 曝露条件の記録を確認のうえ記載。
6. **trametinib の濃度・曝露時間が報告書に無い** → Methods に必ず補う（現在は未確認）。
7. **DMSO 群3検体がすべてカチオン再測定日（11/25）に測定されている** → 設計上の交絡として Limitations に明記。
   検証では影響が検出されなかったが（上記2）、交絡自体は隠さず書く。

### D. この図を Main にするか Supplementary にするか

現状の推奨は **Supplementary、あるいは Main に置くなら "exploratory metabolomic profiling" と明示**。
Main の主張として立てるには最低限、以下のいずれかが要る。

- 独立した生物学的反復（別日・別継代）での SAH 低下と糖ヌクレオチド上昇の再現
- ¹³C-グルコースまたは ¹³C-グルタミン トレーサーによる HBP フラックスの直接測定
- SAH 低下に対応する分子表現型（例：global H3K27me3/H3K9me2、O-GlcNAc 修飾の Western）
- MTAP/AHCY など SAH 代謝酵素の発現確認

---

## 1. Methods（英文草稿）

### Metabolome analysis

Human dermal lymphatic endothelial cells (HDLEC) were assigned to four groups
(n = 3 per group): KRAS-expressing cells, GFP-expressing control cells, and
KRAS-expressing cells treated with trametinib or with DMSO vehicle.
**[要補記（実験記録から）：KRAS 変異体の種別（G12V など）、発現系と GFP 対照のベクター骨格、
trametinib の濃度・曝露時間・DMSO 終濃度、HDLEC の購入元/ロット・継代数・培地、
播種密度、回収日（2セットが別日か）、および回収時細胞数の実測値（検体001〜012）]**
**回収時細胞数は必須**：相対面積値は細胞数で正規化されていないため、検体間の回収細胞数の差が
そのまま全代謝物に比例して乗る（検体006 の挙動の主要な候補）。
The KRAS/GFP comparison and the trametinib/DMSO comparison were performed as two
independent experiments; all statistical contrasts were therefore restricted to
within-experiment comparisons.

Capillary electrophoresis Fourier-transform mass spectrometry (CE-FTMS) was performed
by Human Metabolome Technologies (Tsuruoka, Japan) in both cation and anion modes
(Agilent CE system coupled to a Q Exactive Plus; fused-silica capillary, 50 µm i.d. × 80 cm;
CE voltage 30 kV; scan range *m/z* 60–900 for cation and 70–1,050 for anion mode).
After removal of culture medium and two washes, cells (1 × 10⁶ per sample) were extracted
in methanol containing 1 µM internal standards, centrifuged (2,300 × g, 4 °C, 5 min) and
ultrafiltered (9,100 × g, 4 °C); the filtrate was lyophilised and reconstituted in water.
Peaks with a signal-to-noise ratio ≥ 3 were extracted with MasterHands and annotated against
the HMT metabolite library within ± 0.5 min of migration time and ± 5 ppm of *m/z*.
Relative areas were obtained by dividing each peak area by the area of the corresponding
internal standard; no further normalisation to cell number was applied. A total of 492 peaks
(251 cation, 241 anion) were annotated, and 96 metabolites were quantified against
single-point calibration. All analyses in this study were performed on the unrounded peak
areas and internal standard areas provided by HMT.

All 12 samples were analysed in anion mode in a single run on 26 November 2026, in an order
interleaved across groups. In cation mode, seven samples (001–004, 006–008) were analysed on
24 November and the remaining five (005, 009–012) were re-analysed on 25 November. Because
the anion data carry no between-day component, the day-specific shift in cation mode was
isolated for each sample as the difference between its median cation and median anion
log₂ deviation from the other 11 samples; this shift did not differ between the two cation
days (+0.04 vs −0.05 log₂; Welch *P* = 0.20). Within the single anion run, injection order was
not associated with the per-sample median shift (Spearman ρ = −0.40, *P* = 0.20).
Technical quality metrics are shown in Supplementary Fig. S1.

### Statistics

Group comparisons used Welch's *t*-test on relative areas, computed separately for the two
within-experiment contrasts (KRAS vs GFP; trametinib vs DMSO). Peaks below the detection
limit were treated as missing, and a peak was tested only when detected in at least two of
three replicates in both groups being compared (379 and 364 peaks for the two contrasts).
*P* values were corrected for multiple testing across all tested peaks within each contrast
using the Benjamini–Hochberg procedure; *q* < 0.10 was considered significant and
*q* < 0.25 is reported as suggestive. Principal component analysis and hierarchical
clustering (peak-wise standardisation to μ = 0, σ = 1) were performed by HMT. Principal
component analysis was additionally recomputed separately for anion- and cation-mode peaks
to test whether the leading component reflected the analytical batch.
Concordance of direction between the two contrasts was assessed by an exact binomial test
on peaks reaching *P* < 0.05 in both. Sensitivity analyses excluding individual replicates
are provided in Supplementary Table S2. Analyses were performed in Python 3.13
(SciPy 1.18).

---

## 2. Results（英文草稿）

### Exploratory metabolomic profiling of KRAS-expressing HDLEC

To ask whether KRAS expression reshapes the metabolism of lymphatic endothelial cells, we
profiled 12 HDLEC samples by CE-FTMS, yielding 492 annotated peaks. Principal component
analysis separated the two independent experiments along PC1 (34.2% of variance), whereas
PC2 (18.4%) tracked KRAS status: the KRAS effect (KRAS minus GFP) and the MEK-inhibition
effect (trametinib minus DMSO) were +19.9 and −8.9 along PC2, with a difference of only
−0.6 between experiments (Fig. 1a). All subsequent comparisons were therefore made within
each experiment.

### KRAS lowers S-adenosylhomocysteine independently of MEK

Among 379 peaks tested in the KRAS versus GFP contrast, 12 reached *q* < 0.10. These
included S-adenosylhomocysteine (SAH), which fell to 0.39-fold of control
(*P* = 0.0011, *q* = 0.050), whereas S-adenosylmethionine (SAM) was unchanged
(1.00-fold, *P* = 1.00) (Fig. 1d, g). SAH was also one of only seven peaks whose
significance survived removal of any single replicate. Trametinib did not restore SAH
(1.07-fold versus DMSO, *P* = 0.79) but lowered SAM to 0.43-fold
(*P* = 0.0049), to below the level of GFP control cells (0.50-fold, *P* = 0.016).
Because the three DMSO samples were all analysed on the second cation-mode day, we
confirmed that the SAM reduction was not a run-order artefact: within that day alone, the
single trametinib sample had a lower SAM level than every DMSO sample (0.36-fold), and the
day-2 members of the GFP and trametinib groups were, if anything, below their day-1
counterparts (0.79- and 0.79-fold). The SAM/SAH ratio in trametinib-treated cells
(19.3 ± 2.3) was therefore indistinguishable from GFP control (17.6 ± 1.4, *P* = 0.35)
despite both metabolites being approximately half of control, and we do not interpret this
ratio further.

### A subset of KRAS-responsive metabolites is MEK-dependent

Across all 492 peaks, the KRAS effect and the MEK-inhibition effect were not correlated
(Pearson *r* = −0.067, *P* = 0.21; Spearman ρ = +0.016, *P* = 0.76, on log₂ ratios),
indicating that MEK inhibition does not globally reverse the KRAS-associated metabolic
profile. However, among the 16 peaks reaching *P* < 0.05 in both contrasts, the direction
was almost uniformly discordant: 14 peaks elevated by KRAS were reduced by trametinib, none
showed the opposite pattern, and the remaining two were reduced in both contrasts (exact
binomial *P* = 0.0042) (Fig. 1b). This set included sedoheptulose 7-phosphate
(2.44-fold with KRAS; 0.59-fold with trametinib, *P* = 0.00035, *q* = 0.101 — the smallest
*q* value in that contrast, together with XMP), N¹,N⁸-diacetylspermidine (7.85-fold;
0.68-fold), IMP, GMP, CMP, CDP, NMN, CDP-choline, glycerol 3-phosphate,
3-hydroxy-3-methylglutaric acid, N-acetylglutamic acid and three γ-glutamyl dipeptides
(Fig. 1e, f; Supplementary Table S1). No peak reached *q* < 0.10 in the trametinib versus
DMSO contrast; sedoheptulose 7-phosphate and XMP were nonetheless the only two peaks of
that contrast, together with β-hydroxyisovaleric acid, whose significance survived removal
of any single replicate.

### Nucleotide sugars co-vary with KRAS status

Nucleotide sugars ranked among the highest PC2 loadings: UDP-glucuronic acid (+0.94, rank
4 of 492), UDP-HexNAc (+0.88, rank 17), CMP-N-acetylneuraminate (+0.88, rank 18),
dTDP-glucose (+0.88), UDP (+0.87), CDP (+0.87) and GlcNAc-1-phosphate (+0.75, rank 53),
and hierarchical clustering placed UDP-HexNAc, CMP-N-acetylneuraminate, dTDP-glucose and
GlcNAc-6-phosphate in one contiguous block. UDP-HexNAc was 3.84-fold higher in
KRAS-expressing cells, but this did not reach significance (*P* = 0.060, *q* = 0.27), and
GlcNAc-1-phosphate was unchanged (1.21-fold, *P* = 0.45) (Fig. 1c). The peak at
*m/z* 606.075 was annotated as both UDP-N-acetylglucosamine and UDP-N-acetylgalactosamine
and is therefore reported as UDP-HexNAc. We therefore regard the
coordinated behaviour of the nucleotide-sugar pool as a hypothesis to be tested by
flux measurement rather than as an established increase in hexosamine biosynthesis.

---

## 3. Figure legend（英文草稿）

**Figure 1. Exploratory metabolomic profiling of KRAS-expressing HDLEC.**
(**a**) Principal component analysis of 492 annotated peaks across 12 samples
(n = 3 per group). PC1 separates the two independent experiments; PC2 tracks KRAS status.
(**b**) Relationship between the KRAS effect (log₂ KRAS/GFP) and the MEK-inhibition effect
(log₂ trametinib/DMSO) for 351 peaks quantifiable in both contrasts. Red, peaks reaching
*P* < 0.05 in both contrasts and elevated by KRAS (14 of 16 concordant peaks are reduced by
trametinib; exact binomial *P* = 0.0042). (**c**) Nucleotide sugars, expressed as fold change
relative to the GFP group. (**d**) SAM and SAH, relative to GFP. (**e–g**) Individual
metabolites illustrating MEK-dependent (**e**, **f**) and MEK-independent (**g**)
responses. Bars are mean ± s.d. of three biological replicates; dots are individual samples.
Welch's *t*-test within each experiment: **P* < 0.05, ***P* < 0.01, ****P* < 0.001;
n.s., not significant. Note that the KRAS versus GFP comparison for sedoheptulose
7-phosphate in (**e**) is sensitive to one control replicate (Supplementary Table S2).

**Supplementary Table S1.** Relative areas, fold changes, Welch's *t*-test *P* values and
Benjamini–Hochberg *q* values for all 492 annotated peaks in both contrasts.
（＝ `HMT034_492peak_screen.csv`）

**Supplementary Table S2.** Leave-one-replicate-out sensitivity analysis for both contrasts
(each of the 12 samples removed in turn). （＝ `HMT034_TableS2_sensitivity.csv`）

**Supplementary Figure S1. Technical quality of the CE-FTMS run.**
(**a**) Internal standard peak areas for all 12 samples in anion and cation mode; shading
marks the five samples re-analysed in cation mode on 25 November 2026.
(**b**) Day-specific shift in cation mode, isolated for each sample as the difference between
its median cation and median anion log₂ deviation from the other 11 samples; the anion run
contains no between-day component and therefore serves as a within-sample control. The shift
does not differ between cation days (Welch *P* = 0.20). (**c**) Injection order within the
single anion run versus the per-sample median shift (Spearman ρ = −0.40, *P* = 0.20).
(**d**) Sample 006: the observed global elevation relative to the other 11 samples compared
with the elevation predicted from its low internal standard area; the internal standard
accounts for only 22% (anion) and 24% (cation) of the observed shift.
（＝ `HMT034_FigureS1_technical.png` / `.pdf`）

Leave-one-out の結果は FDR とおおむね一致した。**どの1検体を除いても *P* < 0.05 を保つのは、
対比1 で 7/492、対比2 で 3/492。** 対比1 の7件は Adenine, Aspartame,
N-Acetylgalactosamine 4-sulfate-1, S-(2-Carboxyethyl)cysteine, **S-Adenosylhomocysteine**,
Thr-Asp, Tyr-Arg（いずれも FDR q<0.10 の12件に含まれる）。
対比2 の3件は **Sedoheptulose 7-phosphate**, **XMP**, β-Hydroxyisovaleric acid-1
（前2者は対比2 の q 最小値 0.101 の2件と一致）。
**独立した2つの頑健性指標（BH-FDR と leave-one-out）が同じ集合を指している**ことは、
Results で一文述べる価値がある。

**Supplementary Figure S1.** PCA loadings and hierarchical clustering heatmap.
（＝ `HMT034_PCA_loadings.png` と `HMT034_HCA.png`）

---

## 4. Discussion に入れるべき限界（英文草稿）

This metabolomic analysis is exploratory and has several limitations. Three biological
replicates per group give limited power: 12 peaks reached *q* < 0.10 in the KRAS versus GFP
contrast and none did so in the trametinib versus DMSO contrast. The KRAS/GFP and
trametinib/DMSO comparisons were performed as separate experiments, which precludes direct
comparison of absolute levels between them, and the leading principal component (34.2% of
variance) separates these two experiments rather than tracking KRAS status.

Relative areas were normalised to internal standards but not to cell number, so differences
in the number of cells harvested propagate proportionally to every metabolite. One control
replicate showed a uniform elevation of all peaks (median +0.45 log₂ in anion and +0.59 log₂
in cation mode; 87 peaks with *z* > 2, compared with 0–18 in all other samples), of which
only about one quarter is attributable to its lower internal standard area; a difference in
harvested cell number is the most likely remaining explanation. Sensitivity analysis showed
that the SAH, nucleotide-sugar and polyamine findings were robust to its exclusion, whereas
the KRAS-associated increase in sedoheptulose 7-phosphate was not. Exogenous compounds,
including a plasticiser and other non-endogenous species, were among the most strongly
ranked peaks in one sample, indicating a handling-related systematic difference that may
inflate effect sizes; blank-extract data were not available to establish their origin.

In cation mode, five samples were re-analysed on a second day, and all three DMSO samples
fell on that day, so measurement day is partially confounded with treatment group in that
mode. Using the anion run — in which all 12 samples were analysed together on a single day —
as a within-sample control, no day-specific systematic shift was detectable (*P* = 0.20),
and the reduction of SAM by trametinib was reproduced within the second day alone; we
nonetheless report the confounding explicitly. Peaks below the detection limit were treated
as missing rather than zero, which removes the least abundant metabolites from the analysis.

Finally, metabolite pool sizes do not report pathway flux; isotope-tracing experiments
will be required to establish whether the nucleotide-sugar changes reflect increased
hexosamine biosynthetic activity.

---

## 5. 次にやるべき実験（優先順）

1. **生物学的反復の追加**（別日・別継代で KRAS/GFP、同一バッチ内に trametinib/DMSO も入れる）
   → バッチ交絡が消え、4群を1回の実験で比較できる。これが最も効く。
2. **¹³C₆-グルコース／¹³C₅-グルタミン トレーサー** → UDP-HexNAc の合成速度を直接測る。
   現在の「プールが増えている」は、合成増でも消費減でも説明がつく。
3. **SAH 低下の分子表現型** → AHCY/MTAP の発現、global ヒストンメチル化（H3K27me3 等）。
   SAH は methyltransferase の product inhibitor なので、低下は脱抑制を意味しうる。
4. **O-GlcNAc 修飾の Western**（RL2 など） → 糖ヌクレオチド側の表現型の裏付け。
5. **trametinib の用量・時間依存性** → 現在の1条件では MEK 依存性の強さを定量できない。

---

## 6. 本ドラフトの来歴

- 数値の出典：Dropbox `/Michioストレージ/論文関係/●HMT結果/GIFUU-HMT-034/`
  の測定データ xlsx（表2・表3・図1 主成分得点・図1 因子負荷量・図2 HeatMap）と報告書 PDF、
  および HMT 追加提供ファイル `GIFUU-HMT-034_追加情報.xlsx`（測定順序・生ピーク面積値・内部標準値）。
- 検定・FDR・感度分析・図は本解析が実施（Python 3.13 / SciPy 1.18）。
- **2026-12-28 改訂**：全数値を追加ファイルのフル桁データで再計算した。主な変更は以下。
  - UDP-HexNAc 対比1 の *P* は 0.053（丸め値由来、誤り）→ **0.060**。HMT 報告書の値と一致し、不一致は解消。
  - 方向一致性は 13/15・*P*=2×10⁻⁴（*P* 値は誤り）→ **14/16・*P*=0.0042**。
  - 対比1 の q<0.10 は 10件 → **12件**（SAH は q=0.051 → **0.050**）。
  - 対比2 の q<0.10 は 2件 → **0件**（S7P・XMP はともに q=0.101）。
  - leave-one-out は対比1 9件・対比2 2件 → **7件・3件**。
  - 報告書 表2 の4化合物（C_0028, C_0019, C_0020, C_0172）で Relative Area 値が循環的に
    入れ替わっていることを発見。生面積値は正しく、本改訂では修正済み。
  - 相対面積値は「面積 ÷ 内部標準 ÷ 試料量」ではなく **面積 ÷ 内部標準のみ**であることを
    4,765 セル全数照合で確認。Methods を訂正した。
- **[要補記]** と書いた箇所は、報告書・追加ファイルのいずれにも記載がなく、実験記録からしか
  埋められない項目。埋まるまで投稿原稿に数値を入れないこと。とくに**回収時細胞数の実測値**は
  検体006 の解釈に直結する。
