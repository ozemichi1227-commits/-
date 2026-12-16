# HMT-034（HDLEC）SAM/SAH × UDP-HexNAc 2軸解析

データ出典：Dropbox `/Michioストレージ/論文関係/●HMT結果/GIFUU-HMT-034/`
- `GIFUU-HMT-034_メタボローム解析試験測定データ.xlsx`（表2 相対面積値／表3 定量値）
- `GIFUU-HMT-034_メタボローム解析試験報告書.pdf`（2026-12-11、HMT 作成）

検体：ヒト皮膚リンパ管内皮細胞（HDLEC）12検体、1×10^6 cells/検体、各群 n=3
群：KRAS（001-003）／GFP（004-006）／trametinib（007-009）／DMSO（010-012）

**群構成の前提**：trametinib 群・DMSO 群はいずれも KRAS 発現株への投与（依頼者確認、2026-12-16）。
報告書の表1 には細胞背景の記載がないため、この前提は実験記録由来。
データとも整合する（DMSO の SAM/SAH 46.8 は KRAS 46.3 と一致、GFP 17.7 とは乖離）。
したがって実効的な対照は GFP のみで、KRAS 群と DMSO 群は独立に処理された
「KRAS 発現・非阻害」の2セット（合算 n=6、以下 KRAS-ON と表記）。

## 1. 事実（測定データの値）

相対面積値（内部標準・試料量で補正）、平均 ± S.D.

| 指標 | GFP (n=3) | KRAS (n=3) | KRAS+DMSO (n=3) | KRAS+trametinib (n=3) |
|---|---|---|---|---|
| SAM | 0.0397 ± 0.0065 | 0.0397 ± 0.0065 | 0.0473 ± 0.0042 | 0.0200 ± 0.0061 |
| SAH | 0.00223 ± 0.00021 | 0.00087 ± 0.00021 | 0.00102 ± 0.00014 | 0.00106 ± 0.00039 |
| SAM/SAH | 17.7 ± 1.3 | 46.3 ± 4.4 | 46.8 ± 4.7 | 19.1 ± 1.9 |
| UDP-HexNAc | 0.26 ± 0.03 | 0.99 ± 0.31 | 1.05 ± 0.13 | 0.75 ± 0.22 |
| GlcNAc-1P | 0.0277 ± 0.0040 | 0.0333 ± 0.0110 | 0.0380 ± 0.0044 | 0.0287 ± 0.0064 |

SAM 定量値 (pmol/10^6 cells)：GFP 35.3±5.5／KRAS 35.7±5.5／DMSO 42.3±3.2／trametinib 18.0±5.2
（SAH・UDP-HexNAc は表3 の定量対象外。相対面積値のみ）

群間比較（Welch の t 検定、本解析で算出）

| 指標 | KRAS-ON / GFP | trametinib / DMSO | trametinib / GFP |
|---|---|---|---|
| SAM | 1.10 (p=0.425) | 0.42 (p=0.005) | 0.50 (p=0.016) |
| SAH | 0.42 (p=0.001) | 1.04 (p=0.870) | 0.48 (p=0.019) |
| SAM/SAH | 2.63 (p<0.001) | 0.41 (p=0.004) | 1.08 (p=0.347) |
| UDP-HexNAc | 3.92 (p<0.001) | 0.71 (p=0.124) | 2.88 (p=0.059) |
| GlcNAc-1P | 1.29 (p=0.082) | 0.75 (p=0.113) | 1.04 (p=0.831) |

MEK 阻害による復帰率 =(DMSO − trametinib)/(DMSO − GFP)
SAH 3.6%／UDP-HexNAc 38.2%／SAM/SAH 95.1%／SAM 357%（GFP を通り越して低下）

注：A_0242 は UDP-N-acetylglucosamine と UDP-N-acetylgalactosamine の両方が候補として
付与されたピーク（m/z 606.075, MT 7.11）。GlcNAc/GalNAc を区別していないため UDP-HexNAc と表記。

## 2. 判断（解釈。データそのものではない）

### 2-1. SAM/SAH 比は、この実験では使ってはいけない

trametinib 群の SAM/SAH（19.1）は GFP（17.7）と一致する（p=0.35）。比だけを見れば
「MEK 阻害で正常化した」と読めるが、内訳は逆である。

- SAH は KRAS 発現で 0.42倍に下がり（p=0.001）、trametinib では**戻らない**（復帰率 3.6%、
  trametinib vs DMSO p=0.87）。SAH 低下は KRAS 依存・MEK 非依存。
- SAM は KRAS 発現では動かず（1.10倍、p=0.43）、trametinib で 0.42倍に下がる（p=0.005）。
  GFP と比べても 0.50倍（p=0.016）で、対照を下回る。

つまり分子と分母が別々の理由で下がった結果、比が偶然 GFP と同じ値に着地している。
代謝状態は GFP とは全く違う（SAM も SAH も対照の約半分）。
**論文では SAM/SAH を単一軸にせず、SAM と SAH を分けて提示すべき**と判断する。
図 A（SAM–SAH 平面）はこの点を可視化したもので、GFP → KRAS+DMSO は下向き（SAH 低下）、
KRAS+DMSO → trametinib は左向き（SAM 低下）と、移動方向が直交している。

### 2-2. 軸1（メチル化側）と軸2（ヘキソサミン側）は MEK 依存性が異なる

- 軸1（SAH 低下）：KRAS 依存、MEK 非依存（復帰率 3.6%）
- 軸2（UDP-HexNAc 上昇）：KRAS 依存（3.92倍, p<0.001）、MEK 部分依存（復帰率 38%、
  trametinib vs DMSO は p=0.124 で有意に届かず、trametinib vs GFP は依然 2.88倍）

2軸が独立に動くので、KRAS 下流の単一経路では説明できない。

### 2-3. 軸2の律速は UAP1 段階より下流／供給側にある可能性

GlcNAc-1P は KRAS-ON/GFP で 1.29倍（p=0.082）とほぼ動かず、UDP-HexNAc だけが 3.9倍。
ただし静的プール量の比較であり、フラックスの結論は出せない（13C トレーサーが必要）。

## 3. 本解析の限界

- n=3（KRAS-ON 合算で n=6）、多重検定補正なし。492ピーク中の数指標を取り出した探索的解析。
- SAH・UDP-HexNAc は定量値ではなく相対面積値。絶対濃度としては扱えない。
- SAM/SAH 比はイオン化効率の異なるピーク面積の比。群間比較には使えるが、比の絶対値
  （46 や 18 という数字）を他研究と直接比較することはできない。
- UDP-HexNAc の KRAS/GFP p 値は、本解析（有効数字2桁の表値から再計算）で 0.053、
  HMT 報告値は 0.060。生データの桁数の違いによる差と考えられる。
- KRAS 群と DMSO 群は同一条件（KRAS 発現・非阻害）だが別バッチであり、SAM で 1.19倍
  （p=0.153）、GlcNAc-1P で 1.14倍の差がある。バッチ間変動の目安として使える。
- trametinib の濃度・曝露時間は報告書に記載がなく、未確認。SAM の対照以下への低下が
  MEK 阻害の直接効果か、増殖停止に伴う二次的変化か、本データからは区別できない。
- Homocysteine は報告書 4-3 に「標準物質の直線性や添加回収率等の性能が乏しいため参考値」
  と明記されており、メチオニン回路の下流として使う場合は注意が必要。

## 5. PCA 因子負荷量（xlsx「図1 因子負荷量」492ピーク、2026-12-16 確認）

### 5-1. 事実（xlsx 記載の値）

主成分得点の群平均（xlsx「図1 主成分得点」より算出）

| | 寄与率 | GFP | KRAS | KRAS+DMSO | KRAS+tram | KRAS効果 | MEK効果 | 実験セット差 |
|---|---|---|---|---|---|---|---|---|
| PC1 | 34.2% | +14.7 | +4.8 | −10.0 | −9.5 | −9.9 | +0.5 | **+19.5** |
| PC2 | 18.4% | −10.2 | +9.7 | +4.8 | −4.2 | **+19.9** | **−8.9** | −0.6 |
| PC3 | 15.1% | +4.5 | −6.1 | +8.6 | −7.0 | −10.7 | −15.6 | −1.6 |

（KRAS効果 = KRAS − GFP、MEK効果 = tram − DMSO、実験セット差 = (KRAS+GFP)/2 − (tram+DMSO)/2）

PC2 因子負荷量 上位（492ピーク中）
Asn +0.98／N-Acetylglutamine +0.97／N-Acetylmethionine +0.94／**UDP-glucuronic acid +0.94**／
O-Phosphoserine +0.93／Ser +0.93／Glycerol 3-phosphate +0.91／Phosphocreatine +0.91／NMN +0.91／
CTP +0.90／dTDP-glucose +0.88／**UDP-HexNAc +0.88（17位）**／**CMP-NeuNAc +0.88（18位）**／
CDP +0.87／UDP +0.87／**GlcNAc-1P +0.75（53位）**／GDP-mannose +0.63／UDP-galactose +0.54／GDP-fucose +0.42

注目代謝物の因子負荷量

| 代謝物 | PC1 | PC2 | PC3 | PC2 順位 |
|---|---|---|---|---|
| UDP-GlcA | +0.12 | +0.94 | +0.04 | 4/492 |
| UDP-HexNAc | −0.40 | +0.88 | +0.09 | 17/492 |
| CMP-NeuNAc | −0.30 | +0.88 | +0.24 | 18/492 |
| GlcNAc-1P | 0.00 | +0.75 | +0.42 | 53/492 |
| F6P | +0.56 | +0.68 | +0.02 | 70/492 |
| G6P | +0.65 | +0.64 | −0.03 | 79/492 |
| SAM | +0.38 | +0.51 | +0.66 | 132/492 |
| SAH | +0.68 | **−0.52** | +0.43 | 129/492 |
| Met | +0.92 | +0.12 | −0.29 | 385/492 |
| Homocysteine | +0.83 | +0.05 | +0.27 | 451/492 |

PC1 因子負荷量 上位：Succinic acid +0.98／4-Methyl-2-oxovaleric acid +0.97／Pro +0.97／
Arabinonic acid-2 +0.96／Sulfotyrosine +0.96／N6,N6,N6-Trimethyllysine +0.96／
2-Oxoisovaleric acid +0.95／p-Cresol sulfate +0.95／N6-Acetyllysine +0.95／Met +0.92／γ-Glu 系ジペプチド多数

PC3 因子負荷量 上位：Aspartame +0.92／Cyclohexylamine −0.82／Urocanic acid −0.81／Spermine +0.81／
Ser-Glu +0.81／N-Acetyllysine +0.80／Adenine −0.79／Capryloylglycine −0.77／Triethanolamine −0.73

### 5-2. 判断（解釈）

**(a) 第1主成分（34.2%）は生物学ではなく実験セット差。**
PC1 の実験セット差 +19.5 に対し MEK 効果は +0.5。KRAS/GFP セットと trametinib/DMSO セットが
PC1 上で分離している。負荷が高いのは Succinic acid、分岐鎖ケト酸、Pro、Met、γ-Glu ジペプチド、
p-Cresol sulfate など、培地・回収条件で動きやすい物質群。
**データ全分散の3分の1はバッチ由来であり、群間比較はこのバッチをまたいで行えない。**
KRAS 群と DMSO 群が同一条件（KRAS 発現・非阻害）でありながら PC1 上で離れていることが、
その直接の証拠になっている。なお PC1 の「KRAS効果 −9.9」は GFP の 006（PC1 = +30.12）に
引きずられた値で、他の2検体は +13.5 と +0.5。外れ値1点由来なので解釈しない。

**(b) 第2主成分（18.4%）が KRAS 軸。**
KRAS 効果 +19.9、MEK 効果 −8.9（符号が逆＝部分的に戻る）、実験セット差 −0.6（バッチに直交）。
MEK 効果は KRAS 効果の 45%。§2-2 で UDP-HexNAc の復帰率を 38% と算出したのと整合する。
**群設計に左右されない独立の指標として、PC2 が KRAS 軸であることを支持する。**

**(c) 軸2（ヘキソサミン）は単一ピークの偶然ではなく、糖ヌクレオチド群としてまとまって動いている。**
UDP-GlcA（4位）、UDP-HexNAc（17位）、CMP-NeuNAc（18位）、dTDP-glucose、UDP、CDP、GlcNAc-1P が
すべて PC2 正側に並ぶ。492ピーク中の上位にこのブロックが固まって入ることは、
UDP-HexNAc 単独の p=0.053 という弱い検定結果を補強する。**論文では UDP-HexNAc 単独ではなく
「糖ヌクレオチドプール全体の上昇」として提示する方が、統計的にも生物学的にも強い**と判断する。

**(d) 軸1（メチル化）は PC2 の主要因ではない。**
SAM は PC2 +0.51（132位）、SAH は PC2 −0.52（129位）で、しかも符号が逆。
SAH は PC1（バッチ軸）に +0.68 と強く乗っている。Met +0.92、Homocysteine +0.83 も PC1 側。
**メチオニン回路はバッチ差の影響を強く受けており、SAH 低下（KRAS-ON/GFP 0.42倍, p=0.001）が
KRAS 由来かバッチ由来か、現在のデザインでは分離できない。**
§2-1 で「SAM/SAH 比は使えない」と判断したが、PCA はさらに厳しく、
**SAH 単独の解釈にも注意が必要**であることを示している。この点は追試が要る。

**(e) 第3主成分（15.1%）は解釈しない。**
高負荷に Aspartame、Cyclohexylamine、Triethanolamine、Capryloylglycine が並ぶ。
いずれも HDLEC の内因性代謝物として期待される物質ではなく、試薬・プラスチック由来の
夾雑物の可能性が高い。寄与率 15.1% を占めるが、生物学的解釈の対象から外すべきと判断する。

### 5-3. 5章の限界

- PC1/PC2 を「バッチ軸」「KRAS 軸」と呼ぶのは、群平均の差の大きさに基づく事後的な命名であり、
  PCA は教師なし手法なのでこのラベル自体が検定されたものではない。
- 因子負荷量は xlsx 記載値（相関係数）をそのまま引用。元のピークデータから再計算はしていない。
- 各群 n=3 の PCA であり、主成分の安定性は評価していない。
- (a) の「培地・回収条件で動きやすい物質群」は一般的な知見に基づく推測で、本データでは検証不能。

## 6. 表2 全492ピークのスクリーニング（2026-12-16 確認）

### 6-0. まず §2 の訂正

§2 で「KRAS-ON（KRAS群＋DMSO群, n=6）vs GFP」として算出した p 値（UDP-HexNAc p<0.001 など）は
**撤回する。** GFP はバッチA にしか存在しないため、バッチA+B を合算した群とバッチA の群を比べると
KRAS の効果とバッチ差が分離できない。n を 3→6 に増やしたぶん p 値が小さく出ているだけである。

正しくは、この実験には**バッチ内で完結する対比が2つ**ある。

- 対比1（バッチA 内）：KRAS vs GFP　n=3 vs 3
- 対比2（バッチB 内）：trametinib vs DMSO　n=3 vs 3

以下はすべてこの2対比で、xlsx 表2 の検体別相対面積値から Welch の t 検定を再計算し、
Benjamini–Hochberg で FDR 補正したもの。N.D. は欠測として扱い、両群とも検出 2/3 以上のピークのみ検定した
（対比1で 379ピーク、対比2で 364ピークが検定対象）。

### 6-1. 事実

| | 検定したピーク | nominal p<0.05 | FDR q<0.25 | FDR q<0.10 |
|---|---|---|---|---|
| 対比1 KRAS vs GFP | 379 | 71 | 68 | **10** |
| 対比2 trametinib vs DMSO | 364 | 45 | 10 | **2** |

FDR q<0.10 を満たす対比1の10ピーク
Tyr-Arg_divalent 0.29x (q=0.035)／N-Acetylgalactosamine 4-sulfate-1 0.37x (0.035)／
**Aspartame 0.43x (0.035)**／Carnitine 0.28x (0.036)／S-(2-Carboxyethyl)cysteine 0.19x (0.040)／
Ala-Hyp 0.48x (0.041)／Thr-Asp 0.29x (0.046)／Adenine 2.16x (0.047)／
**S-Adenosylhomocysteine 0.39x (0.051)**／5-Hydroxyindoleacetic acid 0.24x (0.051)

FDR q<0.10 を満たす対比2の2ピーク
**Sedoheptulose 7-phosphate 0.58x (q=0.092)**／XMP 0.24x (0.092)

両対比で nominal p<0.05 を満たす 15ピークの方向内訳

| | trametinib ↑ | trametinib ↓ |
|---|---|---|
| KRAS ↑ | **0** | **13** |
| KRAS ↓ | **0** | 2 |

KRAS↑ の13件が13件とも trametinib で低下（二項検定 p=0.0002）。

その13件：Sedoheptulose 7-phosphate（KRAS 2.44x / tram 0.58x）、N1,N8-Diacetylspermidine（7.98 / 0.67）、
γ-Glu-Glu（2.54 / 0.57）、3-Hydroxy-3-methylglutaric acid（7.84 / 0.54）、NMN（2.30 / 0.59）、
CDP-choline（2.86 / 0.75）、CMP（2.47 / 0.48）、IMP（2.97 / 0.29）、GMP（1.86 / 0.57）、
γ-Glu-Gln（2.37 / 0.71）、N-Acetylglutamic acid（5.51 / 0.33）、CDP（2.49 / 0.53）、γ-Glu-Cys（1.64 / 0.46）

一方、492ピーク全体での log2 比の相関は Pearson r = −0.069、Spearman ρ = +0.016（p=0.76）。

糖ヌクレオチド block の2対比

| 代謝物 | KRAS/GFP | p | q | tram/DMSO | p |
|---|---|---|---|---|---|
| dTDP-glucose | 3.90x | 0.047 | 0.26 | 0.71x | 0.210 |
| UDP-HexNAc | 3.79x | 0.053 | 0.27 | 0.71x | 0.124 |
| UDP-glucuronic acid | 1.76x | 0.109 | 0.38 | 0.82x | 0.337 |
| UDP | 1.63x | 0.081 | 0.34 | 0.50x | 0.037 |
| CMP-NeuNAc | 1.62x | 0.037 | 0.23 | 0.80x | 0.233 |
| CDP | 2.49x | 0.039 | 0.23 | 0.53x | 0.024 |
| CTP | 1.48x | 0.059 | 0.29 | 0.58x | 0.062 |
| GlcNAc-1P | 1.20x | 0.463 | 0.78 | 0.75x | 0.113 |
| UDP-galactose | 1.04x | 0.800 | 0.94 | 0.49x | 0.048 |
| GDP-mannose | 1.08x | 0.542 | 0.85 | 0.74x | 0.249 |
| GDP-fucose | 0.92x | 0.582 | 0.86 | 0.67x | 0.113 |
| UTP | 1.06x | 0.695 | 0.89 | 0.52x | 0.068 |

メチオニン回路（対比1 / 対比2）
SAM 1.00x (p=1.000) / 0.42x (p=0.005)、SAH 0.39x (p=0.001, **q=0.051**) / 1.04x (p=0.870)、
Met 1.00x / 1.17x、Homocysteine 0.59x (p=0.293) / 算出不可、Cystathionine 0.57x (p=0.032) / 0.65x (p=0.175)、
N-Acetylmethionine 1.92x (p=0.033) / 0.66x (p=0.062)、MTA 0.88x / 0.32x (p=0.060)

ポリアミン（対比1 / 対比2）
N1,N8-Diacetylspermidine 7.98x (p=0.006) / 0.67x (p=0.004)、N1-Acetylspermidine 5.73x (p=0.011) / 0.93x、
Putrescine 1.95x (p=0.094) / 0.78x、Spermidine 1.86x (p=0.173) / 0.91x、Spermine 0.44x (p=0.208) / 0.33x (p=0.046)

PPP（対比1 / 対比2）
Sedoheptulose 7-phosphate 2.44x (p=0.006) / 0.58x (p=0.0003)、Ribose 5-P 0.95x / 0.75x、
Ribulose 5-P 1.15x / 0.81x、6-Phosphogluconic acid 0.63x / 0.70x、PRPP 0.51x (p=0.055) / 算出不可

### 6-2. 判断

**(a) 「MEK 阻害が KRAS 代謝シグネチャを巻き戻す」という全体像は、このデータでは支持されない。**
492ピーク全体の log2 比の相関はほぼゼロ（r = −0.069）。もし trametinib が KRAS の代謝効果を
一律に打ち消すなら、強い負の相関が出るはずだが、出ていない。

**(b) ただし、両対比で動いたピークに限れば、方向は完全に一致している。**
KRAS↑かつ trametinib有意の13件が13件とも低下、逆方向は0件（二項検定 p=0.0002）。
**「KRAS が動かす代謝物のうち一部だけが MEK 依存で、残りは MEK 非依存」**と読むのが妥当。
(a) と (b) は矛盾しない。MEK 依存の部分集合が、全体の相関を動かすほど多くないということ。

**(c) MEK 依存の最有力は Sedoheptulose 7-phosphate とポリアミンのアセチル化。**
S7P は対比2 で q=0.092（2件しかない FDR 通過の1つ）、対比1 で 2.44x。
N1,N8-Diacetylspermidine は KRAS 7.98x / tram 0.67x で両対比とも p<0.01。
ただし R5P・Ru5P・6PG が動いていないので、S7P の変化を「PPP 全体の活性化」と書くことはできない。
非酸化的 PPP の特定段階、あるいは転写後的な分岐の可能性があるが、本データでは決められない。

**(d) 糖ヌクレオチド block は、個別検定では FDR を通らない。**
UDP-HexNAc は q=0.27、UDP-GlcA は q=0.38。§5 の PCA では PC2 上位（4位・17位）に並んだが、
これは4群12検体の勾配との相関であり、3 vs 3 の t 検定とは検出力が違う。
**「492ピーク中で個別に有意」とは書けない。書けるのは「PC2 という KRAS 軸に沿って
糖ヌクレオチドがまとまって並ぶ」までである。** この区別は論文で曖昧にしないこと。
なお trametinib 側では UDP 0.50x (p=0.037)、UDP-Gal 0.49x (p=0.048)、CDP 0.53x (p=0.024)、
UTP 0.52x (p=0.068)、CTP 0.58x (p=0.062) と、ピリミジンヌクレオチド全般が下がっている。
糖ヌクレオチドの低下はヘキソサミン経路特異的ではなく、ヌクレオチド供給側の低下を反映している可能性がある。

**(e) SAH の低下は、この解析で最も確からしい KRAS 効果のひとつ。**
対比1 でのみ算出し（バッチA 内）、q=0.051 で FDR 通過10件に入る。
§5-2(d) で「SAH が PC1 に乗るので KRAS 由来かバッチ由来か分離できない」と書いたが、
これは**バッチをまたいで合算した場合の話**であり、バッチA 内の対比1 には当てはまらない。
§5-2(d) のその部分は言い過ぎだったので、ここで修正する。
SAH 低下は KRAS 依存であり、かつ trametinib では戻らない（1.04x, p=0.870）＝MEK 非依存。

**(f) 外因性物質が上位に入っていることは、系統誤差の警告。**
対比1 の q<0.25 68件のうち6件（Aspartame、N-(o-Toluoyl)glycine、Phenol sulphate、Piperazine、
Salsolinol、Subaphylline）、対比2 の10件のうち3件（Benzoic acid、Capryloylglycine、Homoserinelactone）が
HDLEC の内因性代謝物として想定しにくい物質。とくに **Aspartame が対比1 の3位（q=0.035）**に入るのは、
KRAS 群と GFP 群のあいだに細胞由来でない系統差（試薬ロット、器具、処理順）があることを示唆する。
**この系統差は内因性代謝物にも同じようにかかっているはずで、対比1 の効果量は全体に割り引いて読む必要がある。**

### 6-3. 6章の限界

- 相対面積値（有効数字2桁）からの再計算。元のピーク面積値は参照していない。
- N.D. を欠測として除外したため、片群で検出限界以下になる物質（真の大きな差）は検定から落ちている。
  対比1 で 113ピーク、対比2 で 128ピークが検定対象外。
- FDR は各対比ごとに独立に計算。2対比をまたぐ同時推論の補正はしていない。
- 「外因性・夾雑物の疑い」は化合物名からの判断で、実験記録や試薬リストとは照合していない。
- 13ピークの「MEK 依存」は nominal p<0.05 の組み合わせであり、FDR 通過は S7P と
  N1,N8-Diacetylspermidine の2件のみ（対比2 基準で q<0.25）。追試前提の候補リストとして扱うこと。
- 全492ピークの数値は `HMT034_492peak_screen.csv` に出力してある。

## 7. HCA ヒートマップ（xlsx「図2 HeatMap」492ピーク、2026-12-16 確認）

xlsx には HCA の行順（Line 1–492）と標準化検出値（μ=0, σ=1）が全ピーク分収録されている。
報告書 5-4 の記載どおり N.D. は eps(0) で代用してから標準化されている。

### 7-1. 事実

**検体クラスタリング**（492ピークの標準化値、average linkage, 1−Pearson）
並び：005, 004, 006 ｜ 008, 011, 010, 012, 007, 009, 001, 002, 003
k=2 の分割は **GFP 3検体 vs 残り9検体**。k=4 で GFP / DMSO+008 / 007+009 / KRAS に分かれる。

検体間 Pearson 相関（抜粋）
- 群内：KRAS 001-003 間 +0.19〜+0.36、GFP 004-006 間 +0.27〜+0.43、DMSO 010-012 間 +0.39〜+0.59
- trametinib は 007-009 が +0.43 だが 008 は 007 と −0.06、009 と −0.00 で群内がまとまらない
- GFP vs DMSO が最も負（006 vs 010 で −0.53、006 vs 011 で −0.49、006 vs 012 で −0.44）
- KRAS vs DMSO は −0.21〜+0.11 で、KRAS vs GFP（−0.20〜−0.47）より近い

**検体ごとの外れ値数**（z>2 のピーク数）
001: 10／002: 11／003: 11／004: 18／005: 10／**006: 87**／007: 17／008: 12／009: 7／010: 0／011: 2／012: 10

**HCA 行順の最上位クラスター（Line 1–13）**
Octanoylcarnitine, N1,N12-Diacetylspermine, Nicotine, Phthalic acid, N-Monoacetylcystine,
Benzoic acid, Triethanolamine, N6-Formyllysine, β-Hydroxyisovaleric acid-1, Cyclohexylamine,
Morpholine, Cysteine glutathione disulfide, Hexylamine
Line 1–20 のうち 11 行で **検体 001 が最大値**を取る。

**注目代謝物の HCA 近傍**
- Line 96 Sedoheptulose 7-phosphate：近傍は CMP, CDP, NMN, γ-Glu-Glu, S-Methylglutathione, XMP
- Line 115 UDP-HexNAc：近傍は Phosphocreatine, CMP-NeuNAc, O-Phosphoserine, dTDP-glucose,
  GlcNAc-6P, CDP-choline, Creatine, N-Acetylaspartic acid
- Line 323 SAM：近傍は NADP+, O-Succinylhomoserine, Homoserinelactone, MTA, dUMP
- Line 412 SAH：近傍は Isocitric acid, N-Acetylgalactosamine 4-sulfate, Propionylcarnitine,
  3-Hydroxyproline, Gly-Gly-Gly, Phenol sulphate

**006 を除いた対比1 の再計算**（n=3 vs 2。参考：004 除外では p<0.05 が 71→38 件、006 除外では 60 件）

| 代謝物 | 全3検体 | 006 除外 |
|---|---|---|
| S-Adenosylhomocysteine | 0.39x p=0.0013 | 0.40x p=0.0165 |
| UDP-HexNAc | 3.79x p=0.0531 | 3.95x p=0.0511 |
| Sedoheptulose 7-phosphate | 2.44x p=0.0055 | **2.73x p=0.0563** |
| N1,N8-Diacetylspermidine | 7.98x p=0.0063 | 7.40x p=0.0053 |
| Adenine | 2.16x p=0.0010 | 2.35x p=0.0076 |
| Carnitine | 0.28x p=0.0004 | 0.29x p=0.0180 |
| Aspartame | 0.43x p=0.0003 | 0.43x p=0.0205 |
| CMP-NeuNAc | 1.62x p=0.0370 | 1.71x p=0.0320 |

### 7-2. 判断

**(a) HCA は §6 のクラスター構造を独立に再現している。**
HMT が実施した行クラスタリングで、§6 で「MEK 依存候補」として挙げた 13 ピークのうち
S7P・CMP・CDP・NMN・γ-Glu-Glu・XMP が Line 90–100 に隣接して並ぶ。
一方 UDP-HexNAc は Line 115 で CMP-NeuNAc・dTDP-glucose・GlcNAc-6P と並び、糖ヌクレオチドの塊を作る。
SAH は Line 412 と遠く離れ、KRAS で下がる別グループに入る。
**検定とは独立な手法（相関に基づく階層クラスタリング）が同じ3分割を出している**のは、
§6 の分類が検定の偶然ではないことの傍証になる。

**(b) 検体クラスタリングの第一分割は GFP vs 残り、つまり KRAS の有無。**
これは §5 の「PC1 はバッチ軸」と矛盾しない。PC1 は分散の34%を説明する1方向にすぎず、
全ピークの相関構造で見ると GFP が最も離れる。KRAS が DMSO より GFP から遠いことも、
「KRAS群・DMSO群がともに KRAS 発現・非阻害」という群構成と整合する。
ただし **trametinib 群は群内がまとまらない**（008 が DMSO 側に入る）。
薬剤の効き方に検体差があるか、008 の処理に問題があった可能性がある。曝露条件の記録確認を推奨。

**(c) 検体 006 は外れ値であり、唯一の対照群に含まれている。**
z>2 のピークが 87 個（他検体は 0–18 個）。§5 で PC1=+30.1 と突出していたのと同じ現象。
GFP は対比1 の唯一の対照なので、**この外れ値はすべての KRAS/GFP 比に影響する。**
ただし 006 を外して再計算しても SAH・UDP-HexNAc・N1,N8-diAcSpd・Adenine・Carnitine の比は
ほとんど変わらない（むしろ比は同じか大きくなる）ので、**これらの結論は 006 に依存していない。**
例外は **S7P で、006 を外すと p=0.0055 → 0.0563** と有意水準を割る。
S7P の対比1 側は 006 に依存しているので、「KRAS で 2.4倍」とは書かない方がよい。
S7P の根拠は対比2（trametinib 0.58x, q=0.092）に置くべきである。

**(d) 検体 001 に夾雑物の混入がある。**
HCA 最上位クラスター Line 1–13 は、Nicotine、Phthalic acid（可塑剤）、Triethanolamine、
Morpholine、Cyclohexylamine、Hexylamine、Benzoic acid と、内因性代謝物でない物質が並び、
Line 1–20 の 11 行で 001 が最大値を取る。**001（KRAS 群）で単独の混入イベントがあったと考えられる。**
§6-2(f) で Aspartame が対比1 の3位に入ることを系統誤差の警告として挙げたが、
HCA はその発生源の一つが検体 001 であることを示している。
内因性代謝物への影響は本データでは評価できないが、001 を含む KRAS 群の平均は
この混入の影響を受けている可能性がある。

### 7-3. 7章の限界

- 標準化値（有効数字3桁）からの再計算。元のピーク面積値は参照していない。
- N.D. が eps(0) 置換されているため、検出率の低いピークでは z 値が人工的な分布になる。
  実際、1検体のみ検出のピークは z=3.17 に張り付く。z>2 の計数にはこれが含まれる。
- 検体クラスタリングは average linkage・1−Pearson で本解析が計算したもの。
  HMT の図2 の樹形図（EMF/EPS 画像）とは照合していない。
- 「夾雑物」の判定は化合物名からの推測で、試薬・器具の記録とは照合していない。
- 006 と 001 を外した解析は感度分析であり、検体を除外した結果を主たる結果として採用すべきとは
  言っていない。除外の可否は実験記録（測定記録、細胞数、回収状況）と合わせて判断する必要がある。

## 8. 未確認のまま残っているデータ

- xlsx 内の 代謝経路分類シート、HMDB 物性分類シート、Appendix（未読）
  ※ PCA 主成分得点・因子負荷量は §5、表2 の492ピークは §6、HCA ヒートマップは §7 で確認済み
- Figures/（16図の EPS/EMF）、Graphs/（ピーク別グラフ EPS 492件・EMF 254件以上）は未閲覧

## 9. Leave-one-out 感度分析（2026-12-16 追加）

12検体を1つずつ除いて両対比を再計算した（392ピーク、`HMT034_TableS2_sensitivity.csv`）。

**どの1検体を除いても P<0.05 を保つピーク**
- 対比1（KRAS vs GFP）：9/392 — Tyr-Arg_divalent, N-Acetylgalactosamine 4-sulfate-1,
  Aspartame, Carnitine, S-(2-Carboxyethyl)cysteine, Ala-Hyp, Thr-Asp, Adenine,
  **S-Adenosylhomocysteine**
- 対比2（tram vs DMSO）：2/392 — **Sedoheptulose 7-phosphate**, XMP

判断：この9件は §6 の FDR q<0.10 の10件から 5-Hydroxyindoleacetic acid を除いたものと一致し、
対比2 の2件は q<0.10 の2件と完全一致する。**BH-FDR と leave-one-out という独立した2つの基準が
同じ集合を指している。** SAH と S7P がともにこの集合に入ることは、§7-2(c) の
「S7P の対比1 側は006依存」という指摘と矛盾しない（S7P は対比2 側で頑健）。
なお Aspartame がここにも残ることは、§6-2(f)・§7-2(d) の系統誤差が
単一検体の外れ値ではなく群間の系統差であることを示す。この点は軽視できない。
