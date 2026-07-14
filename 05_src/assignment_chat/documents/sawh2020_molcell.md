## Article

## Lamina-Dependent Stretching and Unconventional

## Chromosome Compartments in Early C. elegans

## Embryos

## Graphical Abstract

## Highlights

## d Chromosomes from early embryos resemble a barbell

## d Lamina interactions stretch chromosomes and separate

## compartments

## d Conventional compartments arise during gastrulation via

## long-distance associations

## d Single-chromosome clustering uncovers prevalent

## conformations

## Authors

Ahilya N. Sawh, Maxwell E.R. Shafer, Jun-Han Su, Xiaowei Zhuang,

## Siyuan Wang, Susan E. Mango

## Correspondence

susan.mango@unibas.ch (S.E.M.),

## ahilya.sawh@unibas.ch (A.N.S.)

## In Brief

## Sawh et al. use chromosome tracing to

## map whole-chromosome architecture

## during C. elegans embryogenesis. They

## show conventional A/B compartments

## arise at gastrulation. Prior to this

## developmental milestone, chromosomes

## adopt an extended barbell-like

## conﬁguration, which requires stretching

## by the nuclear lamina. Unsupervised

## clustering further uncovers the prevalent

conformations in single chromosomes.

## population level

## gastrulation

## time

## Whole-chromosome

## tracing in developing

## C. elegans embryos

## unconventional

## compartments

## conventional

## compartments

## ABB

## B

## A

## single-chromosome level

## Sawh et al., 2020, –111

April 2, 2020 ª 2020 Elsevier Inc.

## https://doi.org/10.1016/j.molcel.2020.02.006

## Molecular Cell

## Article

## Lamina-Dependent Stretching

## and Unconventional Chromosome

## Compartments in EarlyC. elegans Embryos

Ahilya N. Sawh, 1,2,* Maxwell E.R. Shafer, 1,2 Jun-Han Su,3 Xiaowei Zhuang,3 Siyuan Wang,3,4 and Susan E. Mango 1,2,5,*

## 1Biozentrum, University of Basel, 4056 Basel, Switzerland

2Department of Molecular and Cellular Biology, Harvard University, Cambridge, MA 02138, USA 3Howard Hughes Medical Institute, Department of Chemistry and Chemical Biology, Department of Physics, Harvard University, Cambridge,

## MA 02138, USA

4Department of Genetics, Yale University School of Medicine, New Haven, CT 06510, USA

## 5Lead Contact

*Correspondence: susan.mango@unibas.ch (S.E.M.), ahilya.sawh@unibas.ch (A.N.S.)

## https://doi.org/10.1016/j.molcel.2020.02.006

## SUMMARY

## Current models suggest that chromosome domains

## segregate into either an active (A) or inactive (B)

## compartment. B-compartment chromatin is physi-

## cally separated from the A compartment and com-

## pacted by the nuclear lamina. To examine these

## models in the developmental context of C. elegans

## embryogenesis, we undertook chromosome tracing

## to map the trajectories of entire autosomes. Early

## embryonic chromosomes organized into an uncon-

## ventional barbell-like conﬁguration, with two densely

## folded B compartments separated by a central A

## compartment. Upon gastrulation, this conformation

## matured into conventional A/B compartments. We

## used unsupervised clustering to uncover subpopula-

## tions with differing folding properties and variable

## positioning of compartment boundaries. These con-

## formations relied on tethering to the lamina to stretch

## the chromosome; detachment from the lamina com-

## pacted, and allowed intermingling between, A/B

## compartments. These ﬁndings reveal the diverse

## conformations of early embryonic chromosomes

## and uncover a previously unappreciated role for the

lamina in systemic chromosome stretching.

## INTRODUCTION

## Since the experiments of Emil Heitz, it has been recognized that

## the nucleus is heterogeneous in its organization (Heitz, 1928), but

## only recently have tools become available to precisely determine

## the three-dimensional (3D) arrangement of chromosomes. The

## advent of chromosome conformation capture and advanced

## DNA ﬂuorescence in situ hybridization (FISH) technologies led

## to the discovery that chromosomes occupy territories within

## nuclei, where they fold into large compartments and smaller to-

pologically associated domains (TADs) ( Beliveau et al., 2015; Cremer and Cremer, 2001; Dekker et al., 2002; Dixon et al.,

## 2012; Hou et al., 2012; Lieberman-Aiden et al., 2009; Nora

## et al., 2012; Sexton et al., 2012 ). A-type compartments are

## gene dense and enriched in open, active chromatin (euchro-

## matin). B compartments reﬂect compact chromatin (heterochro-

## matin) marked by repetitive sequences, repressive histone

modiﬁcations, and lamina association ( Bonev and Cavalli,

## 2016; van Steensel and Belmont, 2017 ). In addition, B compart-

## ments are identiﬁed by physical association between noncon-

## tiguous regions of heterochromatin along the chromosome

(Ahringer and Gasser, 2018; Lieberman-Aiden et al., 2009 ).

## The mechanisms that govern the formation of compartment

## boundaries are beginning to emerge. Compartments reﬂect tran-

## scriptional status, but transcription is neither necessary nor

sufﬁcient for their establishment ( Hug and Vaquerizas, 2018 ).

## Cohesin and CCCTC-binding factor (CTCF) promote looping to

form TADs but suppress some compartments ( Nora et al.,

## 2017; Nuebler et al., 2018; Schwarzer et al., 2017 ). B compart-

## ments also depend on the interaction of DNA with the nuclear

## lamina to promote and radially sequester heterochromatin in

## lamina-associated domains (LADs) ( Falk et al., 2019; Luperchio

## et al., 2014; van Steensel and Belmont, 2017 ). Recent

## genome-wide chromosome conformation capture (Hi-C) studies

## of cultured cells have suggested that the lamina interacts with B-

## compartment chromatin to promote its compaction and inhibit

## interactions with A compartments ( Ulianov et al., 2019; Zheng

## et al., 2018 ), but it is unclear whether the lamina performs these

roles in animals and at all stages of life.

## One complication of studying chromosome architecture is the

## variability of conformations that exists both in populations of

## cultured cells and in embryos. TAD and compartment structures

## vary from cell to cell, but consensus boundaries are often

deﬁned by population averages ( Bintu et al., 2018; Finn et al.,

## 2019; Flyamer et al., 2017; Nagano et al., 2013, 2017; Ramani

et al., 2017; Stevens et al., 2017; Szabo et al., 2018; Tan et al.,

## 2018; Wang et al., 2016 ). Recent Hi-C studies have shown that

## TAD and compartment structures are particularly dynamic in em-

## bryos. In zebraﬁsh, TADs and compartments are present prior to

## zygotic genome activation (ZGA), but they disappear during ZGA

## and recover only later in development ( Kaaij et al., 2018 ). In

96 – ª 2020 Elsevier Inc.

## Drosophila and mouse early embryonic development, TADs and

compartments arise progressively following ZGA (Du et al., 2017;

## Flyamer et al., 2017; Hug et al., 2017; Ke et al., 2017; Stadler

## et al., 2017 ). In C. elegans , the architecture of early embryonic

## chromosomes is unknown. However, maturing embryos have

## well-delineated TADs on the X chromosome, set by the dosage

compensation machinery ( Anderson et al., 2019; Crane et al.,

## 2015; Brejc et al., 2017). Weaker TADs and compartments along

## the autosomes have also been identiﬁed ( Crane et al., 2015), but

## it is unknown how or when they are generated. These collective

## observations have begun to elucidate embryonic structures and

## raise the questions of which chromosome conformations pre-

dominate in vivo and how they arise during development.

## New approaches are needed to reveal the diversity and shared

## properties of chromosome conformation in developing cell

populations.

## Here, we adapt high-throughput multiplexed DNA FISH to

## trace entire individual chromosomes in intact C. elegans

## embryos. Chromosome tracing by multiplexed FISH has the

## advantage of precisely and directly determining chromosome

## trajectories in single cells while preserving cellular and tissue

## integrity ( Bintu et al., 2018; Cardozo Gizzi et al., 2019; Mateo

## et al., 2019; Nir et al., 2018; Wang et al., 2016 ). We examine mul-

## tiple autosomal chromosomes during early embryogenesis and

## ﬁnd that, on average, they are organized in a barbell-like arms-

## apart conﬁguration, where epigenetically similar domains are

## physically separated. This organization then matures into con-

## ventional A/B compartments at the onset of gastrulation. We

ﬁnd that the early embryo signature is caused by two factors,

## the presence of structural heterogeneity in the population and

## the inﬂuence of the nuclear lamina. To gain a deeper understand-

## ing of the heterogeneity, we introduce unsupervised clustering to

## uncover and deﬁne groups of chromosomes that share similar

## conformations within the population. These groups are distin-

guished by regions of the chromosomes with greater variability.

## The subpopulations vary in their compartment boundaries and

## fundamental folding patterns; none are identical to the popula-

## tion average. Finally, we uncover a surprising role for the nuclear

## lamina to separate similar domains and thereby override the self-

attraction typical of epigenetically similar regions.

## RESULTS

## Visualization of Embryonic Chromosomes with

## Chromosome Tracing

## To deﬁne the higher-order architecture of interphase chromo-

## somes of early embryos, we adapted chromosome tracing by

## multiplexed FISH ( Bintu et al., 2018; Wang et al., 2016 ) for

## C. elegans (see STAR Methods). We generated labeled primary

## FISH probes that recognized 100-kb-sized regions spanning

## 22 TADs on the largest autosome, chromosome V (chrV), which

## were previously deﬁned by Hi-C of mixed/late-stage embryos

## (Figure 1A; Crane et al., 2015 ). When probed en masse, primary

## FISH probes revealed the whole chromosome territory ( Fig-

## ure 1 B). Primary probes also carried TAD-speciﬁc readout se-

## quences in their tails (Figure 1A), enabling us to identify individual

## TADs in sequential hybridizations on the same sample using

## unique secondary probes. We segmented the images in 3D us-

## ing contiguous primary probe signal as the marker of chromo-

## some territories and traced the conformation of chromosomes

within each volume (Figures 1A–1E and S1; see STAR Methods).

## Direct comparison of mean distances measured between TADs

## in chromosome traces to inverse contact frequencies from pre-

## vious Hi-C measurements ( Crane et al., 2015 ) yielded an overall

## high correlation (Pearson correlation coefﬁcient = 0.90), corrob-

## orating the tracing results ( Figure 1 F). To test the robustness

## of our measurements, we performed down-sampling of the

## chromosome traces, which produced similar measurements

(Figure S2A).

## Conventional Compartments Arise at the Onset of

## Gastrulation

## To deﬁne early embryonic chromosome architecture, we plotted

## the mean distances between each TAD pair in a matrix ( Figures

## 2A and S2A). We normalized the raw distances with their

## genomic distances while considering the polymer nature of the

## chromosome (where adjacent sequences are expected to be

## closest together in space) by ﬁtting the data to a power-law func-

## tion, as done previously ( Wang et al., 2016 ). The best-ﬁt curve

generated represents the expected spatial distances (Figure 2B),

## and the position of each data point relative to the curve repre-

## sents the observed/expected distance ( Figure 2 C). TAD pairs

## in red were closer in space than expected (TAD1–TAD8 and

## TAD18–TAD22), while those in blue were further apart than

## expected (TAD9–TAD17). These data reveal areas of highly

folded DNA.

## We performed eigenvector decomposition on the normalized

## spatial distance matrix to deﬁne compartments ( Lieberman-Ai-

## den et al., 2009; Wang et al., 2016 ). This standard method

## assumes two compartments exist and uses the sign of the ﬁrst

## principal component (PC1) to designate TADs to one compart-

## ment or the other. Previous studies with mature embryos sug-

## gested that all C. elegans autosomes are divided into three

compartments: two ‘‘arms’’ that resemble B compartments,

## with repetitive DNA, extensive lamina attachments and histone

## modiﬁcations associated with gene silencing; and a central re-

## gion that carries many unique genes and more active modiﬁca-

## tions, characteristic of an A compartment ( Figure 1 A) ( Ahringer

## and Gasser, 2018; Crane et al., 2015; Ikegami et al., 2010; Liu

et al., 2011 ).

## The eigenvector analysis revealed that compartments arose

gradually during development. In early embryos (2–24 cells),

## chrV left and right arms displayed opposite PC1 signs, suggest-

## ing they belonged to different compartments, and the center was

## not identiﬁed as its own compartment ( Figure S2 B; Figures 2 D

## and 2E, top). During gastrulation (25+ cells), the PC1 proﬁle

## changed markedly, and classiﬁed the arms as similar, distinct

from most of the center region ( Figures 2 D and 2E, middle),

## and reminiscent of the epigenetic proﬁle. Calculating the PC1

## proﬁle of chrV in late-stage embryos using Hi-C-derived contact

## frequencies between TADs ( Crane et al., 2015 ) generated a

## pattern similar to post-gastrulation chromosomes, with B com-

## partments in the arms and a central A compartment ( Figures

## 2D and 2E, bottom). These results indicate that gastrulation is

## a key developmental milestone for the emergence of conven-

tional compartments, which are absent from early embryos.

## – 97

## To test the universality of the early embryo organization, we

## traced the structure of chrI using 14 TAD-speciﬁc regions ( Fig-

## ure S3). The PC1 proﬁle was similar to that of chrV, with opposing

## PC1 signs for the two arms ( Figure S3E). We conclude that this

## organization may be a general feature of autosomes in early

## embryos and that these chromosomes lack conventional

compartmentalization.

## We asked what speciﬁc structural features distinguished early

## versus gastrula chromosomes. One possibility was that changes

## in long-range interactions between the arms were drivers of

Figure 1. Whole-Chromosome Tracing in C. elegans Embryos by Multiplexed FISH (A) Schematic of chrV annotated with TAD boundaries (orange ticks), Hi-C compartments (gray), boundaries of the chromosome arms and center deﬁned by epigenetic state and LADs, FISH probe positions (colored dots), and experimental design. (B) Example of raw data z-projections on an ~12-cell embryo. Scale bar, 5 mm. Foci from the same interphase nucleus are circled in blue as an example. (C) All foci detected in (B) colored by TAD identity (left), and the primary probe reconstruction (right). (D) Z-projection of 3D-segmentated chromosome territories by contiguous primary probe signal, where each volume is colored differently. A zoom-in of a region with detected segments and primary probe signal shown. (E) Examples chromosome traces, colored blue to red as in (A). (F) Pearson correlation of mean distances between TADs measured by FISH and inverse contact frequencies between the same genomic regions measured byHi-C. See also Figure S1.

## 98 –

## Figure 2. Conventional Compartments Arise during Gastrulation

(A) ChrV mean distance matrix in early embryos (2–40 cells), colored by distance (in mm). (B) Mean distances for TAD pairs as a function of genomic distance; the best-ﬁt line represents the expected spatial distance for each genomic distanc e. (C) Normalized distance matrix, plotted as observed spatial distance as a function of genomic distance for each TAD pair. Red denotes pairs that are cl oser than expected and blue the opposite. (D) Distance matrix of pre-gastrula embryos (top). Distance matrix of gastrulating embryos (middle). Contact frequency (CF) matrix of late-stage e mbryos (bottom). Data are from Crane et al. (2015) . (E) Eigenvector decomposition of the inter-TAD matrices in (D). Note the gradual appearance of the conventional B-A-B compartment conﬁguration (wh ite- black-white). (F) Each TAD from the inter-TAD matrices in (D) plotted in 2D principal-component space. In the pre-gastrula (top), the right and left arms are similar by PC2 but distinct by PC1. In gastrula (middle), the arms are similar by PC1 and PC2, and in late embryos (bottom), the arms are similar by PC1 but different by PC2. TADs of

## (legend continued on next page)

## – 99

## conventional compartment assignments. Another possibility

## was that changes in local folding between neighboring TADs ex-

## plained the compartment differences. To test these ideas, we

## created toy datasets with altered interactions between the left

## and right arms but constant local folding. Adding close interac-

## tions between the arms to the early-embryo spatial distance ma-

trix resulted in similar PC1 values in the arms ( Figure S2 C).

## Conversely, removing high-contact frequencies in the Hi-C ma-

## trix between the left and right arms led to complete loss of this

## pattern (Figure S2D). These results indicate that long-range inter-

## actions between the arms have a dominant effect on the PC1

proﬁle, driving the standard compartment calls. Furthermore,

## these results indicate that during gastrulation, the critical struc-

## tural changes that generate conventional compartments by

PC1 are the gains in arm-arm proximity ( Figures S2E and S2F).

## To achieve a more nuanced understanding of chromosome ar-

## chitecture in early embryos, we increased the dimensionality of

## compartment analysis by plotting both the ﬁrst and second prin-

## cipal components for each TAD. This analysis showed that the

## left and right arm TADs were similar by PC2 and were distinct

## from most of the central TADs, even in early embryogenesis (Fig-

## ures 2 F and S2B). In fact, PC2 accounted for almost as much

## variance in inter-TAD pairwise distance patterns as PC1 (32%

## PC1, 22% PC2). These results suggest that PC2 may be more

## reﬂective of the local proﬁle of the chromosome, while PC1 re-

ﬂects the extended distances between the arms.

## To deﬁne groups of similar TADs unbiasedly and with

## increased sensitivity to the dimensionality of the data, we used

## graph-based methods to cluster TADs directly from the normal-

## ized distance matrix and plotted the results in 2D PC space (see

## STAR Methods ). This analysis in early embryos identiﬁed three

## sections corresponding to the left arm, center, and right arm (Fig-

## ures 2 F and S2B). These collective ﬁndings indicate that chrV

## displays unconventional compartments, meaning two similarly

## folded B-compartment-like arms that are separated in space

## by an A-compartment-like central region. These unconventional

## compartments then mature into conventional ones, with associ-

## ating B regions, at the onset of gastrulation ( Figures S2 E

and S2F).

## Early Embryonic Chromosomes Adopt a Barbell-like

## Organization

## We examined early embryonic chromosomes to gain a better un-

## derstanding of their unconventional conﬁguration. We found that

## the closest TAD pairs were within the arms; TAD1–TAD8 and

## TAD18–TAD22 contained low normalized distances, while the

## central TADs (TAD9–TAD17) were more widely spaced ( Fig-

## ure 2 C). These results suggested that the chromosome arms

## were highly folded over multiple contiguous TADs, while the cen-

ter was more extended at the inter-TAD scale.

## We conﬁrmed these results with independent experiments at

## higher resolution using tracing libraries below the TAD scale

## (adjacent 100-kb regions), one to cover the center (TAD12–

## TAD14) and two others to span sections of the left and right

## arms (TAD2–TAD7 and TAD17–TAD19; Figure 3A). Higher-reso-

## lution tracing revealed that the center had large pairwise dis-

## tances over most genomic ranges, and folds <1 mm were

## conﬁned to nearest neighbors, while the arms contained tighter

## domain-like structures ( Figure 3 B). We compared traces be-

## tween the left arm and the similarly sized center and found that

## center traces produced signiﬁcantly larger pairwise distances

and larger radii of gyration ( Figures 3C and 3D).

## To deﬁne the folding pattern of each section better, we ﬁt the

## raw data to a power law function of genomic distance versus

## spatial distance for each region pair and derived the scaling ex-

## ponents (s) and folding step sizes ( a) for each chromosome sec-

## tion from these measurements ( Figure 3 E; see STAR Methods )

## (Mirny, 2011). These variables provide quantitative measures of

how the length of the polymer relates to the volume it occupies,

## where a describes the compaction and s describes the path/

## directionality of the ﬁber. The center of chrV had the largest

## step size (larger a value), indicating it was less compact than

## the left or right arms (i.e., the green line above the red/blue, Fig-

## ure 3

## E). However, with increasing genomic distance, the growth

## of the spatial distance between regions in the center was slower

## than that of the arm regions, leading to a smaller scaling expo-

## nent ( s). The smaller s value may be caused by pairwise dis-

## tances in the center of the chromosome approaching a global

## conﬁnement (e.g., the territory or nuclear edge) due to their intrin-

## sically larger step sizes. The chromosome arms contained

## slightly smaller angles measured at the vertices between three

consecutive TADs compared to the center ( Figures 3 F–3H).

## More acute angles between TADs are consistent with tighter

folding.

## These data reinforce the notion that the arms resembled one

## another by local folding in early embryos, before they were

## designated as conventional B compartments by eigenvector

## analysis. Thus, chromosome tracing at both the inter-TAD and

## intra-TAD scale demonstrated that the arms and center of early

## embryonic chromosomes possessed different local topologies

## and suggested that the chromosomes assumed a barbell-like

## conﬁguration of an extended central region separating two

## more densely folded arms. The similar folding of chrV arms

## versus center is consistent with their similar epigenetic proﬁles

## (Ahringer and Gasser, 2018; Gaydos et al., 2014; Ikegami

## et al., 2010; Liu et al., 2011; Mutlu et al., 2018 ). However, the

## overall barbell organization in early embryos showed that not

## all epigenetically similar domains were consolidated in space

## (i.e., TADs in the arms). This result indicates that long-range ho-

## motypic interactions do not dominate the architecture of early

C. elegans embryos.

## Lamina Association Stretches Chromosomes and

## Overrides B-Compartment Self-Association

## We asked what properties of early embryonic nuclei generated

## the barbell arrangement. Mitotic chromosomes, which are stiff

the same compartment are labeled by shape ( B, ,, x); compartment calls are presented as white/gray/black bars. Unconventional compartment borders (pre- gastrula) were deﬁned by spectral clustering, and conventional compartment borders (later stages) were deﬁned by standard eigenvector value (see STAR Methods). See also Figures S2 and S3.

## 100 –

Figure 3. Early Embryonic Chromosomes Adopt a Barbell-like Organization (A) Schematic of high-resolution tracing regions (consecutive 100-kb regions) of the left arm, center, and right arm. Regions 15–18 contain repetit ive sequences and were not uniquely probe-able. TAD boundaries are represented by orange ticks. (B) Mean distance matrices between regions in the left arm, center, and right arm. (C and D) Comparison of the center and left arm in overall mean pairwise distances (C) and radii of gyration. (D) Data are presented by raincloud plot: individual points, the distribution curve, and boxplots representing the median, boxed by the 25 th to 75th percentiles. Whiskers extend to the highest and lowest data points, not including outliers (gray circles). Signiﬁcance calculated by one-way ANOVA. (E) Power-law scaling of spatial distance to genomic distance for the left arm, right arm, and center. s (scaling exponent) and a (step size) are derived from the best ﬁt curve (solid lines). The 95% conﬁdence intervals of the ﬁts are as follows: lefta (0.937, 0.946), left s (0.138, 0.149), center a (1.121, 1.128), center s (0.101, 0.108), right a (1.00, 1.033), and right s (0.159, 0.185). (F) Schematic of angle measurements between consecutive TADs (i.e., at the vertex of TAD (n /C0 1)-TAD(n)-TAD(n + 1)) in all individual traces. (G) Histogram of the angles generated between all consecutive TADs. The data are ﬁt to a kernel distribution (solid line), contrasted with the expecte d values for a random walk polymer (dashed line). (H) The angles data in (G) split by section: the left arm, center, and right arm. The means of the arms are signiﬁcantly smaller than the center by two-sam ple t test without assuming equal variances.

## – 101

## and rod-like, might be expected to display this behavior ( Gibcus

## et al., 2018 ); however, the interphase chromosome conforma-

## tions found here did not resemble the compact and uniform

## helical winding of mitotic chromosomes ( Figures 2 and 3). Alter-

## natively, tethering to the nuclear lamina, via LADs, could dictate

## chromosome conformation ( Figure 4 A). To test this idea, we

Figure 4. CEC-4 Stretches Chromosomes and overrides B-Compartment Self-Association (A) ChIP-seq signal for LEM-2 (lamina association) across chrV, plotted as Z score of ChIP-input for two replicates (blue lines) (top). Z score difference ( cec-4 /C0 wild-type [WT]) of LEM-2 ChIP (average of two replicates) (bottom). Regions in red indicate loss of lamina association in the mutant. Data are from Gonzalez- Sandoval et al. (2015) . (B) Mean distance matrix between TADs in cec-4 mutants. (C) Mean distances between TADs in WT and cec-4. (D) Radii of gyration in WT and cec-4 traces. Data are presented by raincloud plot as in Figure 3. Signiﬁcance was calculated by one-way ANOVA. (E) TAD-speciﬁc changes in normalized mean distance from WT to cec-4 embryos. WT LADs are displayed by purple bars. (F) Scaling of mean distance versus genomic distance for WT (blue) and cec-4 (red). The 95% conﬁdence intervals are as follows: WT a (1.024, 1.055), WT s (0.179, 0.194), cec-4 a (0.767, 0.824), and cec-4 s (0.196, 0.228). (G) Example cec-4 chromosome traces in xy projection (grid size = 500 nm). TADs of the left (blue) and right (red) arms were enclosed in 3D Delaunay tri- angulations to visualize their volumes. The distances between arm centroids were measured and plotted with kernel distribution ﬁts (right), indica ting chrV arms are closer in cec-4. (H) Schematic representation of chrV conformations in WT and cec-4 mutants. See also Figure S4.

## 102 –

Figure 5. Single Chromosomes Fold into Multiple Higher-Order Conformations (A) UMAP plot of chrV clusters, where each dot represents a single trace (left). UMAP of clusters a-g-b, showing a possible transition (right). Colors represent clusters deﬁned in 20D space. (B) Dispersion of TAD pairs versus mean distance (seeSTAR Methods). TAD pairs with lowest variance have low dispersion, and pairs with high variance have high dispersion (top and bottom 5% in red). (C) Distance matrices of each cluster in (A). (D) Difference matrices between each cluster and the population average (red, compaction; blue, separation).

## (legend continued on next page)

## – 103

## disrupted lamina attachment by mutation of cec-4. cec-4 en-

## codes a chromodomain protein that links methylated H3K9 re-

gions to the lamina ( Gonzalez-Sandoval et al., 2015 )( Figure 4A).

## Importantly, this mutation maintains both heterochromatin and

## lamina integrity, allowing us to disrupt chromosome tethering

selectively (S. Gasser, personal communication).

## Lamina detachment via loss of CEC-4 reduced pairwise

## distances overall in chrV ( Figures 4 B and 4C). Individual cec-4

## chromosome traces also produced smaller radii of gyration, indi-

## cating that the chromosome occupied less space in the nucleus

## (Figure 4 D). All TAD pairs were closer in the mutant, including

## TADs from the central A-like compartment, where no association

## with the lamina has been previously detected ( Figure 4E). Simi-

larly, chrI traces also displayed compaction in cec-4 mutants,

## although the phenotype was less severe ( Figure S4). Differences

## in the severity of structural effects may be due to the speciﬁc ge-

## netic makeup of each chromosome or different dependencies on

## CEC-4. We conclude that stretching by CEC-4 is a common

feature of both autosomes chrV and chrI.

## We examined the scaling exponent and step size of cec-4

## chromosomes. The whole-chrV step size ( a) was markedly

## reduced in cec-4 (0.80) compared to wild-type (1.04), while the

## scaling exponent of spatial distance to genomic distance ( s)

## was slightly larger ( Figure 4F). These results suggest that cec-4

## chromosomes rely on smaller folding steps to become more

## compact than wild type. Since lamina attachment occurs prefer-

## entially in the arms but compaction was systemic in cec-4 mu-

## tants ( Figures 4 A, 4E, and S4), stretching occurred beyond

## regions of direct physical contact. Moreover, loss of CEC-4

## allowed the left and right B-compartment-like arms to come

## into close proximity ( Figures 4 B and 4G), indicating that lamina

## tethering overrides homotypic B-compartment interactions in

## early embryos. We conclude that tethering to the lamina

## stretches chromosomes over both long and short genomic dis-

## tances, thereby contributing to the barbell organization of the

early embryo ( Figure 4H).

## Single Chromosomes Fold into Multiple Higher-Order

## Conformations

## Current approaches using Hi-C and DNA FISH determine either

## population-average or single-molecule conﬁgurations, but

## neither approach can identify and quantify prevalent conforma-

## tions or detect regions of variance within a population. To

## address these issues, we analyzed individual traces by adapting

## Seurat, an unsupervised, graph-based clustering toolkit that was

## originally developed to identify populations of similar cells from

single-cell RNA-sequencing (scRNA-seq) data ( Butler et al.,

## 2018; Macosko et al., 2015; Satija et al., 2015 ). We reasoned

## that each pairwise measurement from chromosome tracing

## was analogous to a gene expression value, while each chromo-

## some trace was analogous to a cell. Like RNA expression, we

## expect some variables to be interdependent (e.g., neighboring

## regions) and others to be independent, which would be uncov-

## ered by unsupervised clustering. We performed single-chromo-

## some clustering based on the pairwise distance patterns of

## 1,629 wild-type whole-chrV traces, which contained 231 vari-

## ables corresponding to the unique measurements between the

22 TADs.

## Analyzing the traces by pairwise distance patterns using 20

## principal components (i.e., dimensions) followed by graph-

## based clustering yielded four subpopulations (clusters a–d; see

## STAR Methods). Clusters a–d were visualized in two dimensions

## by uniform manifold approximation and projection (UMAP) or

t-Distributed Stochastic Neighbor Embedding ( t-SNE) plots,

## where each dot represents a single chromosome trace ( Figures

## 5A and S5A). Examination of the clusters by individual experi-

## ments eliminated the possibility that any cluster arose due to

batch effects ( Figure S5B).

## We classiﬁed TAD pairs by the level of variance in the total

## dataset and identiﬁed pairs that were markers of unique vari-

## ability within each cluster. This analysis revealed that lowest total

## variance among all traces occurred between select pairs of the

left arm and between the left arm and center ( Figure 5 B). Thus, chrV contained distinct regions of relatively stable folding.

## Markers of unique variability (measurements that distinguished

## chromosomes in one cluster versus all other clusters) were

## concentrated in TAD pairs within and between the left and right

## arms (Figure S5D), indicating these relationships were the drivers

of differential clustering.

## To analyze the conformations of the subpopulations, we

## derived spatial distance matrices and difference matrices be-

## tween each cluster and the population average ( Figures

## 5C and 5D). We further generated normalized distance matrices

## and compartment assignments for each cluster ( Figures 5E and

## 5F; see STAR Methods ). Cluster a (29% of traces) was charac-

## terized by a tightly packaged TAD1–TAD5, a transitional TAD6–

## TAD12 (mixed high and low normalized distances), and a loosely

## packaged TAD13–TAD22 (Figures 5E and 5F). Cluster b (24% of

## traces) resembled a near-mirror image of cluster a and contained

a loosely packaged TAD1–TAD10, a transitional TAD11–TAD13,

## and a tightly packaged TAD14–TAD22. A unifying feature of

## clusters a and b was the separation of the two arms, with corre-

## sponding PC1 proﬁles, similar to the population average struc-

ture (Figures 2A and S5E).

## In contrast, cluster g contained traces with evenly folded left

## and right arms in close proximity, suggesting a barbell chromo-

## some folded in two ( Figures 5 C–5E). Only cluster g produced a

## plaid pattern on the normalized distance matrix and a PC1 pro-

## ﬁle, where the arms were classiﬁed similarly and the center

## was distinct ( Figures 5E and S5E). Cluster g therefore displayed

## conventional compartmentalization with increased long-range

## homotypic interactions, similar to the population average of

## post-gastrulation chromosomes (Figure 2). These results explain

## why conventional compartments were not detected in the

(E) Normalized distance matrices for each cluster as observed/expected values. Compartment calls are presented as in Figure 2. Only cluster g displays con- ventional compartmentalization. (F) Each TAD from the cluster distance matrices plotted in 2D principal-component space. TADs of the same compartment are labeled by shape ( B, ,, x). A simpliﬁed cartoon for each cluster is shown to the right, colored by TAD. See also Figures S5 and S6.

## 104 –

## early-embryo population average (Figures 2 and S2B), since they

represent only 23% of individual traces.

## The conformation of cluster d was the most dissimilar from the

others, with large pairwise distances and long-distance loops.

## Cluster d was characterized by large, positive changes in dis-

tances relative to the average for almost all TAD pairs (Figure 5D),

## large radii of gyration ( Figure S5 C), and a lack of close multi-

## domain structures. From compartment analysis, cluster d was

## highly disorganized (alternating positive and negative PC1

## values) and may have been too stretched to reveal correlations

between many contiguous TADs ( Figure S5E).

## We conﬁrmed the results of the sub-population analysis by

## examining arm-arm distances in individual traces from each

## cluster ( Figures S5 F–S5H). These results indicate that single-

chromosome clustering yielded bona ﬁde sub-populations,

## which differed in their inter-arm proximities. Together, these an-

## alyses revealed that chromosomes retained a barbell conﬁgura-

## tion in three of the four clusters (i.e., all but cluster d). In each

## case, however, the barbell deviated from the population average

## either by the extent of folding in the arms ( a and b) or by having a

bent bar ( g).

## We performed similar analysis for chrI. Five higher-order con-

## formations were uncovered by clustering, demonstrating that

## structural diversity and variable compartment boundaries are

broad features of early embryonic chromosomes ( Figure S6 ).

## These results collectively demonstrate that there is no absolute

## boundary between compartments from cell to cell. The variable

## boundaries may help explain why previous studies failed to

## detect sharp boundary transitions between Hi-C compartments

## or LADs ( Crane et al., 2015; Ikegami et al., 2010 ), as they were

## based on population averages, which would dilute the effect of

each distinct conformation.

## Fractal Globule Folding Patterns Reﬂect up to Half of

## Endogenous Conformations

## The fractal globule model describes one possible chromosome

## architecture in which the DNA ﬁber is packed tightly into globules

## at all scales (meaning sequences close in genomic distance are

## preferentially close in spatial distance), the chain does not cross

## itself, and it has a scaling exponent of spatial distance to

## genomic distance of one-third ( Mirny, 2011 ). The existence of

## this pattern in vivo has been supported by Hi-C evidence but

## questioned by recent multiplexed FISH data in human cells ( Lie-

## berman-Aiden et al., 2009; Mirny, 2011; Wang et al., 2016 ). We

## examined the folding schemes of the chrV clusters through po-

## wer-law function ﬁt to deﬁne the folding patterns of the chromo-

## somes and determine if any resembled a fractal globule polymer

(Figure 6A).

## Clusters a and b had larger scaling exponents ( s = 0.24–0.28)

## than the population average ( s = 0.19, Figure 4 G) or clusters g

## and d (s = 0.11–0.14). Conversely, the step size for clusters g

## and d were larger than those for clusters a and b (Figure 6

A).

## These parameters suggested that chromosomes in clusters a

## and b folded similarly to fractal globules at the whole-chromo-

some 21-Mb scale (blue curve similar to dotted curve,Figure 6A).

## However, chromosomes in clusters g and d did not fold in a

## fractal manner but instead favored long-range genomic interac-

## tions with large step sizes. The clusters of chrI also displayed

## divergent spatial distance scaling, with chrI cluster 4 most

## closely resembling the fractal globule model predictions ( Fig-

## ure S6E). These results show that the different chromosome sub-

## populations have fundamentally different folding schemes, some

of which conform to the fractal globule model.

## Lamina Association Is Required for Open Morphology

## Traditionally, the lamina is a site of DNA compaction, but our

## analysis of the average chromosome conﬁguration suggested

## a role in chromosome stretching. To gain further insight, we

investigated the effects of lamina tethering on the chrV clusters.

## First, we asked whether the variable morphology reﬂected differ-

## ential tethering locations. Second, we determined the repercus-

sions of removing lamina attachments on structure.

## The location of tethering was variable, as the distance of any

## TAD to the nuclear boundary in individual traces varied consider-

## ably (Figure 6B). This variability may be a result of dynamic on-off

## events of chromosome regions, as seen in other studies ( Kind

et al., 2013, 2015; van Steensel and Belmont, 2017 ). Intriguingly,

## distended regions typically coincided with proximity to the lam-

## ina. For example, the extended right arm of cluster a chromo-

## somes (TAD22), and the center of cluster g chromosomes

## (TAD11) were closest to the lamina (Figure 6A). Cluster d chromo-

## somes were closer to the lamina than all others throughout their

## lengths, particularly at TAD6, TAD10, and TAD21. This result

## suggests that cluster d chromosomes have more tethering sites

## than other conﬁgurations and are consequently stretched to a

greater degree.

## To test this model of lamina stretching, we clustered cec-4

## chromosome traces to deﬁne what conformations exist upon

loss of lamina association. At this single-chromosome level,

## comparison of chrV wild-type and cec-4 traces showed a

## marked separation by genotype in tSNE space, indicating that

## few speciﬁc conformations were shared ( Figure 7 A). chrV

## cec-4 traces segregated into three clusters (clusters 0–2;Figures

## 7A–7C). Difference matrices between clusters 0–2 and the wild-

## type total revealed that all cec-4 clusters showed widespread

## compaction at the inter-TAD level, with the greatest proximity

## gains in the mutant occurring between TADs of the left and right

## arms, particularly in cluster 2 ( Figure 7 D). Individual traces in

## cec-4 clusters also displayed smaller radii of gyration than all

## wild-type clusters ( Figure 7 B). ChrV cec-4 clusters 0–2 resem-

## bled more compact versions of wild-type clusters a–g (Figures

## 7C and 5B), supporting our previous population average conclu-

## sion that the lamina stretched the chromosomes. ChrI in cec-4

## mutants also showed an increase in short and long-range inter-

## actions in two out of three subpopulations (65% of traces; Fig-

## ures S7 A–S7C). Furthermore, a distinct subpopulation similar

## to wild-type chrV cluster d (extended and long-range looping)

## was not resolved in cec-4 mutants. These results suggest that

## lamina tethering was required to form conformations similar to

## those of cluster d, but not clusters a–g. Moreover, they indicate

## that large, open chromosome morphology relies on lamina

attachment during early embryogenesis.

## Finally, we also observed effects of cec-4 on chromosome

## compartmentalization. ChrV cec-4 cluster 2 (27% of the popula-

## tion) displayed the strongest conventional compartmentalization

of any wild-type or mutant cluster ( Figures 7 E and 7F). Thus,

## – 105

## lamina attachment was not required to generate compartments

## per se. However, compartment boundaries in cec-4 were not

## identical to wild type ( Figure 7 E). Loss of cec-4 also resulted in

## increased disorganization on both autosomes, where neigh-

## boring TADs no longer correlated with each other (chrV cec-4

## Figure 6. Single-Chromosome Analysis Re-

## veals Subpopulations with Unique Folding

## Patterns

## (A) Power-law scaling of spatial distance to

## genomic distance for each cluster (blue, best ﬁt

## curves of the raw data). s = scaling exponent of

## spatial distance, a = step size. Values in brackets

## are 95% conﬁdence intervals of the ﬁt. Dotted line

## represents the fractal globule model prediction

with s = 1/3.

## (B) Radial-normalized mean distance (RND) to

## nuclear boundary for each TAD in individual

## traces (see STAR Methods ). Red dotted line in-

## dicates RND = 0.15 (lamina contact). Error bars

represent ±SEM.

## cluster 1 and chrI cec-4 clusters 1–2; Fig-

## ures 7E and S7D). Collectively, these data

## indicate that CEC-4 exerts an extensive

## inﬂuence on structural diversity and the

## positioning and strength of compartment

boundaries.

## DISCUSSION

## This study makes four contributions to-

## ward understanding chromosome archi-

## tecture. First, we developed methods to

## trace entire chromosomes and deﬁne

## higher-order architecture in intact ani-

## mals. Second, we introduced single-

## chromosome clustering to identify

## genomic regions with high and low

## variance. This approach enabled us to

## assess heterogeneity and to classify indi-

## vidual chromosomes into subpopula-

## tions, which will be broadly useful for

## analyzing conformational diversity from

chromosome tracing or single-cell Hi-C.

## Third, we deﬁned the unique features of

## early embryonic chromosomes. These

## include prevalent compartment-level di-

## versity with variable boundaries and

## separated, unconventional B com-

## partments to generate a barbell conﬁgu-

## ration. Fourth, we uncovered a role for

## the lamina to stretch chromosomes in

## early embryos. Stretching prevented in-

## teractions between A-B and B-B com-

## partments, overriding B compartment

self-association.

## To assess chromosome structure in

## situ at high throughput, chromosome

## tracing is rapidly emerging as a powerful technique. Recent

## studies using broadly similar FISH methods have elegantly re-

## vealed and studied the origins of domain-level structures ( Bintu

## et al., 2018; Boettiger et al., 2016; Cardozo Gizzi et al., 2019; Ma-

## teo et al., 2019; Nir et al., 2018 ) and whole-territory volumes

## 106 –

## Figure 7. Lamina Association Is Required for Open Morphology

(A) t-SNE plot comparing chrV WT (blue) and cec-4 (red) traces (left). UMAP plot of chrV cec-4 clusters (right). (B) Radii of gyration of WT chromosome clusters (as in Figure S5C for direct comparison) and cec-4 clusters, indicating subpopulations of cec-4 chromosomes are consistently more compact than WT. Data presented by raincloud plot, as in Figure 3. (C) Distance matrices of cec-4 clusters 0–2. (D) Difference matrices between each cec-4 cluster and the WT population average (red, compaction; blue, separation). (E) Normalized distance matrices for each cluster as observed/expected values. Compartment calls are presented as in Figure 2. Only cluster 2 displays con- ventional compartmentalization. (F) Each TAD from the cluster distance matrices plotted in 2D principal-component space. TADs of the same compartment are labeled by shape ( B, ,, x). See also Figure S7.

## – 107

## (Fields et al., 2019 ). Chromosome tracing, ﬁrst detailed in Wang

## et al. (2016) , enables single-cell analysis and direct observation

## of chromosome conformations, thereby complementing Hi-C

## methods. In this work, we adapt whole-chromosome tracing to

## an animal model to study the emergence of compartment struc-

## ture during development. Our study differs from others in both

## genomic scale and resolution and the application of single-chro-

mosome clustering.

## A Barbell-Shaped Chromosome in Early Embryos

## Compartment-level structure is an important and understudied

## area of chromosome biology. We examined compartment for-

## mation as embryos transitioned from the earliest stages through

## gastrulation. In the early embryo, chrV resembled a barbell, with

## separated nascent B compartments and an extended A

## compartment. 53% of chrV traces and 80% of chrI traces re-

## ﬂected the arms-apart organization, indicating this was the

## most prevalent in early embryogenesis. This morphology likely

## depends on the contribution of the extended nature of the A

## compartment to physically separate the ﬂanking B compart-

## ments and tethering to the lamina to keep the chromosome

distended. Chromosome arms consolidated at the onset of gastrulation.

## One key difference between the stages is the change in cell-cy-

## cle timing. The early embryonic cell cycle is extremely fast in

## C. elegans (<60 min) and progressively slows during develop-

ment, beginning at gastrulation ( Kipreos and van den Heuvel,

## 2019). It is possible that similar compartments need sufﬁcient

time during interphase to ﬁnd each other and cluster in space.

## A second difference between early and gastrula embryos is the

## state of heterochromatin. Previous studies have implicated his-

tone modiﬁcations for differential folding and compaction,

## particularly the Polycomb complex, which mediates facultative

heterochromatin ( Boettiger et al., 2016; Eskeland et al., 2010;

## Sexton et al., 2012 ). Polycomb and other silencing machinery

## may promote phase separation via homotypic chromatin attrac-

## tion and/or the association of inactive regions to the lamina ( Lar-

son et al., 2017; Nuebler et al., 2018; van Steensel and Belmont,

## 2017; Strom et al., 2017 ). Polycomb modiﬁcations are inherited

## from the parental generation and present on the arm regions of

## C. elegans chromosomes at the earliest stages of embryogen-

esis ( Celniker et al., 2009; Gaydos et al., 2014; Liu et al., 2011;

## Mutlu et al., 2018 ), which may explain the segregation of A

## from B compartments and B-B proximity in some clusters. How-

## ever, early C. elegans embryos lack mature constitutive hetero-

chromatin, which appears during gastrulation ( Mutlu et al.,

## 2018, 2019 ). Since heterochromatin is thought to have strong

## self-association properties ( Falk et al., 2019 ), less constitutive

## heterochromatin may weaken B compartment self-association

in early embryos.

## Increasing the dimensionality of compartment analysis al-

## lowed for the discovery of unconventional compartments. It is

## possible that similar compartments in other animals were previ-

ously overlooked by standard eigenvector decomposition,

## which can be dominated by long-range interactions, and fail to

## reﬂect more local genome organization. The absence of conven-

## tional compartments has been observed at particular develop-

ment stages, including in mouse oocytes ( Flyamer et al., 2017 ),

## zebraﬁsh embryos during ZGA ( Kaaij et al., 2018 ), and

## Drosophila embryos prior to ZGA ( Hug et al., 2017 ). We ﬁnd in

## C. elegans embryos that conventional compartments arise

post-ZGA and at the onset of gastrulation. In other organisms,

## the underlying cause of the loss of conventional compartmental-

## ization has not been determined. Our data suggest that an

## absence of long-range interactions between locally similar re-

## gions may underlie the lack of detectable compartments, similar

## to the population average C. elegans chrV. Additionally, chromo-

## somes could also contain a heterogeneous mixture of compart-

## ment-level structures, as observed in this study, which would be

## undetectable by population studies and standard single-dimen-

sion compartment assignment methods.

## Chromosome Stretching by the Nuclear Lamina

## Recent Hi-C studies have suggested that the lamina compacts

## chromatin in B compartments, with variable effects on the A

## compartment in cultured cells ( Ulianov et al., 2019; Zheng

## et al., 2018). In contrast, our data show that the lamina is required

## to stretch the entire chromosome and affects all inter-TAD rela-

## tionships. Regions that were the most distended in our wild-type

## clusters were closest to the lamina and vice versa. We envision

## three possible explanations for the different results between

## our work and other studies. First, the cell populations differed

## between the studies. Prior studies used cultured cells

## (Drosophila S2 cells and mouse embryonic stem cells [ESCs])

## while ours used intact embryos, and it is unknown whether chro-

mosomes behave similarly in these different biological contexts.

## Early embryonic chromosome organizations differ from those in

## more differentiated cells ( Flyamer et al., 2017; Kaaij et al., 2018

## )

## (this work). In support of different organization during develop-

## ment, disruption of lamina attachment by cec-4 mutations led

## to decompaction of the X chromosomes in differentiated, larval

C. elegans (Snyder et al., 2016 ).

## Second, lamina dissociation by cec-4 mutation differs from

complete lamin inactivation. Loss of cec-4 is relatively gentle,

## as it does not disrupt histone modiﬁcations associated with het-

## erochromatin ( Gonzalez-Sandoval et al., 2015 ) (S. Gasser, per-

sonal communication). Inactivation of lamin, on the other hand,

## disrupts heterochromatin and gene silencing, which may have

## secondary structural effects ( Ulianov et al., 2019; Zheng

et al., 2018 ). Third, different methods were used to deduce compaction. FISH allows direct measurements of distance between loci,

## whereas Hi-C infers compaction based on the frequency of liga-

## tion between loci. Lower contact frequency implies less compact

## chromatin, but comparisons of data from Hi-C and FISH indicate

that these methods do not always agree ( Giorgetti and Heard,

## 2016; Hakim et al., 2011; Williamson et al., 2014 ). Changes in

## protein binding or biophysical properties may alter the frequency

## of ligation between two points independent of changes in

## compaction. In support of this idea, FISH analysis after lamina

## disruption in cultured mESCs failed to reveal whole-chromo-

## some decondensation that had been predicted by Hi-C in the

## same samples ( Zheng et al., 2018 ). Taken together, these ﬁnd-

## ings imply that the extent and qualitative effects of lamina

## inﬂuence on chromosome organization is highly dependent on

biological and methodological context.

## 108 –

## Another important consideration is that different chromo-

## somes may be affected differently by lamina association. We

## identiﬁed varied degrees of cec-4 dependence between chrV

## and chrI by tracing. chrV is the largest chromosome in the

## genome (/C2421 Mb), and its size possibly contributes to the large

degree of change seen once it is released from the lamina.

## Consistent with this idea, chrI is /C2415 Mb, and showed less se-

## vere changes in structure. The genetic makeup of chrV and

## chrI also differ. chrI is over-enriched, while chrV is under-en-

## riched, for genes with lethal phenotypes along its length (Kamath

## et al., 2003 ). chrV bears the only gene that signiﬁcantly changes

## expression in cec-4 embryos ( Gonzalez-Sandoval et al., 2015 )

## and whose global gene expression increases in cec-4 mutant

## larvae (Snyder et al., 2016). Collectively, these observations indi-

## cate that heterogeneity of chromosome size or sequence may

contribute toward the lamina’s inﬂuence.

## Implications for Diverse Higher-Order Conformations

## Unsupervised clustering enabled the discovery of conforma-

## tional details that were otherwise masked by population aver-

## ages. Compartment structure was highly variable; most confor-

mations shared certain elements with the population average,

## but none were identical. These conformations could not have

## been deduced from previous bulk Hi-C or chromatin immuno-

## precipitation sequencing (ChIP-seq) data, which rarely offer sin-

## gle-cell information. Together with other recent studies on the

variability of TAD structure ( Bintu et al., 2018; Flyamer et al., 2017; Nagano et al., 2017; Stevens et al., 2017; de Wit, 2019 ),

## our ﬁndings highlight the need to assess conformational hetero-

## geneity in cell populations through single-cell analysis to make

## informed conclusions regarding the presence or absence of

chromosome structures.

## Clustering enabled us to parse multiple modes of polymer

## packaging. The fractal globule model resembled the packaging

## of roughly half of the higher-order chrV conformations and

## 14% of chrI. The other clusters and the population average

## had much smaller scaling exponents, similar to chromosomes

## in human IMR90 cells ( Wang et al., 2016 ). This result provides

## validation for the fractal globule model for large genomic length

## scales in vivo but also shows that the model does not apply to all

## endogenous conformations in interphase nuclei. Simulations

have shown that fractal globule polymers retain open topology,

## are unknotted, and are able to rapidly unfold under conditions

## such as gene activation ( Mirny, 2011 ). We therefore speculate

## that chrV clusters a and b and chrI cluster 4 may also be more

rapidly responsive than other conformations.

## Chromosome traces belonging to different clusters some-

## times overlapped in t-SNE/UMAP space, and it is tempting to

## speculate that these represent dynamic transitions between

## conformations. Possible transitions were most visible from

## chrV a-g-b and chrI 2-3-4 (Figures 5A and S6B). This would imply

## that higher-order chromosome structures of interphase nuclei

## exist in a continuum rather than completely discrete states. Alter-

## natively, the clusters could reﬂect variable structures after cell di-

## vision, as previous studies have shown that lamina attachment

varies between mother and daughter cells ( Kind et al., 2013 ). As different sections of a chromosome attach to the lamina,

## they may also engender different morphologies. The picture

## that emerges is of a dynamic system where lamina attachment

and higher-order conformations intimately intertwine.

## STAR+METHODS

## Detailed methods are provided in the online version of this paper

and include the following:


## SUPPLEMENTAL INFORMATION

Supplemental Information can be found online at https://doi.org/10.1016/j. molcel.2020.02.006.

## ACKNOWLEDGMENTS

## We are grateful to E. Levine and all Mango and Zhuang lab members for

insightful discussions. We thank R. Losick and A. Schier for comments on the manuscript and the Biozentrum Imaging Core Facility (IMCF) for technical assistance. Strains were provided by the CGC (NIH grant P40 OD010440). M.E.R.S. is supported by a postdoctoral fellowship from the CIHR. Funding to S.E.M. from the NIH (grant R37GM056264), Harvard University, and the Bio- zentrum of the University of Basel. X.Z. received funding from the NIH (grant R35GM122487) and HHMI. S.W. is supported by NIH Director’s New Innovator Award 1DP2GM137414.

## AUTHOR CONTRIBUTIONS

A.N.S. and S.E.M. conceptualized the study. A.N.S. performed all multiplexed FISH experiments and analysis, with analysis support from S.W. S.W. and J.-H.S. provided advice on probe design. A.N.S. and M.E.R.S. performed sin- gle-chromosome clustering and analysis. A.N.S. and S.E.M. developed the hy- potheses and wrote the manuscript, with input from S.W., M.E.R.S., and X.Z.

## DECLARATION OF INTERESTS

The authors declare no competing interests.

## Received: May 19, 2019

## Revised: November 20, 2019

## Accepted: February 4, 2020

## Published: February 26, 2020


## STAR+METHODS

## KEY RESOURCES TABLE


## Deposited Data

Raw imaging data from Figures 1 and S3 Mendeley Data https://doi.org/10.17632/5tzxfssddm.1

## C. elegans reference genome (UCSC version

## ce10/ WormBase Release WS220)

## WormBase ftp://ftp.wormbase.org/pub/wormbase/

## releases/WS220/species/c_elegans/

Hi-C dataset, wild-type late/mixed stage embryos ( Crane et al., 2015 ) NCBI GSE63717

## LEM-2 ChIP datasets, wild-type and cec-4

## embryos

## (Gonzalez-Sandoval et al., 2015 ) NCBI GSE74133

## Experimental Models: Organisms/Strains

C. elegans Bristol strain N2 (wild-type) Caenorhabditis Genetics Center WB strain: N2

## C. elegans cec-4 strain RB2301

## (F32E10.2(ok3124))

## Caenorhabditis Genetics Center WB strain: RB2301; WBVar00094202

## Oligonucleotides

## Sequences for probe ampliﬁcation, see Data S1 This paper S1

Readout (secondary probe) sequences,

## see Data S1

## This paper S1

## Primary probe sequences for chrV, see Data S2 This paper S2

Primary probe sequences for chrV left arm,

## see Data S4

## This paper S4

Primary probe sequences for chrV center,

## see Data S5

## This paper S5

Primary probe sequences for chrV right arm,

## see Data S6

## This paper S6

## Primary probe sequences for chrI, see Data S3 This paper S3

## Software and Algorithms

## MATLAB R2016b, R2019b MathWorks https://www.mathworks.com/

OligoArray 2.1 ( Rouillard et al., 2003 ) http://berry.engin.umich.edu/

## NCBI-BLAST 2.2.26 NCBI https://ftp.ncbi.nlm.nih.gov/blast/

## executables/legacy.NOTSUPPORTED/

## NCBI BLAST+ 2.7.1 NCBI https://ftp.ncbi.nlm.nih.gov/blast/

## executables/blast+/

## OligoArrayAux The UNAFold Web Server http://unafold.rna.albany.edu/?q=

## DINAMelt/OligoArrayAux

## (Continued on next page )

## LEAD CONTACT AND MATERIALS AVAILABILITY

Further information and requests for reagents may be directed to and will be fulﬁlled by the Lead Contact, Susan E. Mango ( susan. mango@unibas.ch). There are restrictions to the availability of probe library stock due to the lack of an external centralized repository for its distribution and our need to maintain the stock. We are glad to share libraries with reasonable compensation by requestor for its processing and shipping.

## EXPERIMENTAL MODEL AND SUBJECT DETAILS

C. elegans strains were cultured as in (Brenner, 1974), at 20C. Bristol strain N2 was used as wild-type. The cec-4 mutant strain used was RB2301 (F32E10.2(ok3124))( Gonzalez-Sandoval et al., 2015 ). Data were gathered from embryos 2-40-cells in age.

## METHODS DETAILS

## General description of chromosome tracing method

We designed FISH probes to C. elegans chromosomes to map inter-TAD distances on entire autosome lengths, and to map ﬁner- scale structure on sections of chrV. In both cases, we use a dual-probe scheme: labeled primary probes to coat the genome in spe- ciﬁc regions (e.g., to deﬁne chromosome territories), and labeled secondary probes to detect speciﬁc sub-groups of those primary probes in sequential imaging rounds. Each round of imaging is separated by a photo-bleaching step to quench the signal of the pre- vious round. In each tracing experiment, the primary probes share the same ﬂuorophore label, so their total signal marks the total volume of the chromosome (or chromosome section). Within this volume, individual TAD/regions are resolved from one another using unique secondary probes, which are hybridized and imaged in sequential rounds on the same sample.

## Probe design and synthesis

## Whole-chromosome tracing probes

Primary hybridization probes for whole chromosome DNA FISH targeted one 100kb region per TAD, as described in detail below. Primary probe sequences consisted of 100nt-long oligonucleotides containing 4 sections: a 20nt 5

## 0 PCR-priming sequence, a

30nt genome homologous sequence, a 30nt readout sequence (to bind to its corresponding secondary probe), and a 20nt 3 0 PCR-priming sequence. This design is based on the whole-chromosome tracing in human cells from ( Wang et al., 2016 ). We manually set 100kb-long target genomic regions internal to 22 of 24 TADs in chromosome V that were originally identiﬁed in (Crane et al., 2015), omitting the two smallest TADs. For chromosome I, we used 100kb-long target regions corresponding to 14 of the 15 TADs, omitting the smallest TAD. The genomic coordinates for the target regions can be found in Data S1. Oligo pools were gener- ated to target the 100kb regions at a density of 10probes/kb. For each of the 100kb regions (each TAD), we extracted the DNA sequence from the C. elegans genome assembly (ce10) and split each 100kb region into 1kb fragments (2200 fragments total) for probe design. The 30nt genome homologous section for each probe was generated by OligoArray2.1 ( Rouillard et al., 2003 ) (which uses NCBI-BLAST 2.2.26 and OligoArrayAux secondary structure predictor) on the Harvard FAS Odyssey high performance computing cluster. The parameters used were: melting temperature 60-100 C, no cross-hybridization or predicted secondary struc- ture with a melting temperature greater than 70 C, GC content 30%–90%, no stretches of 7 or more identical nucleotides. Next, the 30nt sequences were further checked for speciﬁcity by NCBI BLAST+ 2.7.1, and unique sequences were then fused to the priming and readout sequences, with each of the 100kb-long target regions using a unique readout sequence. The library of 100nt-long probes was synthesized by CustomArray, Inc (Bothell, WA). The sequences for these probes are provided in Data S2 and S3. The sequences for PCR-priming and readout sequences are provided in Data S1.

## Sub-TAD scale tracing probes

Primary probes targeting consecutive 100kb genomic regions spanning sections of the chrV left arm, center (A compartment), and right arm were designed using a method similar to the whole-chromosome tracing probes, unless otherwise noted. The genomic lo- cations for these probes are provided in Data S1. The sequences for these probes are provided in Data S4, S5, and S6. We designed probes for 39 regions in the left arm (4.2Mb total), 40 regions in the center (4Mb total), and 13 regions in the right arm (1.3Mb total) to increase speciﬁcity (longer homology region), resolution (consecutive 100kb regions without gaps), and signal intensity (dual readout regions) compared to the whole-chromosome tracing. In the left arm, regions 15-18 were omitted from tracing because they con- tained repetitive sequences, and were not uniquely probe-able. These probes consisted of 142nt-long sequences containing 5 sec-

## tions: a 20nt 5

0 PCR-priming sequence, a 30nt readout sequence, a 42nt genome homologous sequence, a 30nt readout sequence

## Continued

## REAGENT or RESOURCE SOURCE IDENTIFIER

## Seurat 2.3 ( Butler et al., 2018 ) https://satijalab.org/seurat/

Raincloud-shiny ( Allen et al., 2019 ) https://gabrifc.shinyapps.io/raincloudplots/

(identical to the ﬁrst readout sequence), and a 20nt 30 PCR-priming sequence. The OligoArray2.1 parameters used were: melting tem- perature 78-100C, no cross-hybridization or predicted secondary structure with a melting temperature greater than 76 C, GC con- tent 30%–90%, no stretches of 7 or more identical nucleotides.

## Probe ampliﬁcation

The oligo libraries were ampliﬁed and labeled with ﬂuorophores in limited cycle PCR (Phusion Hot Start Master Mix, Life Technolo- gies), high yield in vitro transcription (HiScribe T7 Quick High Yield RNA Synthesis Kit, NEB), and cDNA synthesis reactions (Maxima H Minus Reverse Transcriptase, Fisher Scientiﬁc), as previously described without modiﬁcation ( Wang et al., 2016 ). Probes were pu- riﬁed using: the DNA Clean & Concentrator kit with Spin IC columns after PCR, and Spin V columns using Oligo Binding Buffer after cDNA synthesis (all reagents from Zymo). Primary probes for whole-chrV, chrI tracing, and chrV left arm sub-TAD tracing were 5 0 labeled with ATTO 565 (IDT). Primary probes for the center and right arm sub-TADs were 5 0 labeled with Alexa Fluor 647 (IDT).

## Embryo sample preparation and primary probe in situ hybridization

C. elegans embryos were hand dissected from young gravid adults grown at 20C and adhered to poly-L-lysine-coated 40mm round coverslips. Embryos were ﬁxed in 1% paraformaldehyde/ 0.05% Triton X-100(Sigma Aldrich)/ 1XPBS (Life Technologies) for 5 minutes at room temperature, permeabilized by freeze-cracking the eggshell ( Kiefer et al., 2007 ) and submerged in ice-cold methanol for 5 minutes. At room temperature, coverslips were washed once in 1X PBS for 5 minutes, and three times in 1X PBS/0.5%Triton X-100 for 15 minutes each. Samples were then treated with 0.05mg/ml RNase A (ThermoFisher) in 2X SSC (Life Technologies) at 37C for 30 minutes. Embryos were blocked in hybridization buffer (10% dextran sulfate (Fisher Scientiﬁc)/ 0.1% Tween-20 (Sigma Aldrich)/ 2X SSC/ 50% formamide (OmniPur)) for one hour. Primary probes were diluted to /C241mM in hybridization buffer, applied to the embryos on the round coverslip, and the coverslip was inverted onto a glass slide. To allow the probes to intercalate genomic

## DNA, the slides were placed on an 80C heat block in a humid chamber for 10 minutes. The samples were then allowed to hybridize for at least 16 hours in a humid chamber. For the whole-chromosome tracing probes, steps from blocking onward were performed at 37C, while for the sub-chromosome ﬁne tracing probes (longer homology) these steps were performed at 47 C. After hybridization, the coverslips were dislodged from the glass slide and washed in 2XSSC/50% formamide for 30 minutes, followed by two washes each in 2XSSC and 0.5XSSC, each for 30 minutes. Washes were performed using pre-warmed buffers. Samples were either used

## immediately for imaging, or stored at 4

C. Prior to imaging, 0.1 mm TetraSpeck beads (ThermoFisher) in 2XSSC were adhered to the coverslip to correct for sample drift during imaging rounds, and nuclei were stained with SYTOX Green nucleic acids stain or DAPI (ThermoFisher) according to the manufacturer’s instructions.

## Multiplexed FISH protocol

Experiments were performed at Harvard University or the University of Basel using an automated protocol with an epiﬂuorescence microscope coupled to a custom microﬂuidics system at room temperature, as previously described (Wang et al., 2016) unless other- wise stated. Embryos adhered to the coverslip were selected as ﬁelds of view (FOV) by strong primary probe signal. For each FOV, the ﬁrst round of imaging consisted of capturing the signal of the primary probe (561nm or 647nm illumination), nuclear stain (488nm), and ﬁducial beads (488nm/561nm/647nm) in 200nm z-steps for a total range of 12-30 mm. The beads on the surface of the coverslip were clearly distinguishable by z-position from all other ﬂuorescent targets within the embryo nuclei. The primary probe signal was then photobleached to undetectable levels. Secondary hybridizations (using probes complementary to the readout sequences of the primary probes) were performed for 30 minutes in 2XSSC/25% ethylene carbonate (Sigma Aldrich) at 8nM. The samples were then washed for 3 minutes in 2XSSC/25% ethylene carbonate, then 2.5 minutes in 2XSSC. The next round of imaging consisted of capturing the secondary probe signals (561nm or 647nm) and ﬁducial beads (488nm) before photobleaching of the secondary probe signals. Different secondary probes used in the same round are distinguished using different ﬂuorophores. The secondary hybridiza- tions, imaging, and bleaching steps were then repeated sequentially for all the remaining genomic segments to be imaged, for all ﬁelds of view on the coverslip.

## Data analysis

## Foci ﬁtting and assignment

All foci detected in DNA FISH were ﬁt to 3D Gaussian functions and their centroid positions were calculated, as previously described without modiﬁcation (Wang et al., 2016 ). Each focus was assigned a TAD or region identiﬁcation number based on which hybridiza- tion round it appeared in and which ﬂuorophore it bore. The 3D positions of each focus were corrected for sample drift between hy- bridization rounds by calculating the centroid 3D movements of the ﬁducial beads between hybridization rounds and subtracting these values. We used 3D Gaussian ﬁtting of the 100nm ﬁducials in each ﬁeld of view to obtain sub-pixel super resolution in drift correction. The average localization precision of our method was calculated to be 50nm ( Wang et al., 2016 ).

## Volumetric image segmentation and chromosome tracing

Fiducial bead ﬂuorescent signal was disregarded by excluding the initial z slices from the downstream analysis. For each embryo, nuclei were identiﬁed using the general nuclear stain as a marker, and territories were identiﬁed using the primary probe signal as a marker. These volumes were determined using marker-controlled watershed segmentation in MATLAB vR2016b ( https://ch. mathworks.com/help/images/marker-controlled-watershed-segmentation.html), optimized for each embryo. We discarded clearly mitotic nuclei from further analysis by general DNA morphology. Embryonic cells are diploid and replicating, and we detected 2-4 foci per TAD/region per nucleus as expected. For any particular TAD/region, there may be more than one focus per contiguous pri- mary probe signal if replicated (< 5% of the sample). Within each territory volume (deﬁned by primary probe signal), we connected the detected foci to each other by closest distance in ascending order to create the chromosome trace (i.e., TAD1 connected to the closest TAD2 focus, TAD2 connected to the closest TAD3 focus). We eliminated any volumes that were too ambiguous to trace from further analysis (< < 5% of our samples). Each TAD/region is not always detected in each territory (see Figures S1 and S3 for quantitation). If no foci were present in a particular hybridization round inside the territory volume, that region was skipped and the trace was connected to the next TAD/region in the sequence. The median length of traces was six foci for wild-type whole- chr tracing probes, therefore we increased the number of experiments to reach enough sampling of all TADs/regions to build complete mean pairwise distance matrices. We note that we obtained the same distance matrix values for data using R 10 foci per chromosome as for data using all measurements. For all pairwise measurements, we achieved a median SEM of 0.05 mm, and a maximum SEM of 0.25 mm, well below the mean distance of any pairwise measurement. The number of each pairwise mea- surement was 240 for chrI and 194 for chrV on average, however pairs with chrV TAD11 were more difﬁcult to detect compared to all other probed regions for unknown reasons. We calculated the number of chromosome copies present in the identiﬁed territories by counting the number of foci per TAD/region in each territory, and found that 80% of territories contained a single copy, 17% con- tained two copies (ie replicated or adjacent alleles), and less than 3% contained three or four (ie replicated and adjacent alleles). Therefore, the majority of the data presented originate from chromosomes that are well-separated in space ( C. elegans chromo- somes do not pair at interphase). Almost identical results were obtained considering only those volumes with a single copy (80%). In each chromosome trace, the distances between all the foci were measured, and then used to create the mean spatial dis- tance matrices. The number of individual chromosomes proﬁled in each dataset and genotype are shown in the corresponding mean pairwise distance ﬁgures. Random down-sampling of the data was done using the MATLAB datasample function.

## Normalization of distances by power-law function ﬁt

## As in ( Wang et al., 2016 ), data was ﬁt to

## y = a /C3x

## s

where x = genomic distance, y = mean spatial distance, a = step size, and s = scaling exponent. The power law ﬁt represents the expected spatial distance of end-to-end measurements versus genomic distance, taking into account the polymer nature of the chro- mosome. The deviation of a particular measurement to the ﬁt line is its normalized (observed/expected) distance. We note that chrV TAD17 contains a high amount of repetitive sequences including the 5S rRNA gene cluster. Since repetitive se- quences are difﬁcult to map to the genome in general, it is possible that this region is underestimated in size in current genome an- notations of wild-type C. elegans, so there is some uncertainty associated with its normalized distance. A sister wild-type strain was recently extensively re-sequenced using long reads and showed a larger genomic size in this region ( Yoshimura et al., 2019 ). The step size is the expected end-to-end distance of each /C241Mb of chromatin ﬁber, and is a general readout of the level of compaction of chromatin folding. The step size is conceptually similar to persistence length ( Mirny, 2011), but for much larger-scale structure. The scaling exponent describes how the polymer is packed in space. A random walk polymer without spatial conﬁnement has a scaling exponent of 1/2. The fractal globule polymer model, a crumpled and unknotted model, predicts a scaling exponent of 1/3 (Mirny, 2011). Scaling exponents less than 1/3 describe more intermixed polymer folding schemes.

## Comparison with Hi-C

The Hi-C deﬁned(Crane et al., 2015) chrV compartments are: TADs 1-7 (B compartment), TADs 8-17 (A compartment), and TADs 18- 22 (B compartment). Contact frequency measurements (ICE-corrected) from late/mixed-stage wild-type (N2) C. elegans embryos were downloaded from NCBI GSE63717. We used the 50kb binned Hi-C genome-wide matrix as the data source, and extracted the contact frequencies between each of the 100kb regions covered by the DNA FISH probes. We then calculated the Pearson cor- relation between the mean pairwise distances and the inverse contact frequencies.

## Lamina-associated domains

Lamina-associated domains are deﬁned from ChIP-seq of the lamina protein LEM-2 ( Gonzalez-Sandoval et al., 2015; Ikegami et al., 2010). chrV LADs are enriched in: TADs 1-7, TAD 10, and TADs 16-22. chrI LADs are enriched in: TADs1-3 and TADs10-14. LEM-2 ChIP-seq data were downloaded from NCBI GSE74133, z-scores were calculated (IP-input) for each genotype (wild-type and cec-4), and plotted against genomic location.

## Compartment calling

TAD groups were identiﬁed from the spatial positions of individual TADs as ﬁrst described in ( Wang et al., 2016). First, the observed/ expected values were calculated for each TAD pair in the mean pairwise distance matrix through power-law scaling. This creates the normalized distance matrix. Standard compartment assignment via eigenvector decomposition uses the ﬁrst principal component (PC1) to ﬁnd groups of similar TADs from the normalized distance matrix. PC1 can be used to assign TADs to a maximum of two different groups, where TADs with a positive PC1 share a group and TADs with a negative PC1 share a separate group. A clear plaid pattern on the normalized distance matrix is a known indicator of two compartments (conventional compartmentalization), and the sign of PC1 can be accurately used to call compartment identity. Toy datasets to test the structural origins of standard compartment assignment results were generated by changing the pairwise distances or contact frequencies between TADs1-7 (left arm) and TADs18-22 (right arm). These values were set to 1.4 mmi n Fig- ure S2 C to increase arm-arm proximity in early embryos, or set to 4 inverse contact frequency units in Figure S2 D to decrease arm-arm contact frequency in late stage embryos. Chromosomes without a plaid pattern and containing more than two distinct groups by normalized spatial distance matrix (uncon- ventional compartmentalization) did not use the sign of PC1 to call similar TADs. Instead, the spectralcluster function in MATLAB was used to unbiasedly deﬁne groups of similar TADs (unconventional compartments) using the normalized distance matrix as the input (i.e., each TAD’s pairwise distance pattern to all other TADs).

## Polarization of chromosome arm regions

In individual chromosome traces, the left and right arm regions were enclosed in convex hulls (using the MATLAB function convhull), and the polarization indexes were calculated as in ( Wang et al., 2016 ), using the following equation:

## Polarization Index =

## /C18/C18

## 1 /C0

## SharedVolume

## LeftVolume

## /C19

## /C3

## /C18

## 1 /C0 SharedVolume

## RightVolume

## /C19/C190:5

A polarization index equal to 1 occurs when the two arms of a chromosome trace have no shared volume. The centroid position of each arm was also calculated (mean in xyz of all the foci contained in the arm), and the distances between these centroids in each trace was measured.

## Distance to nuclear boundary

The distance of each TAD in a trace to the nuclear boundary was calculated as the distance to the closest edge of the nuclear marker in mm (determined by watershed segmentation) using the boundary function in MATLAB. This distance was then normalized to the radius of the detected nuclear volume in mm (radial-normalized distance (RND)), similar to recent work ( Ulianov et al., 2019 ). RND values of 0.15 have been previously shown to be in contact with the nuclear lamina ( Ulianov et al., 2019 ).

## Single chromosome clustering analysis

Spatial distance matrices for all individual chromosome traces were constructed, and the ﬁelds corresponding to unique pairwise measurements (upper triangle of the matrix) were vectorized. All the distance vectors were then concatenated into a single ﬁle where each trace was assigned an identiﬁcation number that could be tracked back to the original trace ﬁle with foci xyz coordinates. To identify clusters of individual chromosome traces with similar architecture, we adapted the single-cell transcriptomic clustering anal- ysis R toolkit Seurat version 2.3 (Butler et al., 2018). Each chromosome trace was treated as a single cell, with pairwise distance mea- surements used as features equivalent to gene expression levels. For whole chromosome V tracing of 22 TADs, this yielded 231 unique variables. Since not all traces encompassed all TADs due to the sample complexity of embryos, we replaced any missing values in traces with the non-zero averages for each pairwise comparison. ChrV TAD 11 pairs had higher technical variation than other pairs, so they were removed from inﬂuencing the clustering before standard Seurat normalization and scaling methods. The pairwise distance variables were then used to identity 20 principal components (PCs) which explain the majority of the variation be- tween traces. Seurat provides statistical tests to inform you how many principal components capture the majority of variance in the data – this told us that many more than 30 PCs were signiﬁcant. We used 20 principal components for the ﬁnal analysis, but similar results were obtained using as low as 8 or more than 20 PCs. Traces are then plotted in a graph structure to identity K-nearest neigh- bors based on similarity in Euclidean PC space. Finally, clusters were deﬁned using the Louvain algorithm using the FindClusters command. The Louvain algorithm, and Seurat, supports the use of a resolution parameter, which sets the ‘granularity’ of the clus- tering (the number of clusters in the dataset). Clustering using too low a resolution fails to identify the heterogeneity in the dataset. Clustering using too a high resolution can lead to ‘over-clustering’, where bona ﬁde clusters are split into multiple highly similar clus- ters. Optimal resolution was determined through trial and error (as in scRNA-seq analyses), using low to high resolution, until all clus- ters represented visually distinct structures. We performed Seurat clustering using 4 resolutions (0.6, 0.8, 1.0, 1.2) and analyzed the chromosome structures for all clusters for all resolutions. Resolution 1.0 was used for all datasets, and consistently outputted clus- ters with the most distinct structures, with minimal over-clustering (which can be corrected by merging two highly similar sub-pop- ulations). For example, resolution 0.8 failed to separate chrV b and g sub-populations, so it was too low. Resolution 1.2 on chrV data split both a and d into two highly similar sub-clusters each, so it was too high. t-distributed stochastic neighbor embedding ( t-SNE) and Uniform Manifold Approximation and Projection (UMAP) dimensionality reduction was used for visualization purposes in 2D and 3D only. t-SNE and UMAP are not used to deﬁne the clusters. Notably, the different chromosome clusters did not appear as the completely distinct clouds in UMAP or tSNE space, as is typical of distinct cell types in scRNA-seq data. We note that the chromo- some data inputs are more self-similar (same pairwise distance measurements in each trace, just different levels), compared to scRNA-seq data of mixed cell types each having divergent gene expression patterns. The differences within single chromosome data are therefore more analogous to variable gene expression patterns within a cell type rather than between cell types, and are not expected to generate completely separate clouds upon dimensionality reduction. As a control to test the robustness of the cluster analysis, we also repeated the clustering using fewer traces of a minimum length ( R10 foci for wild-type and R 6 foci for cec-4). This higher-threshold analysis yielded a very similar segregation of conformations compared to the total. The FindAllMarkers command in Seurat was used to identity pairwise comparisons that were signiﬁcantly enriched within trace clusters (markers). Variability in pair- wise distance measures was compared using the FindVariableGenes function in Seurat. This function calculates the dispersion in pairwise distances while controlling for the mean pairwise distance and produces a scaled dispersion metric for each TAD pair. The top (most variable) and bottom (least variable) pairs were highlighted.

## QUANTIFICATION AND STATISTICAL ANALYSIS

Statistical tests are described in the appropriate ﬁgure legends. Throughout the manuscript, ‘‘n’’ refers to the number of individual chromosomes analyzed.

## DATA AND CODE AVAILABILITY

All data is available in the main text or the supplementary materials. Original/source imaging data for Figures 1 and S3 are available through Mendeley Data ( https://doi.org/10.17632/5tzxfssddm.1). Code used in this study was modiﬁed from Zhuang lab protocols (Chen et al., 2015; Wang et al., 2016 ). The distribution of some derivative works is prohibited by the original license to the public, but these will be made available upon request for academic use as permitted.

