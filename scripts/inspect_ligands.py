from Bio.PDB import PDBParser

parser = PDBParser(QUIET=True)

structure = parser.get_structure(
    "cytochrome_c",
    "data/raw/human_cytochrome_c_3ZCF.pdb"
)

chain = structure[0]["A"]

for residue in chain:
    if residue.id[0] != " ":
        print(
            "Residue name:", residue.resname,
            "| ID:", residue.id,
            "| Atoms:", len(residue)
        )