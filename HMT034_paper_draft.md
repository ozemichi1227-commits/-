# HMT-034 論文用ドラフト（HDLEC メタボローム）

作成 2026-12-16。数値はすべて GIFUU-HMT-034 測定データ（表2 相対面積値／表3 定量値）から
本解析が再計算したもの。詳細と限界は `HMT034_2axis_memo.md` を参照。

---

## 0. 結論の格付け（日本語・編集方針）

この12検体のデータで**書けること**と**書けないこと**を先に固定する。

### A. 書ける（複数の独立した手法が一致、または FDR 通過）

| 主張 | 根拠 | 強さ |
|---|---|---|
| KRAS 発現により SAH が低下する | 0.39x, *P*=0.0013, **FDR q=0.051**（492中の通過10件）。leave-one-out でも全パターンで *P*<0.05 | 強 |
| SAH の低下は MEK 阻害で戻らない | trametinib/DMSO 1.04x, *P*=0.87 | 強 |
| trametinib は SAM を低下させる（対照 GFP より低い） | 0.42x *P*=0.0046／vs GFP 0.50x *P*=0.016 | 強 |
| KRAS で上昇し MEK 阻害で低下する代謝物群が存在する | 13/13 が同方向、逆方向 0、二項検定 *P*=2×10⁻⁴ | 中〜強 |
| S7P は MEK 依存 | trametinib 0.58x, **FDR q=0.092**（492中の通過2件）。leave-one-out でも全パターンで *P*<0.05 | 中 |
| 糖ヌクレオチドが PC2（KRAS 軸）に沿ってまとまる | UDP-GlcA 4位, UDP-HexNAc 17位, CMP-NeuNAc 18位/492 | 中 |

### B. 書けない（データが支えない）

- ❌「MEK 阻害が KRAS 代謝リプログラミングを巻き戻す」
  → 492ピーク全体の log2 比の相関は *r* = −0.069。全体としては巻き戻っていない。
- ❌「SAM/SAH 比が KRAS で上昇し MEK 阻害で正常化する」
  → 比は確かにそう動くが、分子と分母が別々の理由で動いた数値上の一致。SAM と SAH を分けて示す。
- ❌「UDP-HexNAc が有意に上昇する」
  → *P*=0.053、**FDR q=0.27**。492ピークの中では個別に有意ではない。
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
3. **対照群 GFP の検体006 が外れ値**（z>2 が87ピーク、他は0–18） → 感度分析を Supplementary に。
   SAH・UDP-HexNAc・ポリアミンは006非依存、S7P のみ依存。
4. **検体001 に夾雑物混入**（Nicotine, Phthalic acid, Triethanolamine 等が001で突出） → 同上。
5. **trametinib 群の群内不均一**（008 が DMSO 側にクラスタ） → 曝露条件の記録を確認のうえ記載。
6. **trametinib の濃度・曝露時間が報告書に無い** → Methods に必ず補う（現在は未確認）。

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
**[要補記：KRAS 変異体の種別（G12V など）、発現系、trametinib の濃度と曝露時間、
継代数、播種密度、回収タイミング]**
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
Peak areas were normalised to internal standards and to cell number to give relative areas.
A total of 492 peaks (251 cation, 241 anion) were annotated, and 96 metabolites were
quantified against single-point calibration.

### Statistics

Group comparisons used Welch's *t*-test on relative areas, computed separately for the two
within-experiment contrasts (KRAS vs GFP; trametinib vs DMSO). Peaks below the detection
limit were treated as missing, and a peak was tested only when detected in at least two of
three replicates in both groups being compared (379 and 364 peaks for the two contrasts).
*P* values were corrected for multiple testing across all tested peaks within each contrast
using the Benjamini–Hochberg procedure; *q* < 0.10 was considered significant and
*q* < 0.25 is reported as suggestive. Principal component analysis and hierarchical
clustering (peak-wise standardisation to μ = 0, σ = 1) were performed by HMT.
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

Among 379 peaks tested in the KRAS versus GFP contrast, 10 reached *q* < 0.10. These
included S-adenosylhomocysteine (SAH), which fell to 0.39-fold of control
(*P* = 0.0013, *q* = 0.051), whereas S-adenosylmethionine (SAM) was unchanged
(1.00-fold, *P* = 1.00) (Fig. 1d, g). Trametinib did not restore SAH
(1.04-fold versus DMSO, *P* = 0.87) but lowered SAM to 0.42-fold
(*P* = 0.0046), to below the level of GFP control cells (0.50-fold, *P* = 0.016).
The SAM/SAH ratio in trametinib-treated cells (19.1 ± 1.9) was therefore
indistinguishable from GFP control (17.7 ± 1.3, *P* = 0.35) despite both
metabolites being approximately half of control, and we do not interpret this ratio further.

### A subset of KRAS-responsive metabolites is MEK-dependent

Across all 492 peaks, the KRAS effect and the MEK-inhibition effect were not correlated
(Pearson *r* = −0.069 on log₂ ratios), indicating that MEK inhibition does not globally
reverse the KRAS-associated metabolic profile. However, among peaks reaching *P* < 0.05 in
both contrasts, the direction was uniformly concordant: all 13 peaks elevated by KRAS were
reduced by trametinib, and none showed the opposite pattern (exact binomial
*P* = 2 × 10⁻⁴) (Fig. 1b). This set included sedoheptulose 7-phosphate
(2.44-fold with KRAS; 0.58-fold with trametinib, *q* = 0.092 — one of only two peaks
reaching *q* < 0.10 in that contrast), N¹,N⁸-diacetylspermidine (7.98-fold; 0.67-fold),
IMP, GMP, CMP, CDP, NMN, CDP-choline and three γ-glutamyl dipeptides
(Fig. 1e, f; Supplementary Table S1).

### Nucleotide sugars co-vary with KRAS status

Nucleotide sugars ranked among the highest PC2 loadings: UDP-glucuronic acid (+0.94, rank
4 of 492), UDP-HexNAc (+0.88, rank 17), CMP-N-acetylneuraminate (+0.88, rank 18),
dTDP-glucose (+0.88), UDP (+0.87), CDP (+0.87) and GlcNAc-1-phosphate (+0.75, rank 53),
and hierarchical clustering placed UDP-HexNAc, CMP-N-acetylneuraminate, dTDP-glucose and
GlcNAc-6-phosphate in one contiguous block. UDP-HexNAc was 3.79-fold higher in
KRAS-expressing cells, but this did not survive correction (*P* = 0.053, *q* = 0.27), and
GlcNAc-1-phosphate was unchanged (1.20-fold, *P* = 0.46) (Fig. 1c). We therefore regard the
coordinated behaviour of the nucleotide-sugar pool as a hypothesis to be tested by
flux measurement rather than as an established increase in hexosamine biosynthesis.

---

## 3. Figure legend（英文草稿）

**Figure 1. Exploratory metabolomic profiling of KRAS-expressing HDLEC.**
(**a**) Principal component analysis of 492 annotated peaks across 12 samples
(n = 3 per group). PC1 separates the two independent experiments; PC2 tracks KRAS status.
(**b**) Relationship between the KRAS effect (log₂ KRAS/GFP) and the MEK-inhibition effect
(log₂ trametinib/DMSO) for 351 peaks quantifiable in both contrasts. Red, peaks reaching
*P* < 0.05 in both contrasts and elevated by KRAS (13 of 13 are reduced by trametinib;
exact binomial *P* = 2 × 10⁻⁴). (**c**) Nucleotide sugars, expressed as fold change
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
(each of the 12 samples removed in turn; 392 peaks). （＝ `HMT034_TableS2_sensitivity.csv`）

Leave-one-out の結果は FDR とほぼ一致した。**どの1検体を除いても *P* < 0.05 を保つのは、
対比1 で 9/392、対比2 で 2/392。** 対比1 の9件は Tyr-Arg, N-Acetylgalactosamine 4-sulfate,
**Aspartame**, Carnitine, S-(2-Carboxyethyl)cysteine, Ala-Hyp, Thr-Asp, **Adenine**,
**S-Adenosylhomocysteine**（FDR q<0.10 の10件のうち 5-Hydroxyindoleacetic acid 以外すべて）。
対比2 の2件は **Sedoheptulose 7-phosphate** と **XMP**（＝ q<0.10 の2件と完全一致）。
**独立した2つの頑健性指標（BH-FDR と leave-one-out）が同じ集合を指している**ことは、
Results で一文述べる価値がある。

**Supplementary Figure S1.** PCA loadings and hierarchical clustering heatmap.
（＝ `HMT034_PCA_loadings.png` と `HMT034_HCA.png`）

---

## 4. Discussion に入れるべき限界（英文草稿）

This metabolomic analysis is exploratory and has several limitations. Three biological
replicates per group give limited power, and only 10 and 2 peaks reached *q* < 0.10 in the
two contrasts. The KRAS/GFP and trametinib/DMSO comparisons were performed as separate
experiments, which precludes direct comparison of absolute levels between them. One control
replicate was an outlier (87 peaks with *z* > 2, compared with 0–18 in all other samples);
sensitivity analysis showed that the SAH, nucleotide-sugar and polyamine findings were
robust to its exclusion, whereas the KRAS-associated increase in sedoheptulose
7-phosphate was not. Exogenous compounds, including a plasticiser and other
non-endogenous species, were among the most strongly ranked peaks in one sample,
indicating a handling-related systematic difference that may inflate effect sizes.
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
  の測定データ xlsx（表2・表3・図1 主成分得点・図1 因子負荷量・図2 HeatMap）と報告書 PDF。
- 検定・FDR・感度分析・図は本解析が実施（Python 3.13 / SciPy 1.18）。HMT 報告書の検定結果とは
  UDP-HexNAc で *P*=0.053（本解析）vs 0.060（HMT）のわずかな差がある（表値の桁数由来）。
- **[要補記]** と書いた箇所は、報告書に記載がなく実験記録からしか埋められない項目。
  埋まるまで投稿原稿に数値を入れないこと。
