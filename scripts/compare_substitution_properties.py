from Bio import AlignIO
import csv

# Read the alignment
alignment = AlignIO.read(
    "results/cytochrome_c_three_species.aln",
    "clustal"
)

human = alignment[0].seq
mouse = alignment[2].seq

# Load amino-acid properties
properties = {}

with open("data/processed/amino_acid_properties.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        properties[row["AminoAcid"]] = row

# Compare variable positions
output_file = "results/tables/substitution_properties.csv"

with open(output_file, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Position",
        "Human AA",
        "Mouse AA",
        "Human Property",
        "Mouse Property",
        "Human Charge",
        "Mouse Charge",
        "Polarity Retained",
        "Charge Retained"
    ])

    for i in range(len(human)):

        human_aa = str(human[i])
        mouse_aa = str(mouse[i])

        if human_aa != mouse_aa:

            human_info = properties[human_aa]
            mouse_info = properties[mouse_aa]

            polarity_same = (
                human_info["Property"] == mouse_info["Property"]
            )

            charge_same = (
                human_info["Charge"] == mouse_info["Charge"]
            )

            writer.writerow([
                i + 1,
                human_aa,
                mouse_aa,
                human_info["Property"],
                mouse_info["Property"],
                human_info["Charge"],
                mouse_info["Charge"],
                polarity_same,
                charge_same
            ])

print("Substitution property analysis completed.")
print("Saved to:", output_file)