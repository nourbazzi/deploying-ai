## Protocol

## Multiplexed Sequential DNA FISH in

## Caenorhabditis elegans Embryos

This protocol describes a high-throughput and multiplexed DNA ﬂuorescence in situ hybridization method to trace chromosome conformation in Caenorhabditis elegans embryos. This approach generates single-cell and single-chromosome localization data that can be used to determine chromosome conformation and assess the heterogeneity of structures that exist in vivo. This strategy is ﬂexible through modiﬁcations to the probe design steps to interrogate chromosome structure at the desired genomic scale (small-scale loops to whole-chromosome organization). Ahilya N. Sawh,

## Susan E. Mango

## ahilya.sawh@unibas.ch

## (A.N.S.)

## susan.mango@unibas.ch

## (S.E.M.)

## HIGHLIGHTS

## An optimized FISH

## protocol to map

## chromosome

## conformation in

## C. elegans embryos

## Removes limitations

## on the maximum

## number of targets

## visualized in a single

## sample

## Customizable to

## interrogate

## conformation from

## the kb to Mb to

## whole-genome scale

## Unsupervised

## clustering of single

## chromosomes can

## deﬁne similar

## populations in vivo

## Sawh & Mango, STAR

## Protocols 1, 100107

## December 18, 2020 ª 2020

## https://doi.org/10.1016/

## j.xpro.2020.100107

## ll

## OPEN ACCESS

## Protocol

## Multiplexed Sequential DNA FISH in Caenorhabditis

## elegans Embryos

## Ahilya N. Sawh 1,2,* and Susan E. Mango 1,3,*

## 1Biozentrum, University of Basel, 4056 Basel-Stadt, Switzerland

## 2Technical Contact

## 3Lead Contact

*Correspondence: ahilya.sawh@unibas.ch (A.N.S.), susan.mango@unibas.ch (S.E.M.)

## https://doi.org/10.1016/j.xpro.2020.100107

## SUMMARY

This protocol describes a high-through put and multiplexed DNA ﬂuorescence in situ hybridization method to trace chromosome conformation in Caenorhabditis elegans embryos. This approach generates s ingle-cell and single-chromosome localization data that can be used to det ermine chromosome conformation and assess the heterogeneity of structures that exist in vivo . This strategy is ﬂexible through modiﬁcations to the probe design steps to interrogate chromosome structure at the desired genomic scale ( small-scale loops to whole-chromosome organization). For complete details on the use and execu tion of this protocol, please refer to Sawh et al. (2020).

## BEFORE YOU BEGIN

Choose the genomic resolution and scale of the des ired chromosome conformational analysis. The ideal resolution and scale are highly dependent on the biological question under investigation and the conﬁguration of your imaging system (see below). For example, if you would like to trace a whole chromosome at 1 Mb resolution (i.e., differentiate regions that are 1 Mb apart in genomic distance), design probes against 30–100 kb target regions along the entire length of the chromosome. See Figure 1 for example strategies on a 20 Mb chromosome. If you would like to visualize a total 5 Mb genomic stretch at 50 kb resolution, this will in volve tracing one hundred individual adjacent target regions of interest within the genomic stret ch. To achieve higher genomic and spatial resolu- tion, divide the total genomic stretch into a larg er number of individual targets. This strategy of probe design is based on early multiplexed error-robust ﬂuorescence in situ hybridization (MERFISH) and chromosome tracing methods in cultured cells ( Chen et al., 2015 ; Mofﬁtt and Zhuang, 2016 ; Wang et al., 2016 ).

## Design Sequential FISH Probes

## Timing: 2 days

1. Assemble the genomic coordinates of all the regions of interest (targets). 2. Extract the genomic sequence from the above coordinates for each target from the genome as- sembly. This can be done using bedtools getfasta (Quinlan and Hall, 2010 ) or similar tools (see below). 3. Design non-overlapping 30 nt (or 42 nt) long sequences homologous to the extracted genomic sequences for each target. A shorter sequence len g t h( i . e . ,3 0n t )w i l la l l o wy o ut od e s i g nal a r g e r number of individual probes per target for incr eased signal, while a longer sequence will have greater hybridization stringency.

## STAR Protocols 1, 100107, December 18, 2020 ª 2020

This is an open access article under the CC BY-NC-ND license ( http://creativecommons.org/licenses/by-nc-nd/4.0/). 1

## ll

## OPEN ACCESS

Use the following parameters: a. Density of at least 10 sequences/kb genomic DNA (eg. 500 sequences for a 50 kb target). b. T m 60/C14C–100/C14C( 7 8/C14C–100/C14C for 42 nt sequences). We calculate T m according to the nearest neighbor model using 1 M Na + and 1 mM DNA concentrations ( Rouillard et al., 2003 ). c. GC content 30%–90%.

## d. No secondary structure or cross-hybridization with a T

## m greater than 70 /C14C( 7 6/C14C for 42 nt se-

quences). e. No stretches of 7 or more identical nucleotides. Note: Since genomic coverage/number of desired targets is typically large, this step is greatly facilitated by using probe design software like OligoArray ( Rouillard et al., 2003 ), or similar programs, on a high performance computing cluster to process genomic sequences in batch. 4. Ensure the homologous sequences designed in step 3 are unique using NCBI BLAST+. 5. For each of the probes to each target, fuse the homologous sequence obtained in steps 3–4 to three additional unique sequences to produce the primary FISH probe templates (see Figure 2 ). These sequences should be absent from the genome.

## a. 20 nt Forward ampliﬁcation sequence (red)

## b. 20 nt Reverse ampliﬁcation sequence (blue)

c. 20–30 nt Secondary probe binding sequen ce, unique for each target region (green) Note: For users who prefer not to use UNIX and other programming languages, steps 2–5 can be completed by sub-setting from pre-designed Oligopaint probe libraries through a recently developed user-friendly application called PaintSHOP ( Hershberg et al., 2020 ). Note: Modiﬁcations to probe structure can easily be made to accommodate alternative sec- ondary probe removal strategies and/or to increase ﬂuorescent signal per primary probe ( Ma- teo et al., 2019 ; Mofﬁtt et al., 2016 ; Sawh et al., 2020 ; Xia et al., 2019 ). For example, adding an additional secondary binding sequence (2 3 green) on each primary probe will increase the s i g n a l2 - f o l d .S e et h en o t ea f t e rs t e p8i n‘ ‘ D e s i g nS e q u e n t i a lF I S HP r o b e s ’ ’f o rm o r ei n f o r m a - tion regarding secondary probe alternatives. A list of validated ampliﬁcation and secondary binding sequences for Caenorhabditis elegans samples can be found in ( Sawh et al., 2020 ). 6. Order all of the template oligonucleotides to be synthesized as a pool, where up to /C241f m o lo f each oligonucleotide is present. Sub-libraries can be incorporated in a single large oligo pool by specifying different forward and reverse ampliﬁcation sequences for each sub-library. 7. Order oligonucleotides to amplify the template pool. The ﬁnal FISH probes will be the reverse c o m p l e m e n to ft h et e m p l a t e( s e e‘ ‘Amplify Probe Library ,’’Figure 3 ).

## Figure 1. Schematic of Chromosome Tracing Strategies

Two example strategies are presented: whole-chromosom e tracing (green, 1 Mb resolution) and sub-chromosomal tracing (blue, 50 kb resolution). The average localization precision is /C2450 nm ( Wang et al., 2016 ). Modiﬁcations to increase the number of individual targets and/or decreas e the spacing between targets will increase the genomic resolution of chromosome tracing.

## ll

## OPEN ACCESS

## 2 STAR Protocols 1, 100107, December 18, 2020

## Protocol

a. The forward ampliﬁcation primer contains the same sequence found in the template (5a, red) and an additional T7 promoter sequence. The following fused to the 5 0 o ft h es e q u e n c ei n5 a has worked well in ampliﬁcation: GCCGTACGGATAATACGACTCACTATAGGG. This primer will append three additional C nucleotides to the 3 0 end of the ﬁnal FISH probes. b. The reverse ampliﬁcation primer is the reverse complement of the sequence at step 5b. c. The reverse transcription primer is the same se quence as the reverse ampliﬁcation primer (7b)

## but contains a 5

0 ﬂuorophore label. 8. Order 5 0 end ﬂuorescently labeled secondary probes of the same sequence as step 5c. Secondary probes can be additionally 3 0 labeled to increase ﬂuorescent signal per target. Note: Instead of directly ﬂuorophore-labeled secondary probes, alternative strategies can be readily used to detect each target and remove the signal from each round. One option is to use secondary probes where the ﬂuorophore is coupled to the oligo through a disulﬁde bond ( Mofﬁtt et al., 2016 ). Fluorescent signal is removed by cleavage of this bond to remove the ﬂuorophore. Another economical strategy involves using an unlabeled and target-speciﬁc bridging oligo between the primary and secon dary probes, where all targets share a common secondary probe ( Mateo et al., 2019 ). The latter strategy allows the user to remove the

## Figure 2. Template for Primary DNA FISH Probes

Template oligonucleotides contain at least four regi ons: a forward ampliﬁcation sequence (red), a genomic homologous region (black), a secondary probe binding se quence (green), and a reverse ampliﬁcation sequence (blue).

## Figure 3. Generation of Primary DNA FISH Probes

Primary probes are generated by enzymatic ampliﬁcation of the template ssDNA complex oligonucleotide pool. First, a T7 promoter is added and dsDNA is produced. Second, a high yield in vitro T7 transcription reaction generates ssRNA. Third, the ssRNA is converted to ﬂuorophore-labele d ssDNA by reverse transcription and used for FISH. Solid lines indicate the sense strand, dashed lines indicate the ant isense strand, and an asterisk indicates the ﬂuorophore.

## ll

## OPEN ACCESS

## STAR Protocols 1, 100107, December 18, 2020 3

## Protocol

ﬂuorescent signal from each round using strand -displacement. These alternatives decrease the total experiment time (vs. photo-bleaching) if a large number of ﬁelds of view are imaged.

## Amplify Probe Library

## Timing: 2–3 days

Note: All reagents, consumables, and equipment should be RNase free. Tubes should be low DNA/RNA binding. 9. Perform a limited cycle ampliﬁcation of the template oligonucleotide pool to add a T7 promoter. a. Prepare the PCR reaction mixture, adding reagents in the following order. b. Run the following program on a q-RT PCR machine to monitor the reaction product amounts from cycle to cycle. 10. Purify the PCR product using a Zymo Spin IC column according to the manufacturer’s instruc- tions, except elute the DNA with 13 mL ddH 2O. 11. Perform a high yield in vitro transcription reaction to amplify the probe amount. a. Prepare the reaction mixture using the N EB Quick T7 High Yield kit and incubate at 37 /C14Cf o r 16 h in a PCR machine.

## Reagent Volume (mL)

## ddH2O 12.5

## Phusion Hot Start Master Mix 25

## 5 mM primer mix (from step 7a and 7b) 5

## 203 EvaGreen 2.5

## 0.6 ng/mL probe template pool 5

## Total 50

## PCR Cycling Conditions

## Steps Temperature Time Cycles

## Initial Denaturation 98 /C14C 3 min 1

## Denaturation 98 /C14C 10 s 10–20 b

## Annealing 59 /C14C1 0 s

## Extension 72 /C14C1 5 s a

## aThis extension time is suitable for 100-nt-long probe templates

bEnd the program when the slope of the ampliﬁcation curve becomes constant (curve begins to look linear), and at the end of a7 2/C14C extension step.

## Reagent Volume (mL)

## ddH2O 7.5

## 10 mM NTP Buffer Mix 10

## T7 mix 2

## RNase inhibitor 1

## Template DNA (PCR product from step 10) 10

## Total 30.5

## ll

## OPEN ACCESS

## 4 STAR Protocols 1, 100107, December 18, 2020

## Protocol

1 2 . P e r f o r mar e v e r s et r a n s c r i p t i o nr e a c t i o nt oc o n v e r tt h eh i g hy i e l dR N Ai ns t e p1 1t os i n g l e - stranded DNA. This product is the primary probe pool used in FISH, and contains a 5 0 ﬂuoro- phore. CRITICAL: protect the reaction from light fr om this step forward to prevent bleaching the ﬂuorophore. a. Prepare the reaction mixture and incubate at 50 /C14Cf o r1h . 13. Add 75 mL Alkaline Hydrolysis Buffer (equal parts 0.5 M EDTA and 1 N NaOH) to the reaction and incubate at 95 /C14C for 7–10 min. ATTO565-, Alexa647-, or ATTO647-labeled cDNA is stable to these conditions. Optional: RNA may also be removed by enzymatic degradation with RNase A treatment. 14. Purify the ssDNA using Zymo Spin V columns and the Oligo Clean and Concentrate protocol ac- cording to the manufacturer’s instru ctions. Elute the puriﬁed DNA with 90 mLd d H2O. 15. Quantify the amount of DNA in the above eluate. The expected yield is /C24350 ng/ mL for 100-nt- long probes. 16. Reserve 1 mL of the probe solution to analyze by UREA PAGE for size and purity (next step), and dry the remaining amount of probe in a speedvac and store at /C020/C14C. 17. Analyze probes by UREA PAGE. a. Dilute the 1 mL of probe with 9 mL ddH2Oa n dm i xw i t h1 0mL TBE-Urea sample buffer. Create t h es a m ed i l u t i o nf o r1mL of the GeneRuler UltraLow Range ladder. b. Heat the sample and ladder at 95 /C14Cf o r5m i n . c. Run the sample and ladder on a 15% TBE/Urea polyacrylamide gel in TBE buffer at /C24150 V. d. Stain the gel with GelGreen or similar nucleic acid stain and visualize with a transilluminator or laser scanner with a long pass green ﬁlter. A successful ampliﬁcation will generate a strong b a n da tt h ee x p e c t e ds i z eo nt h eg e l .S e eFigure 7 . 18. When ready to use the puriﬁed primary prob es for FISH, resuspend the dried probe to 100 mMi n

## ddH

2O. Use typically /C241 mM ﬁnal concentration primary probe per hybridization. Store the re- suspended probe at /C020/C14C. Note: It is important to optimize this concentration for each new ampliﬁcation reaction or probe set by performing several hybridizations in parallel with a range of probe concentra- tions (i.e., 0.5–3 mM).

## Reagent Volume (mL)

## ddH2O 5

## 10 mM dNTP Buffer Mix 12

## 100 mM reverse transcription primer (step 7c) 10

## 53 Maxima Buffer 15

## RNase inhibitor 1.5

## Maxima H- 1.5

## RNA template (product from step 11) 30

## Total 75

## ll

## OPEN ACCESS

## STAR Protocols 1, 100107, December 18, 2020 5

## Protocol

## KEY RESOURCES TABLE

## REAGENT or RESOURCE SOURCE IDENTIFIER

## Chemicals, Peptides, and Recombinant Proteins

## UltraPure DNase/RNase-Free Distilled

## Water

## Fisher Scientiﬁc 10977049

## 203 EvaGreen Anawa 31000-T

## EDTA (0.5 M), pH 8.0 Fisher Scientiﬁc AM9260G

## Sodium hydroxide solution (1.0 N) VWR EM-SX0607H-6

## 23 TBE-Urea sample buffer Bio-Rad 1610768

## GeneRuler UltraLow Range DNA ladder Fisher Scientiﬁc SM1213

## GelGreen Anawa 41005-T

## Dextran Sulfate Fisher Scientiﬁc bp1585100

## Tween-20 Sigma-Aldrich P9416

## 203 SSC Fisher Scientiﬁc AM9763

## Poly-L-lysine Sigma-Aldrich P8920-100ML

## Paraformaldehyde, 16% EMS EMS-15710-10X10ML

## PureLink/C228 RNase A (20 mg/mL) Thermo Fisher Scientiﬁc 12091021

## Triton-X100 Sigma-Aldrich T8787

## 103 PBS pH 7.4 (RNase free) Life Technologies AM9625

## Methanol, >99.8% purity Sigma-Aldrich 32213-2.5L

## OmniPur/C226 Formamide, Deionized Merck Millipore 4650-500ML

## Ethylene Carbonate 98% Sigma-Aldrich E26258

## DAPI Solution (1 mg/mL) ThermoFisher 62248

TetraSpeck/C228 Microspheres, 0.1 mm,

## ﬂuorescent blue/green/orange/dark red

## Fisher Scientiﬁc T7279

## FluoSpheres/C228 Carboxylate-Modiﬁed

## Microspheres, 0.1 mm, yellow-green

## ﬂuorescent (505/515), 2% solids

## Thermo Fisher F8803

## RiboLock RNase Inhibitor (40 U/ mL) Fisher Scientiﬁc EO0381

## Ethanol, 96% purity Sigma-Aldrich 02890-2.5L-F

## GeneRuler Ultra Low Range DNA Ladder Fisher Scientiﬁc SM1211

## Critical Commercial Assays

## Phusion Hot Start Master Mix Thermo Scientiﬁc F565S

## HiScribe T7 Quick High Yield RNA

## Synthesis Kit

## BioConcept E2050S

## Maxima H Minus Reverse Transcriptase

## (200 U/mL)

## Fisher Scientiﬁc EP0751

## Zymo DNA Clean & Concentrator-5 with

## Spin IC Columns

## LucernaChem D4013

## Zymo Spin V columns LucernaChem C1012-25

## Zymo Oligo Binding Buffer LucernaChem D4060-1-10

## Deposited Data

## Raw imaging data generated in this

## study

## Mendeley Data https://doi.org/10.17632/

## dj98d9z2rr.1

## Experimental Models: Organisms/Strains

## C. elegans: wild-type:N2 Caenorhabditis Genetics Center

## (CGC)

## N2

## ll

## OPEN ACCESS

## 6 STAR Protocols 1, 100107, December 18, 2020

## Protocol

## MATERIALS AND EQUIPMENT

CRITICAL: PFA is a hazardous chemical, follow the appropriate guidelines in the safety data sheet. Store in /C2450 mL aliquots and avoid multiple freeze-thaw cycles. CRITICAL: Formamide is a hazardous chemical, follow the appropriate guidelines in the safety data sheet.

## Fixation Solution Final Concentration Volume ( mL)

## 16% Paraformaldehyde (PFA) 1% 12.5

## 1% Triton X-100 0.05% 10

## 103 PBS 1 3 20

## ddH

## 2O n/a 157.5

## Total n/a 200

## PBS Final Concentration Volume (mL)

## 103 PBS 1 3 50

## ddH2O n/a 450

## Total n/a 500

## PBST Final Concentration Volume (mL)

## 103 PBS 1 3 50

## 100% Triton X-100 0.5% 2.5

## ddH

## 2O n/a 447.5

## Total n/a 500

## 23 Primary Probe Hybridization Buffer Final Concentration Volume (mL)

## Dextran sulfate 20% 2g

## 10% Tween-20 0.2% 0.2

## 203 SSC 4 3 2

## ddH

## 2O n/a 7.8

## Total n/a 10

Dissolve the dextran sulfate in the buffer by rotating tube end-over-end for several hours until dissolved, store aliquots at /C020/C14C. Defrost and mix the aliquot well before use.

## 13 Primary Probe Hybridization Buffer Final Concentration Volume ( mL)

## 23 Primary probe hybridization buffer 1 3 50

## Formamide 50% 50

## Total n/a 100

## 23 SSC/Imaging Buffer Final Concentration Volume (mL)

## 203 SSC 2 3 50

## ddH2O n/a 450

## Total n/a 500

## 0.53 SSC Final Concentration Volume (mL)

## 203 SSC 0.5 3 12.5

## (Continued on next page )

## ll

## OPEN ACCESS

## STAR Protocols 1, 100107, December 18, 2020 7

## Protocol

Equipment: A computer-controlled microﬂuidics system similar to one described in ( Mofﬁtt and Zhuang, 2016 ) will greatly facilitate automated buffer exchange steps during the sequential secondary hybridiza- tions (See Figure 6 ), however, these steps can be performed manually if necessary. The probes described above worked well with a ﬂuidics system allowing at least 20 hybridizations + washes with two color imaging, with a /C241 6 – 2 4hr u nt i m e . An FCS2 sample chamber (Bioptechs, 060319-2-03) is needed to house the sample on the micro- scope and is compatible with bo th imaging and ﬂuid-handling. A microscope capable of smFISH imaging is required for this protocol. We have experienced good results using near-TIRF and wide-ﬁeld illumination for C. elegans embryos. We currently use a Nikon Ti2 microscope, a 100 3 oil objective (CFI Plan Apochromat Lamda, N.A. 1.45), a Lumencor Spec- traIII light source (390 nm, 475 nm, 555 nm, 635 nm) for imaging, Omicron 1 W lasers (561 nm, 647 nm) for photo-bleaching, and a Photometric s Prime 95B CMOS camera. This labeling strategy is also compatible with super-resolution imagin g techniques like STORM if the appropriate ﬂuoro- phores are employed ( Bintu et al., 2018 ).

## STEP-BY-STEP METHOD DETAILS

## Embryo Preparation

## Timing: 2–3 h

The following sample preparation steps were optimized for early C. elegans embryos, but may also be applicable to other tissue samples of similar thickness (20–30 mm). The initial simultaneous ﬁxa- tion and sample clearing step is key to obtain low non-speciﬁc and cytoplasmic staining. Embryos are isolated from C. elegans adults, ﬁxed using paraformaldehyde, permeabilized, and cleared before FISH probe hybridization: 1. Coat a 40 mm round coverslip with poly-L-lysine. a. Pre-clean the coverslip with >95% ethanol and dry well with a dust-free wipe. b. Pipet a small amount (2–3 mL) of poly-L-lysine onto the center of the cleaned coverslip. c. Turn the pipet tip parallel to the coverslip and rub the solution evenly across the glass until it has dried.

## d . A l l o wt h ec o v e r s l i pt od r yf o ra tl e a s t2ha t2 0

## /C14C–23/C14C before use, protected from light and

dust. Use within 2 days. Note: It is important that the ﬁlm dries evenly on the coverslip surface to create a uniform layer for the embryos. Alternative coating procedures can be followed, such as using diluted poly-L- lysine and drying the coverslip in an oven (see Sigma-Aldrich product technical bulletin).

## Continued

## 0.53 SSC Final Concentration Volume (mL)

## ddH2O n/a 487.5

## Total n/a 500

Secondary Probe Hybridization/Wash Buffer Final Concentration Volume (mL)

## 203 SSC 2 3 5

## 50% Ethylene Carbonate 25% 25

## ddH

## 2O n/a 20

## Total n/a 50

## ll

## OPEN ACCESS

## 8 STAR Protocols 1, 100107, December 18, 2020

## Protocol

2. Dissect embryos and adhere to coverslip. a.Transfer /C2450 adult C. elegans into a watchglass with 200 mLM Q - H2O. b. Using a needle, dissect embryos from adult animals under a dissecting microscope.

## c. Remove adult bodies and as much MQ-H

2O as possible from the watchglass. d. Rinse the embryos with fresh MQ-H 2Ot w i c e . e. Pipet dissected embryos to the coated cove rslip. Let them settle and adhere for 5 min. Note: Embryos may also be isolated by standard C. elegans bleaching protocols ( Stiernagle, 2006). f. Remove as much MQ-H 2O as possible, but do not allow the embryos to dry out. 3. Simultaneous ﬁxation and ﬁrst permeabilization. CRITICAL: The presence of detergent at the ﬁxation step improves cytoplasmic clearance in the embryo. Prepare the ﬁxation solution immediately prior to this step. a. Pipet 50 mL of ﬁxation solution onto embryos. b. Place a 20 3 20 mm square coverslip over this drop to create a sandwich. See Figure 4 . c . W i c ka w a yﬁ x a t i o ns o l u t i o nw i t had u s t - f r e ew i p eu n t i lt h es q u a r ec o v e r s l i pt o u c h e st h ee m - bryo shell. Monitor the embryos during this step using a dissection microscope. Do not over- compress the embryos.

## d. Incubate at 20

/C14C–23/C14Cf o r5m i n . e. Place sandwich on a metal block pre-cooled with dry ice for 30 min minimum, with the square coverslip facing up. Pause Point: Sandwiches can be stored at least a few months at /C080/C14Ca tt h i sp o i n ti naf r o s t - free container. 4. With a razor blade, quickly ﬂick off the square cov erslip from the frozen sandwich while it is still on the metal block. This step removes the top layer of the embryo shell. CRITICAL: Keep the sandwich on the dry ice-cooled block and do not allow the sample to thaw. 5. Immediately submerge the round coverslip with embryos in ice-cold methanol for 5 min. 6. Wash in 1 3 P B Sf o r5m i n .Av o l u m eo f1 0m Li ss ufﬁcient for each washing step. 7. Wash 3 3 in PBST (PBS/0.5% Triton) for 15 min each. CRITICAL: Use freshly prepared PBST. 8. Wash in 1 3 P B Sf o r5m i n . 9. Wipe away excess liquid. 10. RNase A treatment. Prepare 2 mL1 0m g / m LR N a s eAi n4 0 0mL2 3 SSC. Apply 100 mLp e rc o v e r - slip and incubate at 37 /C14C for 30 min in a humid chamber. 11. Wipe away excess liquid.

## 1 2 . B l o c kt h es a m p l ef o r1ha t3 7

## /C14Cw i t h1 0 0mL Hybridization buffer/50% formamide in a humid

chamber. CRITICAL: Ensure the blocking and hybridization buffers are well mixed. Note: This temperature is used for probes with 30 nt homology to genomic sequence. For probes with 42 nt homology to genome target, increase all 37 /C14C temp steps beginning

## ll

## OPEN ACCESS

## STAR Protocols 1, 100107, December 18, 2020 9

## Protocol

with blocking to 47 /C14C. Optimal temperatures for other probe lengths should be empirically determined.

## Primary Probe Hybridization

## Timing: 2–3 days

Primary FISH probes are hybridized to their genomic targets. 13. Prepare the primary probe at /C241 mM ﬁnal concentration in Hybridiz ation buffer/50% formamide. Mix well. Note: Optimal probe concentrations should be empirically determined for each newly pre- pared library ampliﬁcation product. 14. Remove as much blocking solution as possible from the coverslip with the sample by wiping carefully around the sampl ew i t had u s t - f r e ew i p e . 15. Apply 30 mL probe solution to a cleaned glass slide and invert sample coverslip onto the slide to create another sandwich (embryos facing the middle). Avoid creating bubbles. See Figure 5 . 16. Incubate at 20 /C14C–23/C14C for 10 min in a light-protected humid chamber. 17. Transfer sandwich onto the surface of an 80 /C14C humid heat block, on top of a water droplet, and cover with a light-protected box for 10 min. Note: A simple humid heat block can be created using a dry bath that holds two removable heating blocks. Invert one block to create a smooth surface to place the sample, and ﬁll the

## Figure 4. Sample Preparation

(A) Schematic of initial sample preparation. Embryos are a dhered to a coverslip suitable for the ﬂow chamber and sandwiched with a second coverslip. (B) Image of a round coverslip with embryos in a drop near the center. (C) Image of the coverslip-embryo-coverslip sandwich.

## ll

## OPEN ACCESS

## 10 STAR Protocols 1, 100107, December 18, 2020

## Protocol

tube holes of the second block with water to humidify the environment when the entire two- block area is covered with a light-protected box. 18. Transfer the sample to a light-protected humid chamber and incubate at 37 /C14Cf o r1 6h . Note: This hybridization time can be extended to at least 48 h to improve signal strength.

## Figure 5. Primary Probe Hybridization

(A) Schematic of primary probe hybridization sandwich. Emb ryos on the round coverslip are inverted onto a droplet of probe in hybridization buffer. (B) Image of inverted coverslip on glass slide. (C) Image of humid heat block with slide-embryo-coverslip sandwich. (D and E) Image of sample coverslip assembled in the Bioptechs chamber and mounted on the microscope for imaging.

## ll

## OPEN ACCESS

## STAR Protocols 1, 100107, December 18, 2020 11

## Protocol

19. Dislodge the coverslip from the slide carefully by submerging the sandwich in 2 3 SSC and al- lowing the coverslip to ﬂoat off. 2 0 . W a s hf o r1hi np r e - w a r m e d23 SSC/50% formamide at 37 /C14C. 21. Wash 2 3 30 min in pre-warmed 2 3 SSC at 37 /C14C. 22. Wash 2 3 30 min in pre-warmed 0.5 3 SSC at 37 /C14C. Optional: Post-ﬁx the sample in 1% PFA/PBS/0.05% Triton X-100 for 10 min at 20 /C14C–23/C14C. This additional ﬁxation step could be helpfu l if the primary probes have shorter homology lengths, or to preserve the sample if you observe some degradation after numerous second- ary hybridization rounds. We have not observed any degradation of C. elegans embryos with up to 20 rounds.

## 23. Store the sample coverslip in 2 3 SSC at 4

/C14Cf o ra sl i t t l et i m ea sp o s s i b l eb e f o r ei m a g i n g .F l u o - rescent signal is strongest if the washes are performed the same day as imaging.

## Sequential FISH

Primary FISH probes are imaged followed by secondary probe hybridizations and imaging. See Figure 6 . Note: Use multiple spectrally distinct ﬂuorophores in a single secondary hybridization round to detect more than one target in a round. This w ill increase the multiplexing and decrease the total experiment time, but requires c orrection for chromatic aberration. 24. Incubate sample with nuclear stain. a. Dilute the DAPI Stock Solution 1:1000 in 2 3 SSC. b. Filter the stain to remove dye aggregates using a 0.2 mm syringe ﬁlter. c. Add stain to completely cover the sample. Protect the sample from light and incubate at 20/C14C–23/C14C for 2–10 min. d. Wash 2 3 1m i nw i t h23 SSC. 25. Assemble the Bioptechs sample chamber according to the manufacturer’s instructions and add 100 mL ﬁducial beads solution to the ﬂow channel. Note: Since the beads will begin to stick to the plastic tube surface, prepare the ﬁducial bead dilution at this point, not earlier. The optima l dilution should be determined empirically to result in 5–10 beads adhered to the coverslip per ﬁeld of view. Vortex the bead stock and dilu- tion thoroughly immediately prior to pipetting. 26. Invert the sample onto the channel (embryos facing beads solution in the channel) and seal the chamber as tightly as possible. Ensure there are no leaks in the chamber and clean the coverslip s u r f a c ew i t hi s o p r o p a n o l . 27. Prepare a glass microscope slide with well-separated 100 nm TetraSpeck beads to calibrate the microscope and computationally register the channels if more than one channel is used for im- aging secondary probes. 28. Capture a /C2410 mm z-stack of the TetraSpeck beads in the channels used for FISH probes. A ﬁeld of view containing /C2420 beads is suitable. 29. Prepare /C242 . 5m Lo fe a c hs e c o n d a r yh y b r i d i z a t i o ns o l u t i o nw i t ht h ea p p r o p r i a t eﬂ u o r e s c e n t probe(s) at 8 nM ﬁnal concentration. Multiple tar gets can be visualized in a single hybridization round if unique ﬂuorophores are combined. 30. Flush all tubes of the ﬂow system with freshly prepared 2 3 SSC. Ensure there are no bubbles in the ﬂuid-handling tubing and that the ﬂow rate is constant (0.6 mL/min). 31. Replace the storage buffers for each ﬂow syste m position with the appropriate secondary hy- bridization solution, imaging buffer, or washing buffer. 32. Attach the sample chamber to the ﬂow system and wash with imaging buffer for 2 min.

## ll

## OPEN ACCESS

## 12 STAR Protocols 1, 100107, December 18, 2020

## Protocol

33. Choose multiple ﬁelds of view (FOVs) containi ng embryos of interest with strong primary probe signal and 5–10 well-separated ﬁducial beads. 34. In the ﬁrst round of imaging the FOVs, capture z-stacks of the entire embryo in the DAPI, bead, and primary probe channels.

## Figure 6. Overview of Chromosome Tracing

(A) Schematic of sequential FISH protocol. First, primary probes are imaged to deﬁne the volume occupied by the entire genomic stretch (e.g., chromosome territory, magen ta). Second, primary probe ﬂuorescent signal is removed by photo-bleaching or other means. Third, secondary hy bridization and imaging commences. Secondary rounds are separated with signal removal steps. (B) Image of a microﬂuidics system (green arrow) coupled to the sample chamber (magenta arrow) mounted on a wide- ﬁeld inverted microscope (Nikon Ti2).

## ll

## OPEN ACCESS

## STAR Protocols 1, 100107, December 18, 2020 13

## Protocol

Optional: If the ﬂuorescent signal is weak, and/or fewer than /C24100 probes are used per target, consider alternative imaging buffers to boost the probe signal ( Mofﬁtt et al., 2016 ). 35. Photo-bleach each FOV in the probe channel until FISH signal is undetectable. Note: The time of bleaching is dependent on the s trength of the illumination source. This parameter should be empirically determined on each microscopy system. For example, photo-bleaching with a 1 W laser at full power is typically complete in 30–40 s, while an LED may take 2–3 times longer. 36. Exchange the imaging chamber b uffer for the ﬁrst secondary hybr idization solution by ﬂowing this solution through the cham ber for 3 min. Let the sample incubate for 10–30 min to allow the secondary probes to anneal to their targets. 37. Wash the sample in the chamber by ﬂowing washing buffer for 3 min. 38. Exchange the wash buffer for imaging buffer for 2 min. 39. Capture z-stacks of all FOVs in the bead and probe channels. 40. Photo-bleach each FOV in the probe channels until FISH signal is undetectable. Optional: The secondary bleaching steps may be replaced with alternative chemical cleavage (Mofﬁtt et al., 2016 ) or strand-displacement methods ( Mateo et al., 2019 )t or e m o v ep r o b e signal. 41. Repeat steps 35–39 for all remaining secondary hybridization rounds.

## EXPECTED OUTCOMES

The primary probe signal detected by wide-ﬁeld ﬂuo rescence imaging appears as a sub-nuclear vol- ume. If the primary probes label a continuous genomic stretch, the signal will be continuous. If indi- vidual targets are separated by unlabeled genomic regions ( Figure 8 ), the signal will appear more punctate. Individual targets detected by secondary probe hybridization and imaging appear as diffraction-limited spots ( Figure 9 ). The degree of chromatin compaction will inﬂuence the diffusive- ness of the ﬂuorescent signal for both primary and secondary probes. The 3D locations of the DNA targets can be determined using spot ﬁnder algo rithms, corrected for stage drift during the

## Figure 7. UREA PAGE Veriﬁcation of Primary Probe Pool

ATTO565-labeled primary probe pools were run on gel to c onﬁrm their size and purity after ampliﬁcation and puriﬁcation. Samples in lanes 1–6 were ampliﬁed from the same 102 nt oligo pool template in independent reactions.

## ll

## OPEN ACCESS

## 14 STAR Protocols 1, 100107, December 18, 2020

## Protocol

experiment ( Bintu et al., 2018 ; Cardozo Gizzi et al., 2019 ; Mateo et al., 2019 ; N i re ta l . ,2 0 1 8; Sawh et al., 2020 ; Wang et al., 2016 ).

## LIMITATIONS

In all FISH-based techniques, increasing the number of probes will increase the signal to noise ratios per target. In chromosome tracing we aspire to roughly equivalent signal strengths for all the targets in a sample, so an equivalent number of probes should be designed for each location. This method will also be limited by the sensitivity and resolution of the microscopy system at hand. In practice we have achieved easily detect- able foci using a wide-ﬁeld system on targets using 10 probes/kb density. It is important to note that if one target region is more compactly folded than another, its FISH signal focus will appear brighter and less diffuse. In this strategy we probe genomic regions that are unique, thus as a result repetitive sequences are avoided because the genomic location of any foci detected would be ambiguous. Our protocol is opti- mized for earlyC. elegansembryos (up to/C24100 cells), but should generate similar results in older embryos and larvae if more stringent washes and cytoplasmic clearing are performed to reduce background signal.

## TROUBLESHOOTING

## Problem 1

Little or no probe ampliﬁcation in limited cycle PCR.

## Potential Solution 1

The ﬁrst PCR reaction is highly dependent on the concentration of the template used. Ensure that t h et e m p l a t ei sc l o s et o0 . 6n g /mL and that the template DNA is fully dissolved (if it was ordered lyophilized) prior to the PCR step. For the most consistent results, have the template dissolved in TE buffer by the company used for synthesis. Low apparent yield at this step could also be caused by inefﬁcient detection by the dye. EvaGreen dye can sometimes precipitate or stick to the inner surface of its tube, so it is important to vortex the dye vigorously prior to use and to replace the stock regularly.

## Problem 2

Multiple strong species of primary probe on gel.

## Figure 8. Primary Probes Detect Chromosome Territories

(Top) ChrI FISH probe locations along the chromosome. The probes detect 100 kb regions at the indicated locations, separated by unprobed genomic stretches. All regions wer e detected simultaneously using the primary probe ﬂuorophore (magenta) and overlayed with the DAPI nuclear stain (blue). The images are z-projections of a central 6 mm z-stack, taken on a Nikon Ti2 under 100 3 magniﬁcation with a Photometrics Prime 95B CMOS camera. The entire image was de-noised automaticall y in NIS Elements. Scale bar, 10 mm.

## ll

## OPEN ACCESS

## STAR Protocols 1, 100107, December 18, 2020 15

## Protocol

## ll

## OPEN ACCESS

## 16 STAR Protocols 1, 100107, December 18, 2020

## Protocol

## Potential Solution 2

The primary probe should appear as a strong band at the expected size on gel. Lower molecular weight species may be a result of over-ampliﬁcation during the ﬁrst limited cycle PCR reaction, which could lead to mis-priming. A lower number of cycles should prevent this problem. A smear of smaller species may also indicate som e degradation of the product at the RNA level. Ensure all reagents, equipment, and handling techniques are RNase free and to avoid this issue.

## Problem 3

Little or no FISH signal in embryos or high background in images.

## Potential Solution 3

If embryos are not sufﬁciently permeabilized and cleared, it will be more difﬁcult for the DNA FISH probes to ﬁnd their targets. This likely occurs if th e embryo shell is not properly freeze-cracked or the buffers containing detergent are not freshly and accurately prepared. If genomic DNA is not sufﬁciently denatured at the local scale prior to probe hybridization, this will also cause low signal:noise in the FISH images. En sure that the temperature of the heat block is ac- curate and that the slide sits ﬂush on the heat block surface on a thin layer of water during this step.

## RESOURCE AVAILABILITY

## Lead Contact

Further information and requests for resources and reagents should be directed to and will be ful- ﬁlled by the Lead Contact, Susan Mango ( susan.mango@unibas.ch ).

## Materials Availability

This study did not generate new unique reagents.

## Data and Code Availability

Raw imaging data from this study has been deposited to Mendeley Data ( https://doi.org/10.17632/ dj98d9z2rr.1 ). This study did not generate any additional unique datasets or code.

## ACKNOWLEDGMENTS

We are grateful to M. Kennel, S. Gutnik, and M. Shafer for their helpful comments on the manuscript. This work was supported by funding to S.E.M. (Biozentrum of the University of Basel, NIH R37GM056264, Harvard University) and A.N.S. (University of Basel).

## AUTHOR CONTRIBUTIONS

Conceptualization, A.N.S. and S.E .M.; Investigation, A.N.S; Writ ing, A.N.S. and S.E.M.; Funding Acquisition, A.N.S. and S.E.M.; Supervision, S.E.M.

## DECLARATION OF INTERESTS

The authors declare no competing interests.

## Figure 9. Example of Representative Data

(A) Sequential secondary probe hybridizations detect ind ividual targets. The 14 indiv idual targets were imaged in seven sequential hybridization rounds using their unique sec ondary probes (two targets per round). Different targets in the same round used spectrally distinct ﬂuorophores ( ATTO565 for even-numbered targets and Alexa647 for odd- numbered targets), and their genomic positions are indicated in the top schematic. The expected number of foci per nucleus per target is 2–4, since embryonic cells are diploid and replicating. The images are central 6 mm z-projections of the same embryo in Figure 8 , with identical processing. All targets are overlayed in pseudocolors according to the top schematic. Scale bar, 10 mm. (B) Zoom-in of the nucleus in dashed outline in (A) with ea ch target pseudo-colored according to the top schematic. Scale bar, 1 mm.

## ll

## OPEN ACCESS

## STAR Protocols 1, 100107, December 18, 2020 17

