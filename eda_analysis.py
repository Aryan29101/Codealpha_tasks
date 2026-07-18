import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. Load the dataset
# ---------------------------------------------------------
df = pd.read_csv("quotes.csv")

print("=" * 60)
print("STEP 1: Explore the data structure")
print("=" * 60)
print(f"\nShape of dataset: {df.shape[0]} rows, {df.shape[1]} columns")
print("\nColumn data types:")
print(df.dtypes)
print("\nFirst 5 rows:")
print(df.head())
print("\nBasic info:")
print(df.info())

# ---------------------------------------------------------
# 2. Ask meaningful questions & explore
# ---------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 2: Meaningful questions about the dataset")
print("=" * 60)

# Q1: Which author has the most quotes?
author_counts = df["author"].value_counts()
print("\nQ1: Which author appears most frequently?")
print(author_counts)

# Q2: What are the most common tags?
all_tags = df["tags"].dropna().str.split(",").explode().str.strip()
tag_counts = all_tags.value_counts().head(10)
print("\nQ2: What are the 10 most common tags?")
print(tag_counts)

# Q3: How long are the quotes (word count)?
df["quote_length"] = df["quote"].str.split().str.len()
print("\nQ3: Quote length statistics (word count):")
print(df["quote_length"].describe())

# ---------------------------------------------------------
# 3. Detect data issues
# ---------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 3: Detect potential data issues")
print("=" * 60)

missing_values = df.isnull().sum()
print("\nMissing values per column:")
print(missing_values)

duplicates = df.duplicated().sum()
print(f"\nDuplicate rows found: {duplicates}")

# ---------------------------------------------------------
# 4. Visualize trends and patterns
# ---------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Chart 1: Top authors by number of quotes
author_counts.head(10).plot(kind="bar", ax=axes[0], color="steelblue")
axes[0].set_title("Top Authors by Number of Quotes")
axes[0].set_xlabel("Author")
axes[0].set_ylabel("Number of Quotes")
axes[0].tick_params(axis="x", rotation=45)

# Chart 2: Distribution of quote length
axes[1].hist(df["quote_length"], bins=10, color="darkorange", edgecolor="black")
axes[1].set_title("Distribution of Quote Length (words)")
axes[1].set_xlabel("Word Count")
axes[1].set_ylabel("Frequency")

plt.tight_layout()
plt.savefig("eda_charts.png", dpi=150)
print("\nCharts saved as 'eda_charts.png'")

print("\n" + "=" * 60)
print("EDA COMPLETE")
print("=" * 60)
