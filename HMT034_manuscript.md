# Metabolomic profiling of KRAS Q61R-expressing human dermal lymphatic endothelial cells and the effect of MEK inhibition

**Running title:** Pyrimidine metabolism in KRAS-mutant lymphatic endothelium

**Authors:** [著者・所属は未確定。先生がお決めください]

**Corresponding author:** [未記入。なお先生の 2020年の *J Hum Genet* 論文では
Department of Pediatrics, Graduate School of Medicine, Gifu University,
1-1 Yanagido, Gifu 501-1194, Japan / michioo@gifu-u.ac.jp と記載されています。
現在も同じであればそのまま使えます]

---

## Abstract

**Background.** Somatic activating variants in *KRAS* cause complex lymphatic anomalies, and
the MEK1/2 inhibitor trametinib is used to treat them. Oncogenic KRAS reshapes metabolism in
cancer, but whether it does so in lymphatic endothelium, and what MEK inhibition does to the
metabolism of these cells, is not known.

**Methods.** Human dermal lymphatic endothelial cells expressing KRAS Q61R or AcGFP, and
KRAS Q61R-expressing cells treated with trametinib (20 nM, 48 h) or DMSO vehicle, were
profiled by capillary electrophoresis Fourier-transform mass spectrometry (n = 3 per group;
492 annotated peaks). Because single-peak tests are underpowered at this sample size,
metabolite sets defined by two classifications supplied with the measurement data were tested
by competitive permutation, and all analyses were repeated under three normalisations.

**Results.** Of 379 peaks tested, 12 reached *q* < 0.10 in the KRAS contrast and none did so
after MEK inhibition. Among 16 peaks significant in both contrasts, 14 were elevated by KRAS
and reduced by trametinib (exact binomial *P* = 0.0042). Tested as sets, pyrimidine
nucleotides were the only group to survive correction for the number of sets examined, rising
with KRAS (Δ*z* = +0.87, *P* = 0.012) and falling with MEK inhibition (Δ*z* = −1.39,
*q* = 0.007); CMP and CDP changed 2.4- to 2.5-fold and 0.48- to 0.52-fold in the two
contrasts. Nucleotide sugars moved in the same direction, but their statistical support
depended on how the set was defined (*P* = 0.007 to 0.123). S-adenosylhomocysteine fell to
0.39-fold with KRAS (*q* = 0.050) and was not restored by trametinib (1.07-fold, *P* = 0.79),
whereas S-adenosylmethionine was unchanged by KRAS and reduced by trametinib. MEK inhibition
lowered 47 of 62 pathway sets; this shift was larger for pathway-assigned peaks than for the
remainder (*P* = 0.026) and persisted after normalisation (*P* = 0.039).

**Conclusions.** In lymphatic endothelial cells, KRAS Q61R and MEK inhibition move pyrimidine
nucleotides in opposite directions, compatible with ERK-dependent activation of de novo
pyrimidine synthesis through CAD; however, N-carbamoyl-L-aspartate, the immediate product of
CAD, moved in the opposite direction (0.46-fold with KRAS, *q* = 0.075), so pool sizes alone
do not establish this mechanism. The fall in S-adenosylhomocysteine is KRAS-specific and
MEK-independent. These exploratory findings need confirmation in a design that includes a GFP
plus trametinib arm and that records cell number at harvest.

**Keywords:** lymphatic anomaly, KRAS, trametinib, metabolome, pyrimidine nucleotides, CAD

---

## Introduction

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

Here we profiled the metabolome of human dermal lymphatic endothelial cells expressing KRAS
Q61R, and of the same cells treated with trametinib, using capillary electrophoresis
Fourier-transform mass spectrometry. The study is exploratory, with three biological replicates
per group, and we report effect sizes and the concordance of metabolite sets between the two
contrasts rather than relying on any single significance threshold. The same cell model has
been characterised transcriptionally at single-cell resolution, where KRAS Q61R was associated
with a partial endothelial-to-mesenchymal transition and premature senescence [ref: single-cell
study, to be cited on acceptance]; the present work asks what accompanies those changes at the
level of metabolites.

---

## Methods

### Metabolome analysis

Juvenile foreskin-derived human dermal lymphatic endothelial cells (HDLEC; PromoCell,
Heidelberg, Germany; lot 519Z012.2) were cultured in EBM-2 (Lonza, Basel, Switzerland)
supplemented with 10% heat-inactivated fetal bovine serum, penicillin (100 U/mL) and
streptomycin (100 µg/mL) at 37 °C under 5% CO₂, and were used at passages 6–8. Cells
expressing KRAS Q61R or AcGFP alone were generated by lentiviral transduction by the method
described for NRAS Q61R in the same cell type (Yasue et al., *PLoS One* 2024), and as used in
the single-cell transcriptomic study of the present model [ref: single-cell study, to be
cited on acceptance]. In brief, cDNA encoding Q61R-mutant KRAS (NM_004985.5) was chemically
synthesised and cloned into pLVSIN-EF1α-AcGFP-C1 (Takara Bio, Otsu, Japan) to give
N-terminally AcGFP-tagged KRAS Q61R; an empty vector expressing AcGFP alone served as the
control and is the same construct as the control population of the single-cell study.
Recombinant lentivirus was produced in Lenti-X 293T cells and applied to HDLEC in the
presence of polybrene, and stably transduced populations were obtained by puromycin selection
with exchange of medium every 72 h.

Four groups were analysed (n = 3 per group): KRAS Q61R-expressing cells, AcGFP-expressing
control cells, and KRAS Q61R-expressing cells treated with trametinib or with DMSO vehicle.
Generation of the stably transduced populations took two weeks; drug treatment then followed
for a further 48 h, so that all cells were harvested 16 days after transduction. Cells were
seeded at 1 × 10⁶ cells per 10-cm dish and, where indicated, treated with trametinib (20 nM;
ChemScene, Monmouth Junction, NJ, USA) or with an equal volume of DMSO for 48 h; DMSO was
present at 0.1% (v/v) in both the trametinib and the vehicle groups. The entire dish was
harvested and used for metabolite extraction. Expression of the mutant and activation of the
pathway were confirmed by immunoblot for phospho-ERK1/2, and abolition of ERK phosphorylation
by trametinib at 20 nM was likewise confirmed, in the single-cell study of this model
[ref: single-cell study, to be cited on acceptance].

> Note that the trametinib experiments in the single-cell study used 6-well plates at
> 1 × 10⁶ cells per well, about six times the density per unit area of the present experiment.
>
> **[確認]** DMSO 0.1% は、野澤先生から伺った「培地 3 mL に 3 µL」の比から算出したものです。
> 10 cm ディッシュでも同じ比であったかをご確認ください。

> **[Important]** The number of cells at harvest was not recorded; 1 × 10⁶ is the number
> seeded. This is stated in the Limitations.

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

## Results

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

## Discussion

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
fragile. We therefore treat the hexosamine shift as the most readily testable of the hypotheses
this dataset generates — O-GlcNAc immunoblotting and ¹³C-glucose labelling would settle it —
rather than as a result established here.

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

### Limitations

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

---

## Figure legends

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

## References

1. Graves LM, Guy HI, Kozlowski P, et al. Regulation of carbamoyl phosphate synthetase by MAP kinase. *Nature* 2000;403:328–32. doi:10.1038/35002111
2. Sigoillot FD, Kotsis DH, Serre V, et al. Nuclear localization and mitogen-activated protein kinase phosphorylation of the multifunctional protein CAD. *J Biol Chem* 2005;280:25611–20. doi:10.1074/jbc.M504581200
3. Kotsis DH, Masko EM, Sigoillot FD, et al. Protein kinase A phosphorylation of the multifunctional protein CAD antagonizes activation by the MAP kinase cascade. *Mol Cell Biochem* 2007;301:69–81. doi:10.1007/s11010-006-9398-x
4. Huang M, Graves LM. De novo synthesis of pyrimidine nucleotides; emerging interfaces with signal transduction pathways. *Cell Mol Life Sci* 2003;60:321–36. doi:10.1007/s000180300027
5. Nozawa A, Ozeki M, Niihori T, et al. A somatic activating KRAS variant identified in an affected lesion of a patient with Gorham-Stout disease. *J Hum Genet* 2020;65:995–1001. doi:10.1038/s10038-020-0794-y
6. Yasue S, Ozeki M, Nozawa A, Endo S, Ohnishi H. Changes in cell morphology and function induced by the NRAS Q61R mutation in lymphatic endothelial cells. *PLoS One* 2024;19:e0289187. doi:10.1371/journal.pone.0289187
7. Homayun-Sepehr N, McCarter AL, Helaers R, et al. KRAS-driven model of Gorham-Stout disease effectively treated with trametinib. *JCI Insight* 2021;6:e149831. doi:10.1172/jci.insight.149831
8. McCarter AL, Dellinger MT. Trametinib inhibits lymphatic vessel invasion of bone in a mouse model of Gorham-Stout disease. *J Vasc Anom* 2023;4:e070. doi:10.1097/jova.0000000000000070
9. Xu Y, Zhou J, Lan Y, Ji Y. Precision medicine for somatic mutation-driven vascular anomalies. *Br J Dermatol* 2026;196:35–49. doi:10.1093/bjd/ljag409
10. Fernandes LM, Tresemer J, Vallejo A, et al. RAS-PI3Kα signaling regulates KrasG12D-induced lymphangiogenesis in complex lymphatic anomalies. *Dis Model Mech* 2026;19:dmm052932. doi:10.1242/dmm.052932
11. Kawada K, Toda K, Sakai Y. Targeting metabolic reprogramming in KRAS-driven cancers. *Int J Clin Oncol* 2017;22:651–9. doi:10.1007/s10147-017-1156-4
12. Pupo E, Avanzato D, Middonti E, et al. KRAS-driven metabolic rewiring reveals novel actionable targets in cancer. *Front Oncol* 2019;9:848. doi:10.3389/fonc.2019.00848
13. [先行論文（シングルセル）— 受理後に追加]

> 文献1–12 は PubMed で確認済み。書誌の体裁は投稿先の規定に合わせてください。

---

## Data availability

All metabolite measurements generated in this study are provided in Supplementary Table S1,
which lists the relative peak area of each of the 492 detected peaks in all 12 samples,
together with the compound assignment, the number of candidate assignments, and the fold
change, *P* value and Benjamini–Hochberg adjusted *P* value for both contrasts. Supplementary
Table S2 provides the leave-one-out sensitivity analysis for every peak. [Raw instrument data
files are held by the analytical provider and are available from the corresponding author on
reasonable request. — 確認事項: HMT との契約で生データを第三者に渡せるか]

## Funding

[未記入 — 研究費の名称と課題番号]

## Conflicts of interest

[未記入。該当がなければ: The authors declare no competing interests. なお trametinib は
ChemScene から購入したもので、企業からの提供ではありません]

## Ethics approval

This study used commercially obtained primary human dermal lymphatic endothelial cells and
did not involve the collection of material from identifiable human participants or the use of
animals. [確認事項: 岐阜大学の規程で、市販の初代細胞のみを用いる研究に倫理審査が必要か。
不要であれば「Institutional ethical approval was therefore not required.」、
承認を得ているなら承認番号を記載]

## Author contributions

[著者が確定してから記入。CRediT の枠組みでは、本研究の作業は次のように割り当てられます]

| CRediT role | 本研究での該当作業 | 担当 |
|---|---|---|
| Conceptualization | 研究の着想、KRAS Q61R をモデル化する判断 | [ ] |
| Methodology | 細胞モデルの構築、trametinib 処理条件の設定 | [ ] |
| Investigation | 細胞培養、遺伝子導入、薬剤処理、検体調製 | [ ] |
| Formal analysis | メタボロームデータの統計解析、セット単位の検定 | [ ] |
| Data curation | 492ピークの帰属確認、Supplementary Table の作成 | [ ] |
| Visualization | Figure 1、Supplementary Figures S1・S2 | [ ] |
| Writing – original draft | 原稿執筆 | [ ] |
| Writing – review & editing | 原稿の改訂 | [ ] |
| Supervision | 研究全体の監督 | [ ] |
| Funding acquisition | 研究費の獲得 | [ ] |

> CE-FTMS 測定そのものは Human Metabolome Technologies（山形県鶴岡市）に委託したもので、
> 受託測定は通常 authorship には当たりません。Methods に委託先を明記してあります。

---

## 図表ファイル

| 項目 | ファイル |
|---|---|
| Figure 1（8パネル） | `HMT034_Figure_draft.png` / `.pdf` |
| Supplementary Figure S1 | `HMT034_FigureS1_technical.png` / `.pdf` |
| Supplementary Figure S2 | `HMT034_FigureS2_robustness.png` / `.pdf` |
| Supplementary Table S1（492ピーク全件） | `HMT034_492peak_screen.csv` |
| Supplementary Table S2（leave-one-out） | `HMT034_TableS2_sensitivity.csv` |

---

## この原稿について

投稿用の本体だけを集めたファイルです。作業用の内容は含めていません。

| 内容 | 置き場所 |
|---|---|
| 結論の格付け、書ける／書けないの判断 | `HMT034_paper_draft.md` §0 |
| 次にやるべき実験（予算確保時） | 同 §6 |
| 数値の来歴と改訂履歴 | 同 §7 |
| 解析の全記録（§1–§15） | `HMT034_2axis_memo.md` |
| 追加測定なしの実験計画 | `HMT034_追加実験計画_測定なし版.md` |
| 実験手順書 | `HMT034_実験手順書.md` |

残っている未記入箇所は次のとおりです。下線部は先生にしか決められないものです。

| 箇所 | 必要なもの | 待ち |
|---|---|---|
| Authors / Corresponding author | 著者名、所属、連絡先 | **先生** |
| Methods DMSO 濃度 | 0.1% と記載済み。10 cm ディッシュでも同じ比だったかの確認のみ | **野澤先生** |
| Data availability | 生データを第三者に渡せるか（HMT との契約） | **先生** |
| Funding | 研究費の名称と課題番号 | **先生** |
| Conflicts of interest | 該当の有無 | **先生** |
| Ethics approval | 岐阜大学の規程で審査が必要か、番号 | **先生** |
| Author contributions | 著者確定後に表を埋める | **先生** |
| 文献13 | 先行論文（シングルセル）の書誌 | **受理待ち** |

Data availability・Conflicts of interest・Ethics approval・Author contributions は
下書きを入れてあります。確認事項を ［ ］ で示しました。
