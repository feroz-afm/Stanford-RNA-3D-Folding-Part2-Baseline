# Why This Project

## Why RNA 3D structure matters
RNA is more than a messenger between DNA and protein. Ribosomes, riboswitches, ribozymes, CRISPR guides and many viral genomes **work because of the 3D shapes they fold into**. Knowing those shapes helps to:
- understand how an RNA performs its function,
- design **RNA-targeting drugs** and RNA therapeutics (mRNA vaccines, antisense oligos, siRNA),
- engineer new RNA molecules.

## Why it is hard
Experimental methods (X-ray crystallography, cryo-EM, NMR) are slow and expensive. Only a few thousand RNA structures exist in the PDB, far fewer than for proteins. Deep-learning methods that transformed protein prediction still struggle with RNA, because there is much less data and RNA folding depends heavily on long-range base pairing.

## Why this baseline
The Stanford RNA 3D Folding Part 2 challenge asks for **five 3D models of the C1′ backbone atoms** for each RNA sequence. Before trying heavy architectures, a competitor needs:
1. a **working end-to-end pipeline** that produces a valid `submission.csv`,
2. a **reference method** to beat,
3. tools to inspect data and predictions.

This repository provides all three with a classic, explainable approach: **find similar RNAs whose structure is known, copy and adapt their coordinates**, and fall back to physically plausible de novo folds when no template exists. Template-based modelling is still one of the strongest ingredients in RNA structure prediction, so it is a meaningful baseline, not a toy.
