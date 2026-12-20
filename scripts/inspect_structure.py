from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1

pdb_file = "data/raw/human_cytochrome_c_3ZCF.pdb"

parser = PDBParser(QUIET=True)
structure = parser.get_structure("cytochrome_c", pdb_file)

model = structure[0]

for chain in model:
    residues = [
        residue for residue in chain
        if residue.id[0] == " " and residue.has_id("CA")
    ]

    sequence = "".join(
        seq1(residue.resname) for residue in residues
    )

    print(f"\nChain: {chain.id}")
    print(f"Residues: {len(residues)}")
    print(f"Sequence: {sequence}")
    print(f"First residue ID: {residues[0].id}")
    print(f"Last residue ID: {residues[-1].id}")