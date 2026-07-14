# Modern techniques for the analysis of chromatin and nuclear organization in C. elegans

Peter Askjaer, Sevinc Ercan and Peter Meister
1Andalusian Center for Developmental Biology (CABD), CSIC/JA/Universidad Pablo de Olavide, Seville, Spain; 2Department of Biology and the Center for Genomics and Systems Biology, New York University, New York, NY 10003; 3Institute of Cell Biology, University of Bern, Bern, Switzerland

In recent years, Caenorhabditis elegans has emerged as a new model to investigate the relationships between nuclear architecture, cellular differentiation, and organismal development. On one hand, C. elegans with its fixed lineage and transparent body is a great model organism to observe gene functions in vivo in specific cell types using microscopy. On the other hand, two different techniques have been applied in nematodes to identify binding sites for chromatin-associated proteins genome-wide: chromatin immunoprecipitation (ChIP), and Dam-mediated identification (DamID). We summarize here all three techniques together as they are complementary. We also highlight strengths and differences of the individual approaches.

## 1. Introduction

### 1.1. ChIP or DamID, clues for choice

The major difference between ChIP and DamID is that while ChIP captures DNA associated with a protein at the time of crosslinking, DamID also identifies the DNA that has been bound transiently by the protein. While ChIP is based on the immunoprecipitation of the target by a specific antibody, DamID uses direct modification of the DNA by methylating adenines located close to the binding site. Unlike DamID, ChIP can map epigenetic modifications across the genome. DamID has the advantage of being able to identify binding sites when chromatin complexes are not soluble, very dynamic, or in low abundance.

First, ChIP requires the availability of an antibody for the protein of interest whereas DamID does not rely on antibodies. Concerns about antibody specificity are therefore irrelevant for DamID. However, posttranslational modifications are not detectable by DamID, which is particularly relevant in studies on histone marks.

Second, while ChIP may need to be optimized for each protein, it is relatively straightforward, once a suitable DamID protocol has been established, to analyze several proteins in parallel without further optimization.

Third, ChIP physically purifies the DNA interacting with the target, whereas DamID is an enzymatic modification of DNA that gets erased when DNA is replicated. Hence, in early embryos with fast replicating cells, ChIP may be more suited to detect interactions at that developmental stage. Similarly DamID is not suitable to detect dynamic changes in chromatin association during the cell cycle. On the other hand, DamID may be more sensitive to detect transient interactions.

Fourth, DamID is an in vivo technique where methylation marks are deposited in living cells. On one hand, this avoids potential ChIP artifacts due to chemical crosslinking or other fixatives. On the other hand, DamID requires the introduction of foreign DNA encoding the Dam fusion protein and expression level and localization of the Dam fusion protein need special consideration.

In conclusion, depending on the particular protein of interest, either DamID or ChIP may be the more appropriate method for characterization of binding sites of a given protein. Both ChIP and DamID are potent methods for generating genome-wide information about association of proteins with chromatin. Comparative studies suggest that the two methods produce similar association profiles, which allow integration of both types of data sets.

### 1.2. Cell-type specificity of interactions

Both ChIP and DamID are limited by the fact that they use entire animals, hence a mixture of cell types or even developmental stages, as a starting material. This might improve in the future with cell-type specific DamID or nuclei purification, but current protocols have all been developed using entire animals. Making use of the invariant cell lineage of the nematode, adaptation of the lacO/lacI system to visualize binding of transcription factors to specific sequence or localization of genes with single-cell resolution complements ChIP and DamID techniques, exploring cell type specificity of locus localization and nuclear organization.

## 2. Chromatin immunoprecipitation in C. elegans

### 2.1. Introduction to ChIP

Chromatin immunoprecipitation is a technique that is used to study protein-DNA interactions. Although there are variations in ChIP techniques, the most popular ones rely on the reversible crosslinker formaldehyde. Briefly, a ChIP experiment is composed of the following steps: (1) worms are incubated with formaldehyde that crosslinks chromatin-associated proteins to each other and to DNA; (2) chromatin is sheared to shorter fragments and the protein of interest is immunoprecipitated along with bound DNA; and (3) bound DNA is identified and quantified.

### 2.2. Experimental planning for ChIP

ChIP measures DNA-protein interactions that are captured by formaldehyde crosslinking in a population of cells. Since formaldehyde crosslinks protein to protein and protein to DNA, ChIP measures both direct and indirect interactions with DNA. The success of a ChIP experiment for your protein of interest (the "target") depends on many factors. Most important are (1) the nature of the interaction with DNA, (2) abundance of the target, and (3) affinity and specificity of the antibody.

**Different types of ChIP targets.** Typically, proteins that bind directly to DNA, such as histones and transcription factors, are easier to ChIP, whereas proteins that indirectly bind to DNA and chromatin-modifying enzymes are more difficult to detect by ChIP. Transcription factors that bind to a short DNA sequence motif show a "focused" binding: ChIP enrichment is high at the binding site and declines sharply outside the sonication range (approximately 200-1000 bp). ChIP for histone modifications are generally successful if the antibody is specific and has high affinity to the target. Some histone modifications and variants, such as H3K4me3 and H2A.Z, exist in a few nucleosomes located at specific regions and show more focused binding compared to other modifications that associate with the genome "broadly," such as those associated with gene bodies like H3K36 methylation.

**Antibody selection and validation.** There are two common approaches to selecting an antibody for ChIP. The first is to use an antibody against the native protein, with the advantage of ChIPing the target in its wild-type context, but the disadvantage of difficulty obtaining specific antibodies or controlling for their specificity. Using two different antibodies to different epitopes in the same target, or analyzing different subunits of the same protein complex, helps mitigate specificity problems. Antibody specificity should be tested using assays such as western blot and immunofluorescence and comparing wild type to mutant or RNAi signal. Another approach for immunoprecipitation is to use an affinity tag, such as a GFP-3XFlag tag on a transgenic worm expressing the tagged target.

**Tissue or developmental-stage selection.** Most ChIP experiments have been performed with whole embryos or larva. If your target is found in a specific tissue, it is best to developmentally synchronize worms to enrich for that tissue. Tissue-specific ChIP is desirable, but not yet common.

**ChIP controls.** Choice of negative control differs according to the antibody. If an antibody recognizing the native protein is used, an ideal negative control is repeating the ChIP in a null mutant in which the target is not present. For essential proteins this is not possible, thus an unspecific antibody such as IgG is commonly used as a negative control. If a tagged target is used for ChIP, ChIP in an untagged strain is the best negative control. A minimum of three biological replicates is desirable; technical replicates are less important as they are often highly correlated with each other.

**ChIP quantification.** There are currently three methods for ChIP quantification: ChIP-qPCR, ChIP-chip and ChIP-seq. If the goal is to determine amount of binding at a specific locus (e.g., comparing wild type vs. mutant), ChIP-qPCR can be used. If the goal is to determine genome-wide binding sites, ChIP-chip or ChIP-seq are the methods of choice. In all three techniques ChIP enrichment is compared to Input DNA, therefore analysis of the Input DNA is necessary.

### 2.3. ChIP protocols

Approximately 100-200 microliters of embryos, and roughly 1-2 ml of larva (adults), give enough extract for a few ChIPs.

**Embryo collection:** Bleach gravid adults until few or no adult pieces are visible. Wash embryos three times with M9. Resuspend approximately 500 microliters embryos in 45 ml M9. Add formaldehyde to a final concentration of 2%. Incubate by rocking at room temperature for 30 minutes. Quench formaldehyde by adding glycine to a final 125 mM, and incubate 5 min. Centrifuge and wash, then store at -80C.

**Larva collection:** Clean up larva by settling and washing with excess M9. Wash with PBS plus protease inhibitors. Drip larva mix into liquid nitrogen to make frozen larva "popcorn." Chill and store, without letting the popcorn thaw before crosslinking.

**Extract preparation:** Resuspend embryos or ground larval powder in FA buffer with sarkosyl and protease/phosphatase inhibitors. Dounce on ice using a glass homogenizer, then sonicate (e.g., Bioruptor settings: 4C, 15 min on High, 30 sec on/30 sec off) to shear chromatin to a size between 200-1000 bp. Determine protein concentration by Bio-Rad assay, and check the extent of DNA shearing by agarose gel.

**Chromatin immunoprecipitation:** Thaw extract on ice. Take an aliquot as Input DNA. Add antibody (1-5 micrograms) to the rest of the sample and incubate rotating at 4C overnight. Add protein A/G beads and rotate at 4C for 2 h. Wash beads at room temperature through a series of increasingly stringent buffers (FA buffer, FA-1M NaCl, FA-500mM NaCl, TEL buffer, TE). Elute immunocomplexes by heating at 65C, reverse crosslinks overnight at 65C, then purify DNA using a PCR purification kit. We do not typically quantify ChIP DNA, because we found no correlation between amount of DNA and the ChIP signal/noise ratio.

## 3. DamID in C. elegans

### 3.1. Introduction to DamID

DamID was developed by Bas van Steensel and Steven Henikoff as an alternative to ChIP for mapping of protein interaction sites within DNA. DamID is based on the fusion between DNA adenine methyltransferase (Dam) from Escherichia coli and a protein of interest that either binds chromatin directly or indirectly as part of a protein complex. When the fusion protein is expressed in vivo, the Dam tag methylates adenines in the immediate vicinity of the binding sites of the chromatin-associated protein. Dam recognizes GATC motifs and creates a unique adenine methylation mark (GmATC) not normally found in the DNA of eukaryotes. Methylated sites are cut by a restriction enzyme, DpnI, that specifically recognizes GmATC; through a series of enzymatic reactions, methylated sites are amplified and identified by array or sequencing techniques.

Many chromatin-associated proteins, such as transcription factors, recognize short DNA sequences, whereas the nuclear lamina contacts domains of few to hundreds of kilobases. ChIP and DamID experiments typically provide resolution in the range of 0.5-2 kilobases. C. elegans has 269,049 GATC sequences per haploid genome, corresponding to an average density of one site for every 373 bp.

In C. elegans, DamID has been used to identify target genes for the transcription factor DAF-16, as well as to map chromatin anchored to the nuclear envelope.

### 3.2. Experimental planning for DamID

Because DamID is based on ectopic expression of Dam fused to a protein of interest, it is important to carefully consider which developmental stage and/or tissue type is most relevant. High expression of Dam causes extensive methylation of the adenines in the genome, which increases background signal and may have adverse effects on cell metabolism, so keeping expression to a minimum (e.g., via a weak or inducible promoter in non-inducing conditions) is necessary to obtain a high signal/noise ratio.

**DamID controls.** Accessibility of Dam to methylate its target GATC sequence depends on chromatin compactness and nucleosome positioning. "Dam only" controls are therefore included in DamID protocols and used as baseline subtraction for fusions between Dam and the protein(s) to be analyzed. DamID experiments should include at least three biological replicates (also for the "Dam only" control), with a high correlation coefficient expected between replicates.

**DamID evaluation.** Similarly to ChIP, DamID-amplified DNA fragments can be quantified by qPCR, DNA arrays, or direct sequencing. qPCR is mostly suitable when a limited number of DNA fragments are to be analyzed, while arrays and sequencing methods provide genome-wide information about binding sites.

### 3.3. DamID protocols

DamID strains are generated by inserting a gene of interest into a vector containing an inducible promoter with low basal activity fused to the Dam open reading frame, typically via MosSCI single-copy insertion to minimize variation in expression levels between strains. Validation of DamID fusion proteins is performed by immunofluorescence and western blot analysis, typically using a Myc epitope tag included as a linker between Dam and the protein of interest.

For purification and amplification of Dam-methylated DNA: genomic DNA is purified from embryos or adults, then digested with the restriction enzyme DpnI, which cuts specifically at methylated GmATC sites. For array-based identification, digested DNA is ligated to adaptors, then non-methylated GATC sites are digested away with DpnII, leaving only fragments flanked by two GmATC sites, which are then amplified by PCR and hybridized to whole-genome tiling arrays. For high-throughput sequencing, a modified linker is used and fragments are prepared for Illumina sequencing.

## 4. Methods for ChIP and DamID quantification

### 4.1. qPCR

ChIP or DamID followed by qPCR is a viable option when one knows or has a good guess as to where the protein binds. Real-time PCR is used to quantify the relative amount of ChIP DNA compared to input DNA at test and control loci. We recommend expressing ChIP enrichment as a percentage of the Input.

### 4.2. DNA microarrays

For identification and quantification of DNA fragments by array technology, samples from the Dam fusion strain and the "Dam only" control strain are processed in parallel and fluorescently labeled with different dyes, followed by co-hybridization on high-density arrays. Similarly for ChIP-chip, ChIP and input DNA are amplified and labeled by two different fluorescent dyes and co-hybridized to microarrays that encompass the whole genome. To avoid potential bias introduced by the two dyes, a dye-swap experiment should be performed with at least one of the biological replicates.

### 4.3. High-throughput sequencing

DamID and ChIP DNA can be directly sequenced by high-throughput sequencing. ChIP-seq provides higher resolution and greater dynamic range compared to ChIP-chip, and is currently cheaper since sequencing can be multiplexed. Transcription factors with more focused binding and fewer binding sites typically require fewer reads, while targets with broad patterns, such as histone modifications, require more reads. In our experience, 10-20 million mapped 50 bp reads are usually enough for a large range of targets in C. elegans.

### 4.4. Data analysis

Because data analysis depends heavily on several parameters, such as the type of protein being analyzed and the method of data generation (array or sequencing), it is not realistic to give detailed protocols on this aspect in general terms.

## 5. Live chromatin imaging

### 5.1. Introduction

The modENCODE consortium as well as the vast majority of published ChIP and DamID studies use either entire worms or developing embryos, which hinders cell-type specific nuclear organization studies. One way to overcome this limitation is to make use of the C. elegans fixed lineage to carry out imaging-based analysis. Such techniques are low throughput compared to microarray- or sequencing-based studies, and only a limited number of loci/sequences can be studied. Imaging and ChIP/DamID are therefore complementary techniques.

All techniques to tag a locus in vivo in its chromatin context rely on the recognition of a bacterial- or phage-binding site by its cognate repressor. In C. elegans, the only system used up to now is the lacO/lacI couple, which has been used to study questions ranging from chromatin compaction and cell plasticity to nuclear organization changes during development.

### 5.2. Experimental planning

Two major systems have been used to visualize sequences in vivo using lacI/lacO. In "cis tagging," a single transgenic array encodes fluorescently tagged lacI and carries lacO sites as well as the sequences of interest. In "trans tagging," two different transgenes are used: one provides expression of fluorescent lacI but does not contain lacO sites and remains microscopically invisible, while a second transgene carries lacO sites as well as the sequences of interest.

The Lac repressor from the E. coli lac operon is expressed as a fusion with a green or cyan fluorescent protein, targeted to the nucleus by a nuclear localization signal. Expression levels need to be kept low, as overexpression elevates background fluorescence, enhances non-specific binding, and can cause slow growth or sick animals.

Cis systems are obtained by microinjection and typically stay extrachromosomal, offering ease of creation but difficulty controlling array size and composition. Trans tagging avoids certain transcriptional cis effects observed in arrays and is easier to use, as strains can be injected and/or crossed. Single targeted genomic insertions of lacO arrays can be achieved using MosSCI, which allows insertion of different sequences next to the lacO array at the same genomic location, equalizing potential integration site and copy number effects.

### 5.3. LacI/lacO protocols

For simple extrachromosomal arrays, the single lacO site present in the plasmid is sufficient for formation of a visible spot due to high plasmid copy number. For complex arrays, additional lacO repeat fragments must be co-injected. Once lines expressing a fluorescent lacI and carrying lacO-tagged constructs have been obtained, animals are either fixed and stained or directly imaged live on an agarose pad.

**Preparing embryos for live imaging:** Gravid adults are dissected in M9 buffer to release embryos, which are transferred by mouth pipette to a thin agarose pad, grouped together with an eyelash tool, and covered with a coverslip sealed with Vaseline or a Vaseline/lanoline/paraffin mixture to minimize evaporation during imaging.

**Imaging:** If the fluorescence signal is bright and imaging doesn't need to be frequent, a classical epifluorescence microscope is sufficient. For most lacO constructs, confocal imaging is essential, since the observed structure can be sub-resolution for single-copy inserts. Spinning disk confocal microscopy minimizes excitation/photodamage compared to point-scanning confocal, making it well suited for repeated imaging of the same embryo over time. Typically, exposure time should not exceed 100 ms per optical slice given the dynamic nature of chromatin within the nucleus.

**Basic image analysis.** Chromatin compaction state can be quantified by classifying array shapes over time, or by calculating the ratio of array surface to projected nuclear surface. Radial nuclear localization -- the position of a tagged locus relative to the nuclear periphery -- can be determined using the "three zones" method: the nuclear cross-section is split into three concentric zones of equal area, and the position of the labeled spot is scored into one of these zones across many nuclei to determine whether a locus is enriched at the periphery (heterochromatic, transcriptionally silent regions) or in the nuclear interior.

## 6. Acknowledgements

We are indebted to Kohta Ikegami, Cristina Gonzalez-Aguilera, Bas van Steensel, Susan Gasser, and the Gasser and Meister laboratories for their contributions, comments, and discussions.

*Edited by Oliver Hobert. Last revised May 23, 2013, Published April 2, 2014. Cite as: Askjaer P., et al. Modern techniques for the analysis of chromatin and nuclear organization in C. elegans (April 2, 2014), WormBook, ed. The C. elegans Research Community, WormBook, doi/10.1895/wormbook.1.169.1, http://www.wormbook.org.

Copyright: (c) 2014 Peter Askjaer, Sevinc Ercan, Peter Meister. Open-access article distributed under the terms of the Creative Commons Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, provided the original author and source are credited.
