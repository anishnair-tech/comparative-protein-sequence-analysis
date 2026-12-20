import csv

# Input files
structure_file = "results/tables/combined_sequence_structure_analysis.csv"
property_file = "results/tables/substitution_properties.csv"

# Output file
output_file = "results/tables/combined_detailed_analysis.csv"

# Read amino acid property data
with open(property_file, "r", newline="") as file:
    property_data = {
        row["Position"]: row
        for row in csv.DictReader(file)
    }

# Read structural data and combine matching positions
with open(structure_file, "r", newline="") as file:
    structure_data = list(csv.DictReader(file))

combined_data = []

for row in structure_data:
    position = row["UniProt_Position"]
    properties = property_data[position]

    combined_row = row.copy()

    for column, value in properties.items():
        if column != "Position":
            combined_row[column.replace(" ", "_")] = value

    combined_data.append(combined_row)

# Write combined results
with open(output_file, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=combined_data[0].keys())
    writer.writeheader()
    writer.writerows(combined_data)

print(f"Combined analysis saved to {output_file}")
print(f"Total substitutions combined: {len(combined_data)}")