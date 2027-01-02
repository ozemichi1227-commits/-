# HMT-034 論文用ドラフト（HDLEC メタボローム）

作成 2026-12-16、2026-12-28 改訂、**2026-12-31 再改訂**。数値はすべて GIFUU-HMT-034 測定データから本解析が再計算したもの。
**改訂版は HMT 追加提供ファイル `GIFUU-HMT-034_追加情報.xlsx`（生ピーク面積値＋内部標準値）のフル桁データに基づく。**
報告書 表2 の丸め値に由来する誤差は解消済み。詳細と限界は `HMT034_2axis_memo.md` §10 を参照。

---

## 0. 結論の格付け（日本語・編集方針）

この12検体のデータで**書けること**と**書けないこと**を先に固定する。

### A. 書ける（複数の独立した手法が一致、または FDR 通過）

| 主張 | 根拠 | 強さ |
|---|---|---|
| KRAS 発現により SAH が低下する | 0.39x, *P*=0.0011, **FDR q=0.050**（492中の q<0.10 通過12件）。leave-one-out でも全パターンで *P*<0.05（492中7件のみ） | 強 |
| SAH の低下は MEK 阻害で戻らない | trametinib/DMSO 1.07x, *P*=0.79 | 強 |
| trametinib は SAM を低下させる（対照 GFP より低い） | 0.43x *P*=0.0049／vs GFP 0.50x *P*=0.016。同一測定日（11/25）内でも trametinib 009 は DMSO 3検体すべてを下回る | 強 |
| KRAS で上昇し MEK 阻害で低下する代謝物群が存在する | 両対比 *P*<0.05 の16件のうち 14件が KRAS↑/tram↓、同方向は 0件、二項検定 *P*=0.0042 | 中 |
| S7P は MEK 依存 | trametinib 0.59x, *P*=0.00035, **FDR q=0.101**（閾値 0.10 のすぐ上）。leave-one-out は全パターンで *P*<0.05（492中3件のみ） | 中 |
| 糖ヌクレオチドが PC2（KRAS 軸）に沿ってまとまる | UDP-GlcA 4位, UDP-HexNAc 17位, CMP-NeuNAc 18位/492 | 中 |
| **ピリミジン／ヌクレオチド供給が KRAS で上昇し、MEK 阻害で低下する** | HMDB "Pyrimidine bases"（10化合物）Δz +0.87 (*P*=0.012) / −1.39 (*P*=0.0002, **q=0.007**)。**セット間の多重比較を通過する唯一のセット**。HMT「ピリミジンの代謝」でも同方向。**ただし CAD の直接産物 N-カルバモイルアスパラギン酸は KRAS で 0.456倍・*q*=0.075 と逆向き** | **強**（セット単位で最も頑健。機序は未確定） |
| 糖ヌクレオチドが KRAS で上昇し MEK 阻害で低下する | 真の糖ヌクレオチド7化合物で Δz +1.12 (*P*=0.0067) / −1.07 (*P*=0.0094)。**ただし定義依存**：HMT 公式区分では *P*=0.045 (q=0.50)、HMDB の5化合物区分では *P*=0.123 で非有意。**さらに下行の比の解析により、対比2の低下は UDP 自体の低下に従うものと分かった** | **弱〜中**（定義依存に加え、MEK 阻害側は UDP の低下で説明がつく） |
| **UDP のヘキソサミン分岐への振り分けが KRAS で増加する（MEK 非依存）** | UDP-HexNAc/UDP は KRAS で 2.26倍 *P*=0.0043、3反復が対照3反復と完全に非重複（23.9/29.1/30.3 対 14.1/13.3/9.5）。UDP-HexNAc/UDP-Hex も 3.63倍 *P*=0.0098。検体006 を除いても *P*=0.016／0.0086。**比なので細胞数・正規化の影響を構造的に受けない**。ただしトラメチニブでも同じ向きに動く（1.44倍 *P*=0.037）ため MEK 非依存 | **中**（比は正規化非依存だが、主解析の後に検討した事後解析で、6つの比に対する補正なし、n=3） |
| セット単位の主張は帰属の曖昧さの影響を受けにくい | 糖ヌクレオチドのうち4種は異性体を区別できないが、4種すべて両候補とも糖ヌクレオチド | 中 |
| 主要所見の帰属は確実 | 492ピーク中432（87.8%）が単一候補。SAM・SAH・S7P・ポリアミン・クレアチン・TCA・Cystathionine はすべて単一候補 | 強 |
| 効果量は解析上の選択に頑健 | 4通りの正規化で SAH 0.39→0.36、S7P 2.44→2.30、N1,N8-diAcSpd 7.85→7.46 とほぼ不変 | 強 |
| Creatine / Phosphocreatine が KRAS で上昇し MEK 阻害で戻らない | ともに 3.60x、正規化非依存。セット perm *P* = 0.013（対比1）/ 0.855（対比2）。**ただし報告書 4-3 は Phosphocreatine を「標準物質の直線性や添加回収率等の性能が乏しい」ため参考値としている（定量値の話で、本解析が用いた相対面積値には直接かからないが、化合物の安定性・回収率への注意は残る）** | 中 |
| Cystathionine が KRAS で低下 | 0.56x、正規化非依存。SAH 低下と転硫経路上で向きが一致 | 中 |

### B. 書けない（データが支えない）

- ❌「MEK 阻害が KRAS 代謝リプログラミングを巻き戻す」
  → 492ピーク全体（両対比が計算できた351件）の log2 比の相関は Pearson *r* = −0.067 (*P*=0.21)、Spearman ρ = +0.016 (*P*=0.76)。全体としては巻き戻っていない。
- ❌「SAM/SAH 比が KRAS で上昇し MEK 阻害で正常化する」
  → 比は確かにそう動くが、分子と分母が別々の理由で動いた数値上の一致。SAM と SAH を分けて示す。
- ❌「UDP-HexNAc が有意に上昇する」（単一代謝物としては）
  → **フル桁で *P*=0.060、FDR q=0.27**。492ピークの中では個別に有意ではない。
  （旧ドラフトの *P*=0.053 は報告書の丸め値から計算した誤り。報告書記載の 0.060 が正しい。）
  → ただし細胞数補正を行うと3通りすべてで *P* = 0.025–0.028 になる。「補正すれば有意」は
  後付けの選択になりうるので単独では使わない。セットとしての所見（A欄）に含めるが、
  **セット定義によって *P* が 0.007〜0.123 まで動くことを本文に明記する**（Fig. S2c）。

- ❌「Aspartame が KRAS で低下する」など、夾雑物・ハンドリング由来が疑われる所見
  → Aspartame は補正前 *P*=0.0003 だが、細胞数補正で 0.053–0.078 に崩れる。
  検体間の大域的なずれに乗っているだけで群特異的な差ではない。**所見から外す。**
  Carnitine、Adenine、各種ジペプチド（Thr-Asp, Ala-Ala, Ala-Hyp, Tyr-Arg）も同様。

- ❌「TCA 回路が KRAS–MEK 軸で動く」
  → HMT 公式「クエン酸回路」セットで対比1 Δz −0.96（*P*=0.026）、対比2 Δz −1.16（*P*=0.0035）。
  **KRAS で下がり、MEK 阻害でさらに下がる**ので、「KRAS で上昇し MEK 阻害で戻る」型ではない。

- ❌「trametinib が特定の経路を抑制する」（経路名を特定した主張）
  → HMT 公式の代謝経路分類62セットのうち **47セットが同じ向き（低下）**、Δz 中央値 −0.48、
  **28セットが q<0.25**。これは特定経路の阻害ではなく**全般的な代謝低下**の像である。
  対比2 の所見は「広範な低下の中での相対的な位置づけ」として書く。
  対比1 と逆向きに動くセット（ピリミジンなど）だけを MEK 依存の候補として挙げる。

- ❌「KRAS が特定の経路をセット単位で動かす」
  → 対比1 はセット間の多重比較補正後、**62セット中 q<0.25 が0件**。
  個別代謝物（SAH など）の所見は残るが、セット単位で KRAS 特異的な経路は特定できていない。
- ❌「ヘキソサミン生合成経路が活性化している」
  → 静的プール量であり、フラックスではない。GlcNAc-1P は不変（1.20x, *P*=0.46）。
- ❌「S7P 上昇＝ペントースリン酸経路の活性化」
  → R5P・Ru5P・6PG が動いていない。**HMT 公式「ペントースリン酸パスウェイ」セットでも
  対比1 *P* = 0.243 で有意でない。**
  加えて S7P の KRAS 側は検体006に依存（除外で *P*=0.056）。S7P は単独の所見として扱う。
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
5. **trametinib 群の群内不均一**（008 が DMSO 側にクラスタ） → 曝露条件は確認済み（下記6）。
   群内差の原因は不明のまま。Limitations に記載する。
6. ~~trametinib の濃度・曝露時間が報告書に無い~~ → **解決（2026-12-31）**。
   20 nM・48時間。先行論文（シングルセル）原稿の Methods と、野澤先生の回答が一致。
   細胞株の作製法（pLVSIN-EF1α-AcGFP-C1、レンチウイルス、ピューロマイシン選択）と
   対照構築物（AcGFP 単独＝先行論文の "Ctrl"）も確定。
   **2027-01-02 の回答で残りも確定：DMSO 0.1%、導入から回収まで16日、継代数 6〜8、ロット 519Z012.2。**
   残るのは「DMSO 0.1% が 10 cm ディッシュでも同じ比だったか」の確認1点のみ。
7. **DMSO 群3検体がすべてカチオン再測定日（11/25）に測定されている** → 設計上の交絡として Limitations に明記。
   検証では影響が検出されなかったが（上記2）、交絡自体は隠さず書く。

### D. この図を Main にするか Supplementary にするか

現状の推奨は **Supplementary、あるいは Main に置くなら "exploratory metabolomic profiling" と明示**。
Main の主張として立てるには最低限、以下のいずれかが要る。

- 独立した生物学的反復（別日・別継代）での SAH 低下と**ピリミジン上昇**の再現
- **p-CAD (Thr456) / total CAD の Western**（ERK→CAD→de novo ピリミジン合成の機序）
- ¹³C-グルコースまたは ¹³C-グルタミン トレーサーによるフラックスの直接測定
- SAH 低下に対応する分子表現型（例：global H3K27me3/H3K9me2、O-GlcNAc 修飾の Western）
- MTAP/AHCY など SAH 代謝酵素の発現確認

---

## 1. Introduction（英文草稿）

Somatic activating variants in RAS genes are found in a range of vascular anomalies, a
heterogeneous group of tumours and malformations of the blood and lymphatic vasculature that
can cause substantial morbidity and, in their severe forms, life-threatening complications.
Among the lymphatic anomalies, activating KRAS variants have been identified in
Gorham–Stout disease and in other complex lymphatic anomalies (Nozawa et al.,
*J Hum Genet* 2020; Homayun-Sepehr et al., *JCI Insight* 2021), and expression of mutant KRAS
in the lymphatic endothelium of mice reproduces characteristic features of these disorders,
including ectopic lymphatics in bone and loss of lymphatic valves (Homayun-Sepehr et al.,
2021). The Q61R variant modelled here was the first somatic KRAS variant identified in a
Gorham–Stout disease lesion (Nozawa et al., 2020).

These findings have made the RAS–MEK–ERK axis a therapeutic target. The MEK1/2 inhibitor
trametinib suppresses the lymphatic phenotype in mouse models of Gorham–Stout disease and
blocks VEGF-C-induced ERK1/2 phosphorylation in primary human lymphatic endothelial cells
(Homayun-Sepehr et al., 2021; McCarter and Dellinger, *J Vasc Anom* 2023), and MEK inhibition
is now used clinically in RAS-driven vascular anomalies (reviewed in Xu et al.,
*Br J Dermatol* 2026). Not every consequence of mutant KRAS in lymphatic endothelium is
expected to be reversed by MEK inhibition, however: in mice, KRAS^G12D^ drives lymphatic
vessel enlargement through PI3Kα and lymphatic valve loss through MAPK, so the two downstream
arms produce distinct phenotypes (Fernandes et al., *Dis Model Mech* 2026).

In cancer, oncogenic KRAS reshapes metabolism, increasing glycolysis, glutaminolysis and the
synthesis of fatty acids and nucleotides (reviewed in Kawada et al., *Int J Clin Oncol* 2017;
Pupo et al., *Front Oncol* 2019). Whether comparable changes occur in lymphatic endothelial
cells — a non-transformed cell type in which mutant KRAS produces malformation rather than
malignancy — has not been examined, and the metabolic consequences of MEK inhibition in these
cells are likewise unknown. Because trametinib is given to patients for months or years, what
it does to endothelial metabolism is of more than mechanistic interest.

Here we profiled the metabolome of human dermal lymphatic endothelial cells expressing
KRAS Q61R, and of the same cells treated with trametinib, using capillary electrophoresis
Fourier-transform mass spectrometry. The study is exploratory, with three biological replicates
per group, and we report effect sizes and the concordance of metabolite sets between the two
contrasts rather than relying on any single significance threshold. The same cell model has
been characterised transcriptionally at single-cell resolution, where KRAS Q61R was associated
with a partial endothelial-to-mesenchymal transition and premature senescence [先行論文 —
受理後に引用]; the present work asks what accompanies those changes at the level of
metabolites.

---

## 2. Methods（英文草稿）

### Metabolome analysis

Juvenile foreskin-derived human dermal lymphatic endothelial cells (HDLEC; PromoCell,
Heidelberg, Germany; lot 519Z012.2) were cultured in EBM-2 (Lonza) with 10% heat-inactivated
FBS, penicillin (100 U/mL) and streptomycin (100 µg/mL), and used at passages 6–8. Cells
expressing KRAS Q61R or AcGFP alone were generated by lentiviral transduction by the method
described for NRAS Q61R in the same cell type (Yasue et al., *PLoS One* 2024), and as used in
the single-cell transcriptomic study of the present model [先行論文 — 受理後に引用].
In brief, cDNA encoding Q61R-mutant KRAS
(NM_004985.5) was chemically synthesised and cloned into pLVSIN-EF1α-AcGFP-C1 (Takara Bio,
Otsu, Japan) to give N-terminally AcGFP-tagged KRAS Q61R; an empty vector expressing AcGFP
alone served as the control. Recombinant lentivirus was produced in Lenti-X 293T cells and
applied to HDLEC with polybrene; stably transduced populations were obtained by puromycin
selection with exchange of medium every 72 h.

Four groups were analysed (n = 3 per group): KRAS Q61R-expressing cells, AcGFP-expressing
control cells, and KRAS Q61R-expressing cells treated with trametinib or with DMSO vehicle.
Generation of the transduced populations took two weeks and drug treatment a further 48 h,
so that all cells were harvested 16 days after transduction.
Cells were seeded at 1 × 10⁶ cells per 10-cm dish and, where indicated, treated with
trametinib (20 nM; ChemScene, Monmouth Junction, NJ, USA) or an equal volume of DMSO for
48 h; DMSO was present at 0.1% (v/v) in both groups. The
entire dish was harvested and used for metabolite extraction. Expression of the mutant and
activation of the pathway were confirmed by immunoblot for phospho-ERK1/2, and abolition of
ERK phosphorylation by trametinib at 20 nM was likewise confirmed, in the single-cell study
of this model [先行論文 — 受理後に引用].

**[2027-01-02 野澤先生より回答]** DMSO 0.1%（培地 3 mL に 3 µL）、導入から回収まで16日
（細胞株作成に2週間＋trametinib 2日）、ロット 519Z012.2、継代数 6〜8。
遺伝子導入法は安江先生の *PLoS One* 2024 を引用する。
**ロット 519Z012.2 は増殖の悪いロットで、現在は販売終了。**現在使用中は 519Z070.4。

先行論文の trametinib 実験は **6-well プレートに 1 × 10⁶ cells/well** であり、
本測定の **10 cm ディッシュに 1 × 10⁶ cells**（面積あたり約6分の1）とは密度が異なる。
回収時のコンフルエンシーが先行論文の条件と同じとは限らないため、Methods では
本測定の条件のみを記載し、先行論文の免疫ブロットは「同じ細胞モデルで確認済み」
という位置づけで引用する。

**[重要] 回収時の細胞数は記録されていない。** 「1 × 10⁶ cells」は播種数であり、
48時間培養後の回収数ではない。相対面積値は細胞数で正規化されていないため、
この点は Limitations に明記する（§5）。推定倍率の群間差は有意でなく
（対比1 p = 0.77 / 0.99）、系統的な差はバッチ間にあり対比をバッチ内に
限定することで相殺される（メモ §12-3）。

The KRAS/GFP comparison and the trametinib/DMSO comparison were performed as two
independent experiments; all statistical contrasts were therefore restricted to
within-experiment comparisons.

Capillary electrophoresis Fourier-transform mass spectrometry (CE-FTMS) was performed by Human
Metabolome Technologies (Tsuruoka, Japan) in both cation and anion modes (Agilent CE system
coupled to a Q Exactive Plus; fused-silica capillary, 50 µm i.d. × 80 cm; CE voltage +30 kV;
pressure injection at 50 mbar for 10 s in cation and 25 s in anion mode; MS capillary voltage
4,000 V in cation and 3,500 V in anion mode; scan range *m/z* 60–900 for cation and 70–1,050
for anion mode). After removal of culture medium and two washes, cells (1 × 10⁶ per sample)
were extracted in methanol containing 1 µM internal standards, centrifuged (2,300 × g, 4 °C, 5
min) and ultrafiltered (9,100 × g, 4 °C); the filtrate was lyophilised and reconstituted in
water. Peaks with a signal-to-noise ratio ≥ 3 were extracted with MasterHands and annotated
against the HMT metabolite library within ± 0.5 min of migration time and ± 5 ppm of *m/z*.
Relative areas were obtained with the provider's formula, which divides each peak area by the
area of the corresponding internal standard and by the sample amount. The sample amount was
entered as the nominal 1 × 10⁶ cells for every one of the 12 samples and the dilution factor as
1 in both modes, so this divisor is the same constant throughout and the relative areas carry
no per-sample cell number; no normalisation to a count made at harvest was applied. A total of
492 peaks (251 cation, 241 anion) were annotated, and 96 metabolites were quantified against a
single-point calibration at 10 µM with internal standards at 20 µM. All analyses in this study
were performed on the unrounded peak areas and internal standard areas provided by HMT.

All 12 samples were analysed in anion mode in a single run on 26 November 2026, in an order
interleaved across groups. In cation mode, seven samples (001–004, 006–008) were analysed on
24 November and the remaining five (005, 009–012) were re-analysed on 25 November. Because
the anion data carry no between-day component, the day-specific shift in cation mode was
isolated for each sample as the difference between its median cation and median anion
log₂ deviation from the other 11 samples; this shift did not differ between the two cation
days (+0.04 vs −0.05 log₂; Welch *P* = 0.20). Within the single anion run, injection order was
not associated with the per-sample median shift (Spearman ρ = −0.40, *P* = 0.20).
Technical quality metrics are shown in Supplementary Fig. S1.

The provider also supplied absolute concentrations (pmol per 10⁶ cells) for 116 compounds.
The denominator is the nominal number of cells seeded, not a count made at harvest: for each
of the 91 compounds that could be checked, the ratio of the reported concentration to the
relative area was identical across all 12 samples (coefficient of variation < 0.1%), so the
conversion applies one calibration factor per compound and carries no per-sample cell number.
Fold changes and *P* values computed from the concentrations are therefore identical to those
computed from relative areas (largest difference 1.7 × 10⁻⁶), and all analyses reported here
use relative areas. Our fold changes and Welch's *t*-test *P* values agree with those the
provider reports for the same comparisons (largest absolute difference in *P*, 5.2 × 10⁻⁶).

### Statistics

Group comparisons used Welch's *t*-test on relative areas, computed separately for the two
within-experiment contrasts (KRAS vs GFP; trametinib vs DMSO). Peaks below the detection
limit were treated as missing, and a peak was tested only when detected in at least two of
three replicates in both groups being compared (379 and 364 peaks for the two contrasts).
*P* values were corrected for multiple testing across all tested peaks within each contrast
using the Benjamini–Hochberg procedure; *q* < 0.10 was considered significant and
*q* < 0.25 is reported as suggestive. Principal component analysis and hierarchical
clustering were performed by HMT, which substituted zero for values below the detection limit
and standardised peak-wise to μ = 0, σ = 1. Principal
component analysis was additionally recomputed separately for anion- and cation-mode peaks
to test whether the leading component reflected the analytical batch.
Concordance of direction between the two contrasts was assessed by an exact binomial test
on peaks reaching *P* < 0.05 in both.

Metabolite sets were tested as follows. Each peak detected in all 12 samples was
log₂-transformed and standardised across the 12 samples to zero mean and unit variance
(315 peaks). For a given set, the mean *z* score of its members was computed for each sample,
and the difference between group means was taken as the test statistic. This observed
difference was referred to the distribution obtained from 20,000 randomly drawn sets of the
same size from all 315 standardised peaks (competitive permutation), and the two-sided
*P* value was the proportion of random sets with an absolute difference at least as large.
Sets were taken from two classifications supplied with the measurement data and were not
curated by us: the provider's metabolic pathway clusters (62 sets with at least four detected
members) and the HMDB major property categories (30 sets with at least four detected members).
The provider states that its pathway maps are its own compilation from public databases and
that the reactions drawn on them are a selected subset, so these sets are used here as a
grouping fixed in advance of the analysis rather than as an authoritative definition of the
pathways. *P* values were corrected across all sets within each classification using the
Benjamini–Hochberg procedure. Because set membership is itself a modelling choice, the
nucleotide-sugar set was additionally tested under four alternative definitions
(Supplementary Figure S2c).

A ratio between two peaks measured in the same sample is unaffected by any per-sample scaling
factor, cell number included, because the factor cancels between numerator and denominator.
Six ratios among the uridine-diphosphate branches were therefore compared between groups by
Welch's *t*-test. These ratios were examined after the analyses above and are reported without
correction for the number of ratios that could have been formed.

Because relative areas are not normalised to cell number, all peak-level and set-level
analyses were repeated after median, probabilistic-quotient and total-signal normalisation;
the agreement between raw and normalised results is shown in Supplementary Figure S2d, e.
Sensitivity analyses excluding individual replicates are provided in Supplementary Table S2.
Analyses were performed in Python 3.13 (SciPy 1.18, NumPy, matplotlib).

---

## 3. Results（英文草稿）

### Exploratory metabolomic profiling of KRAS Q61R-expressing HDLEC

To ask whether KRAS expression reshapes the metabolism of lymphatic endothelial cells, we
profiled 12 HDLEC samples expressing KRAS Q61R or GFP by CE-FTMS, yielding 492 annotated peaks.
Principal component analysis separated the two independent experiments along PC1 (34.2% of
variance), whereas PC2 (18.4%) tracked KRAS status: the KRAS effect (KRAS minus GFP) and the
MEK-inhibition effect (trametinib minus DMSO) were +19.9 and −8.9 along PC2, with a difference
of only −0.6 between experiments (Fig. 1a). All subsequent comparisons were therefore made
within each experiment.

### KRAS lowers S-adenosylhomocysteine independently of MEK

Among 379 peaks tested in the KRAS versus GFP contrast, 12 reached *q* < 0.10. These
included S-adenosylhomocysteine (SAH), which fell to 0.39-fold of control
(*P* = 0.0011, *q* = 0.050), whereas S-adenosylmethionine (SAM) was unchanged
(1.00-fold, *P* = 0.996) (Fig. 1e, h). SAH was also one of only seven peaks whose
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

### A subset of KRAS-responsive metabolites is reduced by MEK inhibition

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
(Fig. 1f, g; Supplementary Table S1). No peak reached *q* < 0.10 in the trametinib versus
DMSO contrast; sedoheptulose 7-phosphate and XMP were nonetheless the only two peaks of
that contrast, together with β-hydroxyisovaleric acid, whose significance survived removal
of any single replicate.

### Pyrimidine nucleotides respond to KRAS and to MEK inhibition in opposite directions

Because single-peak tests are underpowered at *n* = 3, we tested metabolite sets defined by
the analytical provider's own pathway classification (62 sets) and by the HMDB property
categories it supplies (30 sets), using a competitive permutation test against 20,000 random
sets of the same size. The only set to survive correction for the number of sets tested was
the pyrimidine group: its mean *z* score was higher in KRAS-expressing cells than in GFP
controls (Δ*z* = +0.87, *P* = 0.012, *q* = 0.117) and lower in trametinib-treated than in
DMSO-treated cells (Δ*z* = −1.39, *P* = 0.0002, *q* = 0.007); the provider's own
"pyrimidine metabolism" cluster behaved the same way (Δ*z* = +0.67 and −0.86, *P* = 0.024 and
0.005) (Fig. 1c, Fig. S2a). At the level of individual metabolites, CMP and CDP were elevated
2.44- and 2.52-fold by KRAS (*P* = 0.017 and 0.036) and reduced to 0.48- and 0.52-fold by
trametinib (*P* = 0.0063 and 0.027); UDP, CTP and uridine followed the same direction in both
contrasts (Supplementary Table S1). Neither the KRAS contrast nor any individual pyrimidine
reached *q* < 0.10, so the set-level result rests on the coordinated behaviour of the group
rather than on any single assignment.

One metabolite upstream of the nucleotide pool moved in the opposite direction.
N-carbamoyl-L-aspartate, the product of the first two CAD-catalysed reactions, fell to
0.46-fold of control in KRAS-expressing cells (*P* = 0.0022, *q* = 0.075) — one of the 12
peaks reaching *q* < 0.10 in that contrast — and to 0.50-fold in trametinib-treated cells
(*P* = 0.12). Aspartate, its precursor, was also lower with KRAS (0.71-fold, *P* = 0.023,
*q* = 0.193). Dihydroorotate and orotate were not among the detected peaks, so the segment
between N-carbamoyl-L-aspartate and the nucleotide pool could not be examined.

### Nucleotide sugars follow the same direction, but the result depends on how the set is defined

Nucleotide sugars ranked among the highest PC2 loadings: UDP-glucuronic acid (+0.94, rank
4 of 492), UDP-HexNAc (+0.88, rank 17), CMP-N-acetylneuraminate (+0.88, rank 18),
dTDP-glucose (+0.88) and GlcNAc-1-phosphate (+0.75, rank 53); the neighbouring loadings for
UDP (+0.87) and CDP (+0.87) belong to pyrimidine nucleotides rather than to nucleotide sugars.
Hierarchical clustering placed UDP-HexNAc, CMP-N-acetylneuraminate, dTDP-glucose and
GlcNAc-6-phosphate in one contiguous block. UDP-HexNAc was 3.84-fold higher in
KRAS-expressing cells, but this did not reach significance (*P* = 0.060, *q* = 0.27), and
GlcNAc-1-phosphate was unchanged (1.21-fold, *P* = 0.45) (Fig. 1d). The peak at
*m/z* 606.075 was annotated as both UDP-N-acetylglucosamine and UDP-N-acetylgalactosamine
and is therefore reported as UDP-HexNAc.

Tested as a set, seven nucleotide sugars were higher in KRAS-expressing cells (Δ*z* = +1.12,
*P* = 0.0067) and lower after MEK inhibition (Δ*z* = −1.07, *P* = 0.0094). This result,
however, is sensitive to which compounds the set contains: the provider's own "amino sugar and
nucleotide sugar metabolism" cluster, which also includes upstream sugar phosphates, gives
*P* = 0.045 and 0.037, and the five compounds classified by HMDB as nucleotide sugars give
*P* = 0.123 and 0.008, so that the KRAS contrast ranges from significant to non-significant
depending on the definition used (Fig. S2c). We therefore report the direction and effect size
of this set rather than treating its *P* value as established, and we note that pool sizes do
not establish increased hexosamine biosynthetic flux. By the same test, the pentose-phosphate
set did not differ between KRAS-expressing and control cells (*P* = 0.25), whereas the
TCA-cycle set was lower in both contrasts (*P* = 0.026 and 0.0035) and so does not follow the
KRAS–MEK pattern.

Because a ratio between two peaks measured in the same sample is unaffected by any per-sample
scaling factor, cell number included, we used such ratios to ask how UDP is partitioned between
its branches. The ratio of UDP-HexNAc to UDP was 2.26-fold higher in KRAS-expressing cells than
in controls (*P* = 0.0043), the three KRAS replicates (23.9, 29.1, 30.3) lying entirely above
the three controls (14.1, 13.3, 9.5), and the ratio of UDP-HexNAc to UDP-hexose was 3.63-fold
higher (*P* = 0.0098); both remained significant when the uniformly elevated control replicate
was excluded (*P* = 0.016 and 0.0086). MEK inhibition moved these two ratios in the same
direction rather than the opposite one (1.44-fold, *P* = 0.037, and 1.47-fold, *P* = 0.0059),
because UDP itself fell with trametinib (0.50-fold, *P* = 0.037) while UDP-HexNAc did not
(0.72-fold, *P* = 0.17). The reduction of nucleotide sugars after MEK inhibition therefore
follows the fall in UDP, whereas the shift of UDP towards the N-acetylhexosamine branch is
specific to KRAS and is not reversed by MEK inhibition.

### MEK inhibition lowers central metabolism broadly

Set-level results for the trametinib contrast must be read against a general shift: of the 62
pathway sets tested, 47 moved in the same (downward) direction, with a median Δ*z* of −0.48,
and 28 reached *q* < 0.25, whereas no set reached *q* < 0.25 in the KRAS contrast (Fig. S2b).
At the level of individual peaks the shift was modest — the median log₂ (trametinib/DMSO)
was −0.071 across the 322 peaks quantified in all three replicates of both groups — but it
was not uniform across the dataset: peaks assigned to a
metabolic pathway fell further than those that were not (median log₂ −0.244 versus −0.048,
Mann–Whitney *P* = 0.026), and this difference persisted after median normalisation
(−0.080 versus +0.106, *P* = 0.039). Central metabolism is therefore reduced beyond any global
change in signal intensity, but we cannot attribute the reduction of any individual pathway to
inhibition of that pathway, and we do not describe the trametinib response as pathway-specific.

Because relative areas were not normalised to cell number, every comparison was repeated
after median, probabilistic-quotient and total-signal normalisation. Fold changes were
essentially unchanged (across all 664 contrasts, *r* = 0.988 between raw and normalised log₂
fold changes; for example SAH 0.39- to 0.36-fold, sedoheptulose 7-phosphate 2.44- to
2.30-fold), whereas *P* values moved by up to two orders of magnitude and 119 of 664 crossed
the 0.05 threshold (Fig. S2d, e). We therefore report effect sizes and set-level concordance
rather than treating any single false-discovery-rate list as definitive. One peak annotated as
aspartame, which was among the most significant in the uncorrected analysis, lost significance
under every normalisation and is reported as a handling-related artefact rather than a finding.


---

## 4. Figure legend（英文草稿）

**Figure 1. Exploratory metabolomic profiling of KRAS Q61R-expressing HDLEC.**
(**a**) Principal component analysis of the 12 samples, as reported by the analytical provider.
PC1 separates the two independent experiments; PC2 tracks KRAS status.
(**b**) Relationship between the KRAS effect (log₂ KRAS/GFP) and the MEK-inhibition effect
(log₂ trametinib/DMSO) for 351 peaks quantifiable in both contrasts. Red, peaks reaching
*P* < 0.05 in both contrasts and elevated by KRAS (14 of 16 concordant peaks are reduced by
trametinib; exact binomial *P* = 0.0042). Dashed green line, median log₂ (trametinib/DMSO)
across the 322 peaks quantified in all three replicates of both groups (−0.071), shown so
that changes can be read against the overall shift.
(**c**) Pyrimidine nucleotides, preceded by two metabolites upstream of the nucleotide pool
(dotted divider): aspartate, the substrate of the aspartate transcarbamylase activity of CAD,
and N-carbamoyl-L-aspartate, the product of the first two CAD-catalysed reactions. Both fall
with KRAS while the nucleotides rise — a pattern that a rise in flux through CAD can produce,
but that pool sizes alone cannot distinguish from unchanged CAD activity (see Discussion).
(**d**) Nucleotide sugars. In both panels each metabolite is shown as the
log₂ fold change within its own experiment. The two contrasts come from separate experiments
with their own controls and are therefore not normalised to a common reference. Set-level
competitive permutation tests are quoted above each panel; for nucleotide sugars the result
depends on how the set is defined, and the alternatives are shown in Supplementary Figure S2c.
(**e**) S-adenosylmethionine and S-adenosylhomocysteine, which move in opposite contrasts.
(**f–h**) Individual metabolites, as measured. Bars are mean ± s.d. of three biological
replicates; dots are individual samples. Welch's *t*-test within each experiment:
**P* < 0.05, ***P* < 0.01, ****P* < 0.001; n.s., not significant. Note that the KRAS versus GFP
comparison for sedoheptulose 7-phosphate in (**f**) is sensitive to one control replicate
(Supplementary Table S2).

**Supplementary Figure S1. Technical quality of the measurement.**
(**a**) Internal standard peak areas for all 12 samples in anion mode (single run, 26 November 2026)
and cation mode. Shading marks the five samples re-analysed in cation mode on 25 November.
(**b**) Day-specific shift in cation mode, isolated for each sample as the difference between its
median cation and median anion log₂ deviation from the other 11 samples, using the single-day
anion run as a within-sample control. The shift did not differ between the two cation days
(+0.04 versus −0.05 log₂; Welch *P* = 0.20); hatched bars are 25 November. (**c**) Per-sample
median shift in anion mode against injection order within the single anion run, showing no
within-run drift (Spearman ρ = −0.40, *P* = 0.20). (**d**) Sample 006. Its observed uniform
elevation relative to the other 11 samples (+0.45 log₂ in anion and +0.59 log₂ in cation mode)
is compared with the elevation predicted from its lower internal standard area alone, which
accounts for only about one quarter of the observed shift in each mode. Bar colours in
(**b**) and (**c**) denote experimental group.

**Supplementary Table S1.** Relative areas, fold changes, Welch's *t*-test *P* values and
Benjamini–Hochberg *q* values for all 492 annotated peaks in both contrasts.
（＝ `HMT034_492peak_screen.csv`）

**Supplementary Table S2.** Leave-one-replicate-out sensitivity analysis for both contrasts
(each of the 12 samples removed in turn). （＝ `HMT034_TableS2_sensitivity.csv`）

**Supplementary Figure S2. Set definition, the global shift, and the effect of normalisation.**
(**a**) Metabolite-set tests using the analytical provider's own pathway classification and the
HMDB property categories it supplies (asterisked). Each peak was standardised across the 12
samples; the mean *z* score of each set was compared between groups and referred to 20,000
random sets of the same size (competitive permutation). *q*, Benjamini–Hochberg adjusted across
all sets tested in each classification. (**b**) Distribution of set-level differences across all
62 pathway sets. Under MEK inhibition 47 of 62 sets shift down (median Δ*z* = −0.48), so changes
in any one pathway must be read against this general shift. (**c**) The nucleotide-sugar result
under four set definitions, showing that the KRAS contrast ranges from *P* = 0.001 to *P* = 0.123
depending on which compounds are included. The first row includes UDP and CDP, which are
pyrimidine nucleotides rather than nucleotide sugars; they are excluded from the figures.
(**d**, **e**) Because relative areas are not normalised to cell number, all 664 contrasts were
recomputed after median normalisation. Fold changes are essentially unchanged (*r* = 0.988)
whereas 119 of 664 *P* values cross the 0.05 threshold.

---

## 5. Discussion（英文草稿）

### 5-1. 本文

We profiled the metabolome of human dermal lymphatic endothelial cells expressing
KRAS Q61R, and of the same cells treated with the MEK1/2 inhibitor trametinib, and found
that pyrimidine nucleotides move in opposite directions in the two contrasts. Expressed as a
set, pyrimidines were the only group of metabolites to remain significant after correction
for the number of sets tested, and the individual members showing the largest changes —
CMP, CDP, UDP and CTP — were consistent in both experiments. Two further observations stand
apart from this axis: S-adenosylhomocysteine fell with KRAS expression and was not restored
by MEK inhibition, and the overall level of pathway-assigned metabolites was reduced by
trametinib across most of the metabolic map.

The pyrimidine result has a plausible and specific mechanistic basis. CAD, the multifunctional
enzyme that catalyses the first three steps of de novo pyrimidine synthesis and contains the
rate-limiting carbamoyl phosphate synthetase II activity, is phosphorylated at Thr456 by MAP
kinase, which relieves feedback inhibition by UTP and increases sensitivity to activation by
phosphoribosyl pyrophosphate (Graves et al., *Nature* 2000; Sigoillot et al., *J Biol Chem*
2005). In that work, epidermal growth factor raised cellular UTP and inhibition of MAP kinase
reversed the increase — the same direction of change that we observe here when KRAS is
expressed and when MEK is inhibited. One observation does not fit this reading straightforwardly.
N-carbamoyl-L-aspartate, the immediate product of the carbamoyl phosphate synthetase II and
aspartate transcarbamylase activities of CAD, was among the 12 peaks reaching *q* < 0.10 in
the KRAS contrast, but it was reduced rather than increased (0.46-fold, *q* = 0.075), as was
its precursor aspartate (0.71-fold). A steady-state pool can fall while flux through it rises,
if consumption by the downstream reactions increases more than production, and the concurrent
fall in aspartate is compatible with increased consumption; but the same pattern would arise
if CAD activity were unchanged or reduced and the nucleotide pools rose for another reason,
such as slower utilisation. Pool sizes alone cannot separate these.

Our data are therefore compatible with, but do not establish, the KRAS–MEK–ERK axis driving
de novo pyrimidine synthesis in lymphatic endothelium through CAD: we have not measured CAD
phosphorylation, and the one upstream intermediate we could measure moves against the
hypothesis. Testing p-CAD (Thr456) in a design that includes a GFP plus trametinib arm would
discriminate the two readings — phosphorylation that rises with KRAS and is abolished by
trametinib would favour activation with drainage of the upstream pool, whereas unchanged
phosphorylation would indicate that the pyrimidine changes are not explained by CAD.
Independently, rescue by exogenous uridine of a blockade of dihydroorotate dehydrogenase or
aspartate transcarbamylase would test whether the KRAS phenotype depends on de novo
pyrimidine synthesis at all.

A metabolomic comparison in the same cell type is available. Yasue et al. expressed NRAS Q61R
in HDLEC from the same supplier and analysed the metabolome on the same CE-MS platform and
through the same provider (*PLoS One* 2024). Two of their observations bear on ours.
Aspartate was significantly lower in their NRAS Q61R cells than in wild-type cells
(*P* = 0.008), the same direction as the reduction we observe with KRAS Q61R (0.71-fold,
*P* = 0.023); two activating RAS variants, in different genes, thus lower aspartate in this
cell type. In the opposite sense, the early tricarboxylic acid cycle intermediates citrate,
cis-aconitate, isocitrate and 2-oxoglutarate were raised in their NRAS Q61R cells
(*P* = 0.006 to 0.016), whereas the TCA set was reduced in our KRAS contrast
(Δ*z* = −0.96, *P* = 0.026). The studies differ in the RAS gene, in the comparator —
wild-type NRAS-transduced cells there, AcGFP alone here — and in normalisation, since Yasue
et al. counted cells at harvest and expressed their data per cell whereas our relative areas
carry no cell number. Their count also establishes that a RAS Q61R variant can markedly
reduce cell number in this cell type: a confluent 10-cm dish held 1.3 × 10⁶ wild-type but
only 0.4 × 10⁶ NRAS Q61R cells.

The reduction of S-adenosylhomocysteine behaves differently from every other finding. It was
the most significant change in the KRAS contrast (0.39-fold, *q* = 0.050), it was one of only
seven peaks whose significance survived removal of any single replicate, and trametinib did
not restore it. S-adenosylmethionine was unchanged by KRAS but was itself reduced by
trametinib, so the two metabolites of the methionine cycle dissociate between the contrasts
and the SAM/SAH ratio is uninformative here. A MEK-independent effect of KRAS points either
to another effector arm or to a transcriptional change in the enzymes of this cycle; whether
AHCY or MAT2A levels differ between the groups is directly testable by immunoblotting and
would discriminate between altered enzyme abundance and altered flux.

Nucleotide sugars moved in the same direction as pyrimidines in both contrasts, and
UDP-HexNAc showed one of the largest individual effect sizes in the dataset (3.84-fold).
We nonetheless report this result with more caution than its effect size alone would suggest,
because its statistical support depends on which compounds are placed in the set: seven
nucleotide sugars give *P* = 0.007, the analytical provider's broader cluster, which also
contains upstream sugar phosphates, gives *P* = 0.045, and the five compounds classified by
HMDB as nucleotide sugars give *P* = 0.123 in the KRAS contrast. An elevated hexosamine
pathway is an attractive hypothesis in RAS-driven endothelium, but pool sizes do not establish
flux, and we regard this as a direction worth testing rather than a result established here.

Two further considerations bear on how this set should be read. First, the ratios within the
uridine-diphosphate branches separate what the raw levels conflate. The partitioning of UDP
towards N-acetylhexosamine rises with KRAS and is not reversed by MEK inhibition, whereas the
reduction of nucleotide sugars by trametinib follows the fall in UDP itself. On this reading
the nucleotide sugars do not belong to the same KRAS-up, MEK-down axis as the pyrimidines, and
the hexosamine shift groups instead with S-adenosylhomocysteine as a KRAS-specific,
MEK-independent change. Second, these ratios are the only measurements in this study that are
structurally immune to the cell-number problem, since a factor common to both peaks cancels.
Against that, they were examined after the main analysis, they carry no correction for the
number of ratios that could have been formed, and three replicates make any single ratio
fragile.

The trametinib contrast requires a general caveat that applies to all of its findings. Of the
62 pathway sets defined by the analytical provider, 47 moved downward, with a median
difference of −0.48 in standardised units, and 28 reached *q* < 0.25, whereas no set reached
*q* < 0.25 in the KRAS contrast. A drug that arrests proliferation will lower many metabolites
at once, and a reduction confined to one pathway cannot be distinguished from this background
by the present design. Two observations nonetheless argue that the reduction is not merely a
change in overall signal: at the level of individual peaks the median shift was small
(log₂ −0.071 across the 322 peaks quantified in all three replicates of both groups), and
peaks assigned to a metabolic pathway fell further than those that were not
(median log₂ −0.244 versus −0.048, *P* = 0.026), a difference that persisted after median
normalisation (*P* = 0.039). Central metabolism is therefore reduced beyond any global change
in extraction or abundance. We describe the trametinib response as a broad reduction with
pyrimidines among the most affected groups, and we do not claim pathway specificity.

### 5-2. 限界

This metabolomic analysis is exploratory and has several limitations. Three biological
replicates per group give limited power: 12 peaks reached *q* < 0.10 in the KRAS versus GFP
contrast and none did so in the trametinib versus DMSO contrast. At this sample size, and at
the multiple-testing-corrected threshold, a twofold difference in a metabolite with the
observed median within-group variability is detected with a probability of about 0.01, so the
absence of a finding for any individual metabolite carries little information. The KRAS/GFP
and trametinib/DMSO comparisons were performed as separate experiments, which precludes direct
comparison of absolute levels between them, and the leading principal component (34.2% of
variance) separates these two experiments rather than tracking KRAS status. The design also
lacks a GFP plus trametinib arm, so the effects of MEK inhibition reported here are measured
only in KRAS-expressing cells and their dependence on KRAS cannot be assessed.

Relative areas were normalised to internal standards but not to cell number, so differences
in the number of cells harvested propagate proportionally to every metabolite. This is a
substantive risk in this cell type, in which NRAS Q61R has been reported to reduce the number
of cells in a confluent 10-cm dish from 1.3 × 10⁶ to 0.4 × 10⁶ (Yasue et al., *PLoS One*
2024). The data themselves, however, bound how large such a difference can have been here.
A uniform difference in cell number displaces every peak by the same factor, yet the median
log₂ (KRAS/GFP) is +0.030 across the 342 peaks quantified in all three replicates of both
groups, and +0.007 across the 379 peaks quantified in at least two, with 192 peaks raised and
187 lowered. A threefold deficit of cells in the KRAS group would have moved this median to
about −1.7. A global difference of that magnitude therefore did not occur. A modest one
cannot be excluded, and the reductions reported here — S-adenosylhomocysteine at 0.39-fold
among them — remain more vulnerable to any residual difference than the increases, against
which it would work. The ratios between two peaks of the same sample are not subject to this
at all, because a factor common to numerator and denominator cancels. Absolute
concentrations were also supplied, but their denominator is the nominal number of cells
seeded rather than a count made at harvest: for each of the 91 compounds that could be
checked, the ratio of the reported concentration to the relative area was constant across all
12 samples, so the conversion carries no per-sample cell number and yields identical fold
changes and *P* values. One control replicate showed a uniform elevation of all peaks
(median +0.45 log₂ in anion and +0.59 log₂ in cation mode; 87 peaks with *z* > 2, compared
with 0–18 in all other samples), of which only about one quarter is attributable to its lower
internal standard area; a difference in harvested cell number is the most likely remaining
explanation. Sensitivity analysis showed that the SAH, nucleotide-sugar and polyamine findings
were robust to its exclusion, whereas the KRAS-associated increase in sedoheptulose
7-phosphate was not. Exogenous compounds, including a plasticiser and other non-endogenous
species, were among the most strongly ranked peaks in one sample, indicating a
handling-related systematic difference that may inflate effect sizes; blank-extract data were
not available to establish their origin.

In cation mode, five samples were re-analysed on a second day, and all three DMSO samples
fell on that day, so measurement day is partially confounded with treatment group in that
mode. Using the anion run — in which all 12 samples were analysed together on a single day —
as a within-sample control, no day-specific systematic shift was detectable (*P* = 0.20),
and the reduction of SAM by trametinib was reproduced within the second day alone; we
nonetheless report the confounding explicitly. Peaks below the detection limit were treated
as missing rather than zero, which removes the least abundant metabolites from the analysis;
among the compounds not detected in any sample were uracil, cytosine, thymine, thymidine and
dTMP, so the pyrimidine set reported here is restricted to the nucleotides and does not
include the free bases.

Of the 492 annotated peaks, 432 carried a single candidate assignment and 60 carried more
than one; all of the individual metabolites discussed above were single-candidate
assignments. Four nucleotide sugars could not be resolved between isomers, but in each case
both candidates were themselves nucleotide sugars, so the set-level statement is unaffected
by the ambiguity even though the individual identities are not established. Set-level results
depend on how each set is defined, as the nucleotide-sugar analysis illustrates, and we
therefore report results under more than one published classification rather than a single
curated list.

Finally, metabolite pool sizes do not report pathway flux. Isotope-tracing experiments will
be required to establish whether the pyrimidine and nucleotide-sugar changes reflect altered
de novo synthesis rather than altered consumption or turnover, and the mechanistic link to
CAD phosphorylation proposed above remains to be tested directly.

### 5-3. 文献（PubMed で確認済み・書誌の体裁は投稿先に合わせる）

| # | 文献 | 用途 | DOI |
|---|---|---|---|
| 1 | Graves LM ら, *Nature* 403:328-32, 2000 | CAD が MAP キナーゼで調節される。EGF で UTP 上昇、MAPK 阻害で反転 | 10.1038/35002111 |
| 2 | Sigoillot FD ら, *J Biol Chem* 280:25611-20, 2005 | CAD Thr-456 が MAP キナーゼのリン酸化部位 | 10.1074/jbc.M504581200 |
| 3 | Kotsis DH ら, *Mol Cell Biochem* 301:69-81, 2007 | Thr456 (MAPK) と Ser1406 (PKA) の拮抗 | 10.1007/s11010-006-9398-x |
| 4 | Huang M, Graves LM, *Cell Mol Life Sci* 60:321-36, 2003 | 総説：増殖因子シグナルによるピリミジン合成制御 | 10.1007/s000180300027 |
| 5 | **Nozawa A, Ozeki M, Niihori T ら, *J Hum Genet* 65:995-1001, 2020** | **GSD 病変の体細胞性 KRAS Q61R の初報。本研究がモデル化した変異そのもの** | 10.1038/s10038-020-0794-y |
| 6 | **Yasue S, Ozeki M, Nozawa A, Endo S, Ohnishi H, *PLoS One* 19:e0289187, 2024** | **同じ HDLEC に NRAS Q61R を導入し同じ HMT の CE-MS で解析した直接の先行研究。遺伝子導入法の引用元。アスパラギン酸低下が一致、TCA は逆向き。回収時細胞数 1.3→0.4×10⁶** | 10.1371/journal.pone.0289187 |
| 7 | Homayun-Sepehr N ら, *JCI Insight* 6:e149831, 2021 | GSD 患者の KRAS p.G12V、リンパ管特異的 KRAS マウス、trametinib が表現型を抑制 | 10.1172/jci.insight.149831 |
| 8 | McCarter AL, Dellinger MT, *J Vasc Anom* 4:e070, 2023 | **trametinib がヒト初代 LEC で VEGF-C 誘導の ERK1/2 リン酸化を阻害** | 10.1097/jova.0000000000000070 |
| 9 | Xu Y ら, *Br J Dermatol* 196:35-49, 2026 | 脈管異常の精密医療の総説（MEK 阻害薬を含む） | 10.1093/bjd/ljag409 |
| 10 | Fernandes LM ら, *Dis Model Mech* 19:dmm052932, 2026 | **KrasG12D は PI3Kα 経由で管の拡張、MAPK 経由で弁の喪失**。下流2経路が別の表現型を出す | 10.1242/dmm.052932 |
| 11 | Kawada K ら, *Int J Clin Oncol* 22:651-9, 2017 | 総説：KRAS 駆動がんの代謝リプログラミング（核酸合成の亢進を含む） | 10.1007/s10147-017-1156-4 |
| 12 | Pupo E ら, *Front Oncol* 9:848, 2019 | 総説：KRAS による代謝再配線。ヌクレオチド生合成の律速酵素の亢進 | 10.3389/fonc.2019.00848 |

出典は PubMed。文献5〜12 は Introduction で使います。文献10 は SAH が MEK 非依存である所見の
解釈（KRAS の別のエフェクター腕）を支えます。
とくに **文献8 はヒト初代 LEC で trametinib が ERK を止めることを示しており**、
本研究の薬剤濃度・細胞種の妥当性を支える外部の裏づけになります。
**文献6（安江ら）は本研究の直接の先行研究であり、考察と限界で比較しています。**

> 番号は投稿原稿 `HMT034_manuscript.md` の文献リストと一致させてあります
> （原稿の文献13 は先行論文（シングルセル）で、受理後に追加）。

本文中では、先生ご自身の既報と、投稿中のシングルセル論文（受理後）を
Introduction と Methods で引用する想定です。

---

## 6. 次にやるべき実験（優先順）

> 追加測定を行わない前提での実施計画は `HMT034_追加実験計画_測定なし版.md`、
> 手順は `HMT034_実験手順書.md` にある。本節は予算を確保できた場合の計画。

### 優先度 0：実験ではなく記録の確認（今すぐ）

**検体001〜012 の回収時細胞数の実測値。**
相対面積値は細胞数で正規化されていない（§7 来歴）。推定される検体ごとの倍率は 0.72〜1.50倍で、
検体006 が最大。実測値があれば再正規化して検証でき、なければ Limitations に書くしかない。
これが埋まるかどうかで、どちらの解析を本文に出すかが決まる。

### 優先度 1：2×2 要因デザインでの反復（これが最も効く）

現在の設計には**対照の欠落**がある。GFP + trametinib の群がないため、
「trametinib が SAM を下げるのは KRAS 依存か、どの細胞でも起きるか」を区別できない。

| | DMSO | trametinib |
|---|---|---|
| **GFP** | （現 GFP に相当） | **欠落** |
| **KRAS** | （現 DMSO に相当） | （現 trametinib に相当） |

設計要件：

- **4群すべてを同一バッチ・同一日に調製し、1回の測定ランに入れる** → PC1（34.2%）のバッチ軸が消える
- **n = 6/群**（計24検体）。検出力解析（§11-3）より、多重比較補正下で2倍の効果に 0.43、
  3倍に 0.94。観測された効果量（SAH 2.6倍、UDP-HexNAc 3.8倍、S7P 2.4倍、SAM 2.3倍）は
  すべて n=6 でカバーできる。n=3 では2倍の効果の検出力が 0.01 しかない
- **回収時細胞数を全検体で実測し、記録する**
- 測定順序は群をまたいでランダム化し、QC 試料を定間隔で挿入するよう依頼する
- 細胞数の実測値があれば、相対面積値を細胞数で割った値を一次エンドポイントにできる

**事前登録すべき仮説**（探索ではなく検証として書けるようにする）：
**ピリミジンヌクレオチドセットの KRAS による上昇と trametinib による低下**、
SAH の KRAS 依存・MEK 非依存の低下、SAM の trametinib による低下、
糖ヌクレオチドセット（**UDP・CDP を含まない7化合物**）の同方向の変化。

### 優先度 2a：ピリミジン合成の因果づけ（**最優先に変更**）

セット間の多重比較を通過する唯一の所見（HMDB "Pyrimidine bases"、対比2 *q* = 0.007）。
既知の機序（ERK が CAD Thr456 をリン酸化 → de novo ピリミジン合成、Graves 2000）があり、
**Western だけで検証に入れる**ため、費用対効果が最も高い。

a. **p-CAD (Thr456) / total CAD の Western**（2×2 の4群で）
b. **¹⁵N-グルタミンまたは ¹³C-アスパラギン酸トレーサー** → de novo 合成への標識流入
c. CAD ノックダウンまたは PALA / leflunomide による経路阻害で KRAS 表現型が戻るか

### 優先度 2b：糖ヌクレオチド系の因果づけ

セット定義により *P* が 0.007〜0.123 まで動くため、**優先度を 2a より下げた**。
ただし UDP-HexNAc の効果量（3.84倍）は本データで最大級であり、放棄はしない。

a. **¹³C₆-グルコースおよび ¹⁵N-グルタミン トレーサー** → UDP-GlcNAc への標識流入を測る。
   現在の「プールが増えている」は、合成増でも消費減でも説明がつく。これを分ける唯一の方法。
b. **O-GlcNAc 修飾の Western**（RL2 / CTD110.6） → 下流表現型の裏づけ。
   OSMI-1（OGT 阻害）、Thiamet-G（OGA 阻害）で双方向に動かす。
c. **GFAT1（GFPT1）の発現・活性**、および DON / azaserine による HBP 阻害で
   KRAS 表現型（増殖・遊走・管腔形成）が戻るか。

**リンパ管内皮に固有の仮説として検討の価値がある点**：
リンパ管内皮のマーカー分子は糖鎖修飾に強く依存する（podoplanin の O 型糖鎖、
VEGFR-3 の N 型糖鎖、LYVE-1 のヒアルロナン結合）。糖ヌクレオチド供給の増加が
これらの修飾を変えるなら、podoplanin–CLEC-2 を介した血小板との相互作用にも影響しうる。
**ただしこれは本データからは一切示されていない仮説であり、検証するなら
podoplanin の糖鎖修飾（移動度シフト／レクチンブロット）と血小板凝集能を直接測る必要がある。**

### 優先度 3：SAH 低下（KRAS 特異的・MEK 非依存の軸）

a. **AHCY / MTAP / MAT2A の発現**（qPCR・Western）
b. **global ヒストンメチル化**（H3K27me3, H3K9me2, H3K4me3 の Western）
   SAH は methyltransferase の product inhibitor なので、低下は脱抑制を意味しうる
c. **因果の検証**：AHCY 阻害剤（3-deazaadenosine など）で SAH を戻したとき、
   KRAS 表現型が打ち消されるか。「SAH 低下が原因か結果か」を分ける
d. Cystathionine の低下（0.56x）とあわせ、**転硫経路（CBS/CTH）**の発現も見ておく

### 優先度 4：ポリアミン・アセチル化

N1,N8-diacetylspermidine 7.8倍、N1-acetylspermidine 5.8倍（いずれも KRAS で上昇、
trametinib で低下）。SSAT1（SAT1）はアセチル化を担い、RAS/MYC の下流標的として知られる。

a. **SAT1 の発現**（qPCR・Western）
b. DFMO（ODC 阻害）でポリアミン枯渇したときに KRAS 表現型が変わるか

### 優先度 5：trametinib の用量・時間依存性

現在の1条件では MEK 依存性の強さを定量できない。
濃度と曝露時間を振って、**ピリミジンセット**と SAM の用量反応を取る。
先行論文には 100 nM の条件もあるため、20 / 100 nM の比較から入れる。

### 優先度 6（低）：クレアチン系・TCA

Creatine / Phosphocreatine の 3.6倍上昇は正規化非依存で、SAH と同じ MEK 非依存パターン。
TCA は両対比とも低下。いずれも現時点では現象の記載にとどめ、優先度 1 の反復で再現を見る。

---

## 7. 本ドラフトの来歴

- 数値の出典：Dropbox `/Michioストレージ/論文関係/●HMT結果/GIFUU-HMT-034/`
  の測定データ xlsx（表2・表3・図1 主成分得点・図1 因子負荷量・図2 HeatMap）と報告書 PDF、
  および HMT 追加提供ファイル `GIFUU-HMT-034_追加情報.xlsx`（測定順序・生ピーク面積値・内部標準値）。
- 検定・FDR・感度分析・図は本解析が実施（Python 3.13 / SciPy 1.18）。
- **2027-01-02 改訂**：報告書 PDF を全文通読し、Methods を報告書の記載に合わせた。変更点は以下。
  - **相対面積値の式**：報告書 4-1 の式は「ピーク面積 ÷（内部標準面積 × 試料量）」で、
    試料量を含む。ただし報告書 表1 では全12検体の試料量が公称 1 × 10⁶ cells、希釈倍率も
    両モードとも 1 で入力されているため、除数は全検体で同一の定数であり、数値としては
    「面積 ÷ 内部標準」と一致する。**以前の「内部標準のみで除している」という記載は
    数値としては正しいが、報告書の式の書き方とは食い違っていたので、正確な表現に改めた。**
  - 測定条件に試料導入（50 mbar、カチオン10秒／アニオン25秒）と MS キャピラリー電圧
    （4,000 V／3,500 V）を追加。定量は 10 µM 1点検量（内部標準 20 µM）と明記。
  - PCA・HCA の前処理で **N.D. がゼロで代用されている**ことを追加（報告書 5-4）。
    検出限界以下を欠測ではなくゼロとして主成分分析に入れている点は、PC の解釈に関わる。
  - 経路分類が **HMT 独自の編集物**であり、描かれた反応は一部を任意に表示したものである旨の
    但し書きを Methods に追加（報告書 4-5 の記載による）。
  - Phosphocreatine ほか21化合物が参考値扱いである旨を §0 に注記。
  - **PC2 の寄与率について**：報告書の図1 の軸ラベルは「18.5%」だが、測定データ xlsx の
    「図1 主成分得点」シートの寄与率は **18.4362%** であり、本ドラフト・原稿の「18.4%」が
    元データに忠実である。報告書の図のほうが丸め方を誤っている。査読者が報告書と
    突き合わせた場合に備え、ここに記録しておく。
- **2027-01-02 追加解析**：UDP 分岐の比（6通り）を検討し、§0 と Results・Discussion に追加した。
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
- **2026-12-31 再改訂**：主な変更は以下。
  - HMT 測定データの「代謝経路分類」「HMDB物性分類」シートから公式分類を抽出し、
    62＋30 セットで再検定した（メモ §14）。
  - **自前の「糖ヌクレオチド9化合物」セットに UDP・CDP を誤って含めていたことが判明。**
    両者はピリミジンヌクレオチドである。報告していた *P*=0.0007/0.0017 は過大で、
    真の7化合物では *P*=0.0067/0.0094。「本データで最も強い所見」という格付けを撤回した。
  - セット単位で最も頑健なのは **HMDB "Pyrimidine bases"**（対比2 *q*=0.007、
    セット間補正を通過する唯一のセット）。Results と Figure 1 の主軸を差し替えた。
  - trametinib は62経路中47経路を押し下げており、**特異的とは書けない**ことを明記。
    ただし経路代謝物は非経路ピークより大きく下がり（*P*=0.026）、
    中央値正規化後も残る（*P*=0.039）ため、全体的な信号変化だけでは説明されない。
  - 表3「定量結果」(pmol/10⁶ cells) を検証（メモ §15）。91化合物すべてで相対面積値との比が
    12検体を通じて一定（CV 0.000%）＝分母は播種時の公称値。HMT 自身の Ratio・p 値とも一致。
  - 先行論文（シングルセル）原稿から Methods を補完。Introduction と Discussion を執筆。
- かつて **[要補記]** と書いていた項目（KRAS 変異体の種別、trametinib の濃度・曝露時間、
  HDLEC のロット・継代数、回収日、検体と条件の対応表）は、2027-01-02 までに野澤先生のご回答と
  報告書 表1 ですべて埋まり、本ドラフトにも投稿原稿にも [要補記] は残っていない。
- **ただし回収時細胞数の実測値だけは埋まらない。**野澤先生のご回答により「記録されていない」
  ことが確定した。検体006 の解釈に直結する項目なので、Limitations に明記したうえで、
  比（UDP-HexNAc/UDP など、細胞数の影響を構造的に受けない量）で補強する方針とした。
