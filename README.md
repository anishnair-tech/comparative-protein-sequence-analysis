# Comparative Protein Sequence and Structure Analysis

Comparative analysis of cytochrome c protein sequences from human, chimpanzee, and mouse, combining sequence alignment, amino-acid property analysis, and structural investigation.

## 1. Study Overview

**Research question:** How do amino-acid substitutions between human and mouse cytochrome c differ in their chemical properties and structural environments?

The study compares three homologous cytochrome c sequences:

- Human (*Homo sapiens*) — UniProt: P99999
- Chimpanzee (*Pan troglodytes*) — UniProt: P99998
- Mouse (*Mus musculus*) — UniProt: P62897

## 2. Sequence Comparison

All three protein sequences contain 105 amino acids.

- Human and chimpanzee sequences show 100% identity.
- Human and mouse sequences show 91.43% identity.
- Nine amino-acid substitutions were identified between human and mouse.

## 3. Multiple Sequence Alignment and Conservation

Multiple sequence alignment was performed using Clustal Omega.

- All three sequences aligned across 105 positions without gaps.
- 96 positions (91.43%) are identical across all three sequences.
- Nine positions are variable.
- The longest continuous conserved region extends from positions 17–44 (28 amino acids).
- The CXXCH motif associated with heme attachment is conserved across all three sequences.

A position-wise conservation plot was generated using Python and Matplotlib.

## 4. Physicochemical Analysis

The nine human–mouse substitutions were examined using simplified amino-acid property classifications.

The analysis considered:
- Polar and nonpolar properties.
- Side-chain charge.
- Whether charge and polarity classifications were retained after substitution.

Several substitutions change the polarity classification, while two change the charge classification.

These classifications provide an initial comparison and do not capture every aspect of amino-acid chemistry.

## 5. Structural Investigation

The human cytochrome c experimental structure (PDB: 3ZCF) was used to investigate the structural environments of the nine variable positions.

- Experimental structure determined by X-ray crystallography.
- Resolution: 1.65 Å.
- Structural analysis was performed using PyMOL.
- Sequence positions were mapped to PDB chain A numbering. The PDB chain lacks the initial methionine present in the UniProt sequence, resulting in a one-residue numbering offset.

Minimum atom-to-atom distances between each substituted position and the heme group were calculated.

The closest substitution to the heme was Y47F, with a minimum distance of 3.31 Å. E90G was the farthest, at 11.68 Å.

Local structural environments were also examined for selected substitutions, including Y47F, A51D, E90G, S16A, and I12V.

These observations suggest possible differences in side-chain chemistry, local packing, and interaction potential. They do not establish changes in protein function.

## 6. Project Outputs

Important outputs are organised as follows:

- `data/raw/` — input FASTA sequences and experimental PDB structure.
- `data/processed/` — combined sequences and amino-acid property data.
- `scripts/` — Python scripts used for sequence and structural analysis.
- `results/tables/` — conservation, substitution, and structural-distance tables.
- `results/figures/` — conservation visualisation.
- `results/notes/` — structural interpretation and investigation notes.

## 7. Limitations

- Only three species were included.
- The experimental structure used for structural investigation is human cytochrome c; a corresponding mouse experimental structure was not analysed.
- Structural distances were calculated using the human structure and do not represent distances in a mouse mutant or experimentally determined mouse structure.
- Simplified amino-acid property classifications do not capture all chemical characteristics.
- Structural proximity and sequence differences alone cannot establish functional consequences.
- Experimental validation was not performed.

## 8. Further Work

Potential extensions include broader species comparisons, improved structural accessibility and packing analysis, and additional comparative visualisations.