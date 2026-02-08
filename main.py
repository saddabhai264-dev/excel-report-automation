import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("output", exist_ok=True)

# Load CSV
df = pd.read_csv("SuperStore_Orders.csv", encoding="latin1")

# ---------------- CLEANING ----------------

# Normalize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert order date safely
if "order_date" in df.columns:
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Convert sales to numeric
if "sales" in df.columns:
    df["sales"] = pd.to_numeric(df["sales"], errors="coerce")

# Drop rows with missing sales
df = df.dropna(subset=["sales"])

# ---------------- ANALYSIS ----------------

category_summary = (
    df.groupby("category", as_index=False)["sales"]
    .sum()
    .sort_values(by="sales", ascending=False)
)

region_summary = (
    df.groupby("region", as_index=False)["sales"]
    .sum()
    .sort_values(by="sales", ascending=False)
)

# ---------------- VISUALIZATION ----------------

plt.figure(figsize=(10, 6))
plt.bar(category_summary["category"], category_summary["sales"], color="steelblue")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("output/sales_by_category.png")
plt.close()

# ---------------- SAVE TO EXCEL ----------------

with pd.ExcelWriter("output/final_report.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Clean Data", index=False)
    category_summary.to_excel(writer, sheet_name="Sales by Category", index=False)
    region_summary.to_excel(writer, sheet_name="Sales by Region", index=False)

print("✅ Excel report generated successfully!")