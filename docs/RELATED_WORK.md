# Related Work

## Template-based and fragment-based RNA modelling
- Rother, M. et al. (2011). *ModeRNA: a tool for comparative modeling of RNA 3D structure.* Nucleic Acids Research, 39(10).
- Popenda, M. et al. (2012). *Automated 3D structure composition for large RNAs (RNAComposer).* Nucleic Acids Research, 40(14).
- Watkins, A. M., Rangan, R. & Das, R. (2020). *FARFAR2: improved de novo Rosetta prediction of complex global RNA folds.* Structure, 28(8).

## Deep learning for RNA structure
- Wang, W. et al. (2023). *trRosettaRNA: automated prediction of RNA 3D structure with transformer network.* Nature Communications, 14.
- Shen, T. et al. (2024). *Accurate RNA 3D structure prediction using a language model-based deep learning approach (RhoFold+).* Nature Methods.
- Abramson, J. et al. (2024). *Accurate structure prediction of biomolecular interactions with AlphaFold 3.* Nature, 630.
- Das, R. et al. (2023). *Assessment of three-dimensional RNA structure prediction in CASP15.* Proteins, 91(12).

## Alignment and scoring
- Needleman, S. B. & Wunsch, C. D. (1970). *A general method applicable to the search for similarities in the amino acid sequence of two proteins.* J. Mol. Biol., 48(3). (Global alignment)
- Cock, P. J. A. et al. (2009). *Biopython.* Bioinformatics, 25(11).
- Kabsch, W. (1976). *A solution for the best rotation to relate two sets of vectors.* Acta Cryst. A32.
- Zhang, Y. & Skolnick, J. (2004). *Scoring function for automated assessment of protein structure template quality (TM-score).* Proteins, 57(4).
- Zhang, C., Shine, M., Pyle, A. M. & Zhang, Y. (2022). *US-align: universal structure alignments of proteins, nucleic acids, and macromolecular complexes.* Nature Methods, 19.

## Where this baseline fits
It follows the comparative-modelling idea (ModeRNA, RNAComposer) in its simplest form: sequence alignment plus coordinate transfer. It adds a crude de novo fallback in the spirit of fragment assembly. The natural next steps are better template search, secondary-structure-aware folding and learned models (trRosettaRNA, RhoFold+, AlphaFold 3).
