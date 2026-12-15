
from Bio import SeqIO

# Read the FASTA file
record = SeqIO.read(
    "data/raw/human_cytochrome_c.fasta",
    "fasta"
)

# Display sequence information
print("Protein ID:", record.id)
print("Description:", record.description)
print("Sequence length:", len(record.seq))
print("Amino acid sequence:", record.seq)
from collections import Counter

amino_acid_counts = Counter(record.seq)

print("\nAmino acid composition:")

for amino_acid, count in sorted(amino_acid_counts.items()):
    percentage = (count / len(record.seq)) * 100
    print(amino_acid, count, f"{percentage:.2f}%")

# Display the sequence in groups of 10 amino acids
sequence = str(record.seq)

print("\nSequence with residue positions:")

for start in range(0, len(sequence), 10):
    segment = sequence[start:start + 10]
    end = start + len(segment)

    print(f"{start + 1:3}-{end:3}: {segment}")
        