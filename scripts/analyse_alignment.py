from Bio import AlignIO
from collections import Counter
import csv

# Read the Clustal alignment
alignment = AlignIO.read(
    "results/cytochrome_c_three_species.aln",
    "clustal"
)

# Prepare the output table
output_file = "results/tables/conservation_analysis.csv"

with open(output_file, "w", newline="") as csvfile:

    writer = csv.writer(csvfile)

    writer.writerow([
        "Position",
        "Human",
        "Chimpanzee",
        "Mouse",
        "Most Common Residue",
        "Conservation Percentage"
    ])

    for i in range(alignment.get_alignment_length()):

        residues = [str(record.seq[i]) for record in alignment]

        counts = Counter(residues)
        most_common, count = counts.most_common(1)[0]

        conservation = (count / len(alignment)) * 100

        writer.writerow([
            i + 1,
            residues[0],
            residues[1],
            residues[2],
            most_common,
            round(conservation, 2)
        ])

print("Conservation analysis completed.")
print("Results saved to:", output_file)