# Project Progress Log

**Date:** 15 December 2026

## Project
Comparative Protein Sequence Analysis

## Work completed

1. Retrieved the human cytochrome c protein sequence from UniProt.
2. Saved the sequence in FASTA format as `data/raw/human_cytochrome_c.fasta`.
3. Used Biopython to read and extract information from the FASTA file.
4. Retrieved the protein ID, description and sequence length.
5. Calculated amino acid composition and percentages using Python's `Counter`.
6. Displayed the sequence in groups of ten amino acids with residue positions.

## What I learned

- How FASTA files store protein sequences and associated identifiers.
- How Biopython's `SeqIO` module reads FASTA records.
- How to calculate amino acid frequencies and percentages using Python.
- Why amino acid abundance does not necessarily indicate functional importance.
- Why residue positions and evolutionary conservation matter in comparative protein analysis.

## Current observations

- Human cytochrome c sequence length: 105 amino acids.
- Lysine is the most abundant amino acid in this sequence.
- Tryptophan occurs once.
- Cysteine occurs twice.

These observations describe the sequence but do not independently establish the functional importance of individual residues.

## Limitations so far

Only one organism's sequence has been analysed. No conclusions about evolutionary conservation or relationships between organisms can yet be drawn.

## Next steps

- Verify the human reference sequence.
- Retrieve cytochrome c sequences from other eukaryotic organisms.
- Curate and validate the comparative dataset.
- Perform sequence alignment and conservation analysis.