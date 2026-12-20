import csv
import matplotlib.pyplot as plt

positions = []
conservation = []

# Read conservation data
with open("results/tables/conservation_analysis.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:
        positions.append(int(row["Position"]))
        conservation.append(
            float(row["Conservation Percentage"])
        )

# Create plot
plt.figure(figsize=(14, 5))

plt.plot(positions, conservation, marker="o", markersize=3)

plt.xlabel("Amino Acid Position")
plt.ylabel("Conservation (%)")
plt.title("Cytochrome c — Position-wise Conservation")

plt.ylim(0, 105)
plt.grid(True, alpha=0.3)

plt.tight_layout()

# Save figure
plt.savefig(
    "results/figures/cytochrome_c_conservation.png",
    dpi=300
)

plt.show()

print("Plot saved successfully.")