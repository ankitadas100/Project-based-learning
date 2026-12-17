
import pandas as pd

# Load Mobile Sales Dataset
df = pd.read_excel("Dataset/mobile_sales.xlsx", sheet_name="Sales")

# Basic cleaning
df["Brands"] = df["Brands"].astype(str).str.strip()
df["Mobile"] = df["Mobile"].astype(str).str.strip()
df["Models"] = df["Models"].astype(str).str.strip()

# Convert columns into numeric values
for col in ["Selling Price", "Original Price", "Discount",
            "Rating", "Storage"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["Memory"] = pd.to_numeric(df["Memory"], errors="coerce")

print("=" * 60)
print("       MOBILE SALES DATA ANALYSIS")
print("=" * 60)


# QUESTION 1: Brand with highest number of mobile models

print("\nQ1. BRAND WITH MOST MOBILE MODELS")

result = df.groupby("Brands")["Models"].nunique()

print(result.sort_values(ascending=False).head(10))


# QUESTION 2: Top 10 mobile models by selling price

print("\nQ2. TOP 10 MOBILE MODELS BY SELLING PRICE")

result = df.groupby("Mobile").agg(
    Selling_Price=("Selling Price", "max")
)

print(result.sort_values(
    "Selling_Price", ascending=False
).head(10))


# QUESTION 3: Average selling price for each brand

print("\nQ3. AVERAGE SELLING PRICE BY BRAND")

result = df.groupby("Brands")["Selling Price"].mean()

print(result.sort_values(ascending=False))


# QUESTION 4: Brand with highest average discount

print("\nQ4. HIGHEST AVERAGE DISCOUNT")

result = df.groupby("Brands")["Discount"].mean()

print(result.sort_values(ascending=False).head(10))


# QUESTION 5: Highest average customer rating
# Compare average selling prices

print("\nQ5. BRAND WITH HIGHEST CUSTOMER RATING")

result = df.groupby("Brands").agg(
    Average_Rating=("Rating", "mean"),
    Average_Price=("Selling Price", "mean")
)

print(result.sort_values(
    "Average_Rating", ascending=False
))


# QUESTION 6: Storage capacity vs average selling price

print("\nQ6. STORAGE CAPACITY AND SELLING PRICE")

result = df.groupby("Storage").agg(
    Total_Models=("Mobile", "size"),
    Average_Price=("Selling Price", "mean"),
    Average_Rating=("Rating", "mean")
)

# Show storage options with at least 20 records
result = result[result["Total_Models"] >= 20]

print(result.sort_values("Storage"))


# QUESTION 7: Highest discount amount and percentage

print("\nQ7. TOP 10 MOBILE DISCOUNTS")

df["Discount_Percentage"] = (
    df["Discount"] / df["Original Price"].replace(0, float("nan"))
) * 100

result = df.sort_values(
    "Discount", ascending=False
)

print(result[
    ["Mobile", "Original Price", "Selling Price",
     "Discount", "Discount_Percentage"]
].head(10))


# QUESTION 8: Best memory and storage combination

print("\nQ8. BEST MEMORY AND STORAGE COMBINATION")

result = df.groupby(["Memory", "Storage"]).agg(
    Average_Price=("Selling Price", "mean"),
    Average_Rating=("Rating", "mean"),
    Total_Models=("Mobile", "size")
).reset_index()

# Consider combinations with at least 5 records
result = result[result["Total_Models"] >= 5].copy()

# Normalize price and rating
price_min = result["Average_Price"].min()
price_max = result["Average_Price"].max()

rating_min = result["Average_Rating"].min()
rating_max = result["Average_Rating"].max()

if price_max != price_min:
    result["Price_Score"] = (
        (result["Average_Price"] - price_min) /
        (price_max - price_min)
    )
else:
    result["Price_Score"] = 0

if rating_max != rating_min:
    result["Rating_Score"] = (
        (result["Average_Rating"] - rating_min) /
        (rating_max - rating_min)
    )
else:
    result["Rating_Score"] = 0

# 50% price and 50% rating
result["Balance_Score"] = (
    0.5 * (1 - result["Price_Score"]) +
    0.5 * result["Rating_Score"]
)

print(result.sort_values(
    "Balance_Score", ascending=False
).head(10))


# QUESTION 9: Top 10 best value for money mobiles

print("\nQ9. TOP 10 BEST VALUE FOR MONEY MOBILES")

df["Discount_Percentage"] = (
    df["Discount"] / df["Original Price"].replace(0, float("nan"))
) * 100

result = df.dropna(
    subset=["Selling Price", "Discount_Percentage",
            "Memory", "Storage", "Rating"]
).copy()

# Normalize each factor
features = [
    "Selling Price",
    "Discount_Percentage",
    "Storage",
    "Memory",
    "Rating"
]

for col in features:
    minimum = result[col].min()
    maximum = result[col].max()

    if maximum != minimum:
        result[col + "_N"] = (
            (result[col] - minimum) /
            (maximum - minimum)
        )
    else:
        result[col + "_N"] = 0

# Value for money scoring system
result["Value_Score"] = 100 * (
    0.25 * (1 - result["Selling Price_N"]) +
    0.20 * result["Discount_Percentage_N"] +
    0.20 * result["Storage_N"] +
    0.15 * result["Memory_N"] +
    0.20 * result["Rating_N"]
)

print(result.sort_values(
    "Value_Score", ascending=False
)[[
    "Mobile", "Selling Price", "Discount_Percentage",
    "Memory", "Storage", "Rating", "Value_Score"
]].head(10))


# QUESTION 10: Factors determining Good Product

print("\nQ10. GOOD PRODUCT ANALYSIS")

if "Good Product" in df.columns:
    print("Good Product column found.")

    # Analyze numerical factors
    print(df.groupby("Good Product")[
        ["Selling Price", "Discount", "Rating",
         "Memory", "Storage"]
    ].mean())

else:
    print("Good Product column is not available.")
    print("A Good Product classification or definition")
    print("must be provided before this analysis.")


# END OF PROGRAM

print("\n" + "=" * 60)
print("       ALL MOBILE SALES QUESTIONS COMPLETED")
print("=" * 60)
