from Bio import AlignIO
import csv

# Read the alignment
alignment = AlignIO.read(
    "results/cytochrome_c_three_species.aln",
    "clustal"
)

regions = []
current_type = None
start = 1

# Classify each alignment position
for i in range(alignment.get_alignment_length()):

    residues = [str(record.seq[i]) for record in alignment]

    if len(set(residues)) == 1:
        position_type = "Conserved"
    else:
        position_type = "Variable"

    # Detect a change in region type
    if position_type != current_type:

        if current_type is not None:
            regions.append((start, i, current_type))

        start = i + 1
        current_type = position_type

# Save the final region
regions.append((
    start,
    alignment.get_alignment_length(),
    current_type
))

# Save regions as CSV
output_file = "results/tables/conserved_variable_regions.csv"

with open(output_file, "w", newline="") as csvfile:

    writer = csv.writer(csvfile)

    writer.writerow([
        "Start Position",
        "End Position",
        "Region Type",
        "Length"
    ])

    for start, end, region_type in regions:
        writer.writerow([
            start,
            end,
            region_type,
            end - start + 1
        ])

print("Region identification completed.")

for region in regions:
    print(region)

print("\nResults saved to:", output_file)