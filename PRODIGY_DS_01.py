import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

df = pd.read_csv("c:\\Users\\acer\\Downloads\\population_data.csv")
print("Dataset loaded successfully! Shape:", df.shape)

plt.figure(figsize=(10, 5))

sns.histplot(
    data=df,
    x="Age",
    bins=20,
    kde=True,
    color="skyblue",
    edgecolor="black"
)

plt.title("Distribution of Ages in the Sample Population", fontsize=14, fontweight="bold")
plt.xlabel("Age (Years)", fontsize=12)
plt.ylabel("Frequency (Count)", fontsize=12)

plt.tight_layout()
plt.savefig("age_distribution_histogram.png", dpi=300)
plt.show()

plt.figure(figsize=(8, 5))

gender_counts = df["Gender"].value_counts()

sns.barplot(
    x=gender_counts.index,
    y=gender_counts.values,
    hue=gender_counts.index,
    palette="pastel",
    legend=False
)

plt.title("Gender Breakdown within the Population", fontsize=14, fontweight="bold")
plt.xlabel("Gender Category", fontsize=12)
plt.ylabel("Total Count", fontsize=12)

for i, count in enumerate(gender_counts.values):
    plt.text(i, count + 5, str(count), ha="center", fontweight="bold")

plt.tight_layout()
plt.savefig("gender_distribution_bar_chart.png", dpi=300)
plt.show()