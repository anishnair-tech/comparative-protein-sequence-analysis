from Bio import SeqIO

# Load the three protein sequences
human = SeqIO.read("data/raw/human_cytochrome_c.fasta", "fasta")
chimp = SeqIO.read("data/raw/chimpanzee_cytochrome_c.fasta", "fasta")
mouse = SeqIO.read("data/raw/mouse_cytochrome_c.fasta", "fasta")


def compare_sequences(seq1, seq2, name1, name2):

    if len(seq1) != len(seq2):
        print("Sequences have different lengths. Alignment is needed.")
        return

    differences = []

    for i in range(len(seq1)):
        if seq1[i] != seq2[i]:
            differences.append(
                (i + 1, seq1[i], seq2[i])
            )

    identity = (
        (len(seq1) - len(differences)) / len(seq1)
    ) * 100

    print(f"\n{name1} vs {name2}")
    print("Identical positions:", len(seq1) - len(differences))
    print("Different positions:", len(differences))
    print(f"Sequence identity: {identity:.2f}%")

    print("Substitutions:")

    for position, aa1, aa2 in differences:
        print(f"Position {position}: {aa1} -> {aa2}")


compare_sequences(
    human.seq, chimp.seq,
    "Human", "Chimpanzee"
)

compare_sequences(
    human.seq, mouse.seq,
    "Human", "Mouse"
)