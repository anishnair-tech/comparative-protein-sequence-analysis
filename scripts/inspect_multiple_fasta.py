from Bio import SeqIO
from pathlib import Path

# Locate the raw data directory
data_directory = Path("data/raw")

print("CYTOCHROME C — MULTI-SEQUENCE INSPECTION")
print("-" * 50)

# Read all FASTA files
for fasta_file in sorted(data_directory.glob("*.fasta")):

    record = SeqIO.read(fasta_file, "fasta")

    print(f"\nFile: {fasta_file.name}")
    print("Protein ID:", record.id)
    print("Organism:", record.description)
    print("Sequence length:", len(record.seq))
    print("Sequence:", record.seq)