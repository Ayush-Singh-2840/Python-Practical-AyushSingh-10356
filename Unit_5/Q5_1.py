# Name: Ayush Singh
# ERP / Roll No: 10356
# Section: J
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np
from pathlib import Path

folder = Path(__file__).resolve().parent
data = [
    (101, "2026-12-01", "North", "Electronics", "Mouse", 3, 500),
    (102, "2026-12-02", "South", "Stationery", "Notebook", 10, 60),
    (103, "2026-12-03", "East", "Electronics", "Keyboard", 4, 1200),
    (104, "2026-12-04", "West", "Home", "Lamp", 2, 950),
    (105, "2026-12-05", "North", "Home", "Bottle", np.nan, 300),
    (106, "2026-12-06", "South", "Electronics", "Headphones", 3, 1500),
    (107, "2026-12-07", "East", "Stationery", "Pen", 15, 20),
    (108, "2026-12-08", "West", "Electronics", "Mouse", 5, np.nan),
    (109, "2026-12-09", "North", "Stationery", "Notebook", 8, 60),
    (110, "2026-12-10", None, "Home", "Lamp", 4, 950),
    (111, "2026-12-11", "East", "Home", "Bottle", 6, 300),
    (112, "2026-12-12", "South", "Electronics", "Keyboard", 2, 1200),
    (113, "2026-12-13", "North", "Stationery", "Pen", 20, 20),
    (114, "2026-12-14", "West", "Home", "Bottle", 7, 300),
    (115, "2026-12-15", "North", None, "Mouse", 4, 500)
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data + [data[0], data[2]], columns=columns)
df.to_csv(folder / "sales_raw.csv", index=False)

df = df.drop_duplicates().copy()
df["Date"] = pd.to_datetime(df["Date"])
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category", "Product"]:
    df[col] = df[col].fillna(df[col].mode()[0])

units = df["Units_Sold"]
prices = df["Unit_Price"].sort_index(ascending=False)
df["Total_Sales"] = units * prices

print("Cleaned sales data:\n", df.to_string(index=False))
print("\nSales above 2000 using loc:\n", df.loc[df["Total_Sales"] > 2000].to_string(index=False))
print("\nFirst five rows using iloc:\n", df.iloc[:5].to_string(index=False))

region = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"])
category = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"])
description = df.describe()

print("\nRegion summary:\n", region)
print("\nCategory summary:\n", category)
print("\nDescriptive statistics:\n", description)

df.to_csv(folder / "sales_cleaned.csv", index=False)
region.to_csv(folder / "region_summary.csv")
category.to_csv(folder / "category_summary.csv")
description.to_csv(folder / "sales_statistics.csv")
