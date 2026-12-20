import csv
import numpy as np
from Bio.PDB import PDBParser

parser = PDBParser(QUIET=True)
structure = parser.get_structure(
    "cytochrome_c",
    "data/raw/human_cytochrome_c_3ZCF.pdb"
)

chain = structure[0]["A"]

heme = chain[("H_HEC", 105, " ")]
heme_atoms = [
    atom for atom in heme
    if atom.element not in ("H", "D")
]

results = []

with open(
    "results/tables/substitution_properties.csv",
    newline=""
) as file:

    for row in csv.DictReader(file):

        uniprot_pos = int(row["Position"])
        pdb_pos = uniprot_pos - 1

        residue = chain[(" ", pdb_pos, " ")]

        residue_atoms = [
            atom for atom in residue
            if atom.element not in ("H", "D")
        ]

        distances = [
            (
                np.linalg.norm(a.coord - b.coord),
                a.name,
                b.name
            )
            for a in residue_atoms
            for b in heme_atoms
        ]

        minimum = min(distances)

        results.append([
            uniprot_pos,
            pdb_pos,
            row["Human AA"],
            row["Mouse AA"],
            round(minimum[0], 2),
            minimum[1],
            minimum[2]
        ])

output = "results/tables/heme_distances.csv"

with open(output, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "UniProt Position",
        "PDB Position",
        "Human AA",
        "Mouse AA",
        "Minimum Distance (Angstrom)",
        "Residue Atom",
        "Heme Atom"
    ])
    writer.writerows(results)

print("Heme distance analysis completed.")
print("Saved to:", output)