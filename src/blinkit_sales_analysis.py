
# BlinkIT Grocery Sales Analysis
# A simple student-level Python project using Pandas and Matplotlib.

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Project paths
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(PROJECT_DIR, "data", "BlinkIT_Grocery_Data.xlsx")
OUTPUT_DIR = os.path.join(PROJECT_DIR, "outputs", "charts")

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(os.path.join(PROJECT_DIR, "outputs"), exist_ok=True)


# 1. Load the data
df = pd.read_excel(DATA_PATH)

print("Dataset shape:", df.shape)

print("\nFirst five rows:")
print(df.head())

# Check required columns
required_columns = [
    "Item Fat Content",
    "Item Identifier",
    "Item Type",
    "Outlet Establishment Year",
    "Outlet Identifier",
    "Outlet Location Type",
    "Outlet Size",
    "Outlet Type",
    "Item Visibility",
    "Item Weight",
    "Sales",
    "Rating"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing required columns: {missing_columns}")


# 2. Check data quality
print("\n--- DATA QUALITY CHECK ---")

print("\nMissing values before cleaning:")
print(df.isnull().sum())

duplicate_count = df.duplicated().sum()

print("\nDuplicate rows before cleaning:", duplicate_count)


# 3. Remove exact duplicate rows
df = df.drop_duplicates().copy()

print("Duplicate rows removed:", duplicate_count)


# 4. Standardize text values
for column in df.columns:
    if pd.api.types.is_string_dtype(df[column].dtype):
        df[column] = df[column].str.strip()

# Standardize Item Fat Content labels
df["Item Fat Content"] = df["Item Fat Content"].replace({
    "LF": "Low Fat",
    "low fat": "Low Fat",
    "reg": "Regular"
})

print("\nStandardized Item Fat Content values:")
print(df["Item Fat Content"].value_counts())


# 5. Handle missing values
print("\nMissing Item Weight values before filling:",
      df["Item Weight"].isnull().sum())

# Fill missing item weights using the median
df["Item Weight"] = df["Item Weight"].fillna(
    df["Item Weight"].median()
)

print("\nMissing values after cleaning:")
print(df.isnull().sum())


# 6. Detect unusually high or low numerical values using IQR
# Unusual values are reported, not automatically deleted.

print("\n--- OUTLIER CHECK ---")

outlier_columns = [
    "Item Weight",
    "Item Visibility",
    "Sales"
]

for column in outlier_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\n{column}")
    print("Lower limit:", round(lower_limit, 2))
    print("Upper limit:", round(upper_limit, 2))
    print("Unusual values found:", len(outliers))

print("\nRows and columns after cleaning:", df.shape)


# 7. Basic business summary
print("\n--- OVERALL SUMMARY ---")

print("Total sales:", round(df["Sales"].sum(), 2))
print("Average sales per record:", round(df["Sales"].mean(), 2))
print("Average rating:", round(df["Rating"].mean(), 2))
print("Unique items:", df["Item Identifier"].nunique())
print("Number of outlets:", df["Outlet Identifier"].nunique())


# 8. Analyze factors related to sales
print("\n--- SALES FACTOR ANALYSIS ---")

# Use only numerical columns that actually exist in the dataset.
numeric_columns = [
    "Item Weight",
    "Item Visibility",
    "Sales",
    "Rating",
    "Outlet Establishment Year"
]

correlation = df[numeric_columns].corr()

print("\nCorrelation with Sales:")
print(correlation["Sales"].sort_values(ascending=False))

# Visualize correlation
plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Between Numerical Variables")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "sales_factor_correlation.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# 9. Compare sales across outlet characteristics
outlet_factors = [
    "Outlet Type",
    "Outlet Size",
    "Outlet Location Type"
]

for factor in outlet_factors:

    result = df.groupby(factor)["Sales"].mean().sort_values(
        ascending=False
    )

    print(f"\nAverage sales by {factor}:")
    print(result)


# Compare average sales by rating
rating_sales = df.groupby("Rating")["Sales"].mean()

print("\nAverage sales by customer rating:")
print(rating_sales)


# 10. Sales by product category
sales_by_item = df.groupby("Item Type")["Sales"].sum().sort_values(
    ascending=False
)

print("\nSales by item type:")
print(sales_by_item)

sales_by_item.plot(
    kind="bar",
    figsize=(10, 5),
    title="Total Sales by Item Type"
)

plt.xlabel("Item Type")
plt.ylabel("Sales")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "sales_by_item_type.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# 11. Sales by outlet type
sales_by_outlet = df.groupby("Outlet Type")["Sales"].sum().sort_values(
    ascending=False
)

print("\nSales by outlet type:")
print(sales_by_outlet)

sales_by_outlet.plot(
    kind="bar",
    figsize=(9, 5),
    title="Total Sales by Outlet Type"
)

plt.xlabel("Outlet Type")
plt.ylabel("Sales")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "sales_by_outlet_type.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# 12. Sales by location
sales_by_location = df.groupby(
    "Outlet Location Type"
)["Sales"].sum().sort_values(ascending=False)

print("\nSales by outlet location:")
print(sales_by_location)

sales_by_location.plot(
    kind="bar",
    figsize=(8, 5),
    title="Total Sales by Outlet Location"
)

plt.xlabel("Location Type")
plt.ylabel("Sales")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "sales_by_location.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# 13. Sales by outlet establishment year
sales_by_year = df.groupby(
    "Outlet Establishment Year"
)["Sales"].sum().sort_index()

sales_by_year.plot(
    kind="line",
    marker="o",
    figsize=(8, 5),
    title="Total Sales by Outlet Establishment Year"
)

plt.xlabel("Establishment Year")
plt.ylabel("Sales")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "sales_by_establishment_year.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# 14. Sales by fat content
sales_by_fat = df.groupby(
    "Item Fat Content"
)["Sales"].sum().sort_values(ascending=False)

print("\nSales by fat content:")
print(sales_by_fat)

sales_by_fat.plot(
    kind="bar",
    figsize=(8, 5),
    title="Sales by Item Fat Content"
)

plt.xlabel("Fat Content")
plt.ylabel("Sales")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "sales_by_fat_content.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# 15. Save summary tables
sales_by_item.rename("Total Sales").to_csv(
    os.path.join(PROJECT_DIR, "outputs", "sales_by_item_type.csv")
)

sales_by_outlet.rename("Total Sales").to_csv(
    os.path.join(PROJECT_DIR, "outputs", "sales_by_outlet_type.csv")
)

sales_by_location.rename("Total Sales").to_csv(
    os.path.join(PROJECT_DIR, "outputs", "sales_by_location.csv")
)


# 16. Final message
print("\n" + "=" * 55)
print("BLINKIT GROCERY SALES ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 55)

print("\nAll six charts are saved in:")
print(OUTPUT_DIR)

print("\nSummary CSV files are saved in:")
print(os.path.join(PROJECT_DIR, "outputs"))
