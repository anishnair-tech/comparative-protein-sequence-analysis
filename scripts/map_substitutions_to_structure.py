import csv
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1

parser = PDBParser(QUIET=True)
structure = parser.get_structure(
    "cytochrome_c",
    "data/raw/human_cytochrome_c_3ZCF.pdb"
)

chain = structure[0]["A"]

with open(
    "results/tables/substitution_properties.csv",
    newline=""
) as file:

    reader = csv.DictReader(file)

    print("UniProt | PDB | Human | Mouse | Structure")

    for row in reader:
        uniprot_pos = int(row["Position"])
        pdb_pos = uniprot_pos - 1

        residue = chain[(" ", pdb_pos, " ")]
        structure_aa = seq1(residue.resname)

        print(
            uniprot_pos,
            pdb_pos,
            row["Human AA"],
            row["Mouse AA"],
            structure_aa,
            sep=" | "
        )