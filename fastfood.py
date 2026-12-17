
import pandas as pd

# Load Fast Food Dataset
df = pd.read_csv("Dataset/fastfood (1).csv")

# Clean text columns
df["restaurant"] = df["restaurant"].str.strip()
df["item"] = df["item"].str.strip()
df["salad"] = df["salad"].str.strip()

# Convert nutritional columns into numeric values
numeric_cols = [
    "calories", "total_fat", "sat_fat",
    "trans_fat", "cholesterol", "sodium",
    "total_carb", "fiber", "sugar",
    "protein", "vit_a", "vit_c", "calcium"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("=" * 65)
print("             FAST FOOD DATA ANALYSIS")
print("=" * 65)


# QUESTION 1: Restaurant with highest number of food items

print("\nQ1. RESTAURANT WITH MOST FOOD ITEMS")

result = df.groupby("restaurant")["item"].nunique()

print(result.sort_values(ascending=False))


# QUESTION 2: Top 10 food items with highest calories

print("\nQ2. TOP 10 FOOD ITEMS WITH HIGHEST CALORIES")

result = df.sort_values(
    "calories", ascending=False
)

print(result[
    ["restaurant", "item", "calories"]
].head(10).to_string(index=False))


# QUESTION 3: Average calories for each restaurant

print("\nQ3. AVERAGE CALORIES BY RESTAURANT")

result = df.groupby("restaurant")["calories"].mean()

print(result.sort_values(ascending=False).round(2))


# QUESTION 4: Restaurant with highest average protein

print("\nQ4. HIGHEST AVERAGE PROTEIN CONTENT")

result = df.groupby("restaurant")["protein"].mean()

print(result.sort_values(ascending=False).round(2))


# QUESTION 5: Restaurant with highest and lowest average fat

print("\nQ5. HIGHEST AND LOWEST AVERAGE TOTAL FAT")

result = df.groupby("restaurant")["total_fat"].mean()

print(result.sort_values(ascending=False).round(2))

print("\nHighest average fat:")
print(result.idxmax(), round(result.max(), 2))

print("\nLowest average fat:")
print(result.idxmin(), round(result.min(), 2))


# QUESTION 6: Top 10 food items with highest sugar

print("\nQ6. TOP 10 FOOD ITEMS WITH HIGHEST SUGAR")

result = df.sort_values("sugar", ascending=False)

print(result[
    ["restaurant", "item", "sugar", "calories"]
].head(10).to_string(index=False))


# QUESTION 7: Salad vs Other food comparison

print("\nQ7. SALAD VS OTHER FOOD COMPARISON")

if df["salad"].nunique() > 1:

    result = df.groupby("salad").agg(
        Average_Calories=("calories", "mean"),
        Average_Fat=("total_fat", "mean"),
        Average_Carbs=("total_carb", "mean"),
        Average_Protein=("protein", "mean")
    )

    print(result.round(2))

else:
    print("Cannot compare Salad and Other.")
    print("Dataset contains only this category:")
    print(df["salad"].unique())


# QUESTION 8: Best restaurant based on low calories
# and high protein

print("\nQ8. BEST LOW-CALORIE AND HIGH-PROTEIN RESTAURANT")

result = df.groupby("restaurant").agg(
    Average_Calories=("calories", "mean"),
    Average_Protein=("protein", "mean")
)

# Normalize calories and protein

cal_min = result["Average_Calories"].min()
cal_max = result["Average_Calories"].max()

pro_min = result["Average_Protein"].min()
pro_max = result["Average_Protein"].max()

if cal_max != cal_min:
    result["Calorie_Score"] = (
        (result["Average_Calories"] - cal_min) /
        (cal_max - cal_min)
    )
else:
    result["Calorie_Score"] = 0

if pro_max != pro_min:
    result["Protein_Score"] = (
        (result["Average_Protein"] - pro_min) /
        (pro_max - pro_min)
    )
else:
    result["Protein_Score"] = 0

# 50% low calories and 50% high protein

result["Health_Score"] = 100 * (
    0.5 * (1 - result["Calorie_Score"]) +
    0.5 * result["Protein_Score"]
)

print(result.sort_values(
    "Health_Score", ascending=False
).round(2))


# QUESTION 9: Top 10 least healthy food items
# Create Health Risk Score

print("\nQ9. TOP 10 FOOD ITEMS BY HEALTH RISK SCORE")

risk_columns = [
    "calories", "total_fat", "sat_fat",
    "trans_fat", "cholesterol", "sodium"
]

result = df.dropna(subset=risk_columns).copy()

# Normalize all risk factors

for col in risk_columns:

    minimum = result[col].min()
    maximum = result[col].max()

    if maximum != minimum:
        result[col + "_N"] = (
            (result[col] - minimum) /
            (maximum - minimum)
        )
    else:
        result[col + "_N"] = 0

# Equal weight for all six factors

normalized_columns = [col + "_N" for col in risk_columns]

result["Health_Risk_Score"] = (
    result[normalized_columns].mean(axis=1) * 100
)

print(result.sort_values(
    "Health_Risk_Score", ascending=False
)[[
    "restaurant", "item", "calories",
    "total_fat", "sat_fat", "trans_fat",
    "cholesterol", "sodium", "Health_Risk_Score"
]].head(10).round(2).to_string(index=False))


# QUESTION 10: Healthiest overall restaurant
# Create our own scoring system

print("\nQ10. HEALTHIEST OVERALL RESTAURANT")

health_columns = [
    "calories", "total_fat", "sugar", "sodium",
    "fiber", "protein", "vit_a", "vit_c", "calcium"
]

result = df.groupby("restaurant")[health_columns].mean()

# Normalize each nutritional factor

for col in health_columns:

    minimum = result[col].min()
    maximum = result[col].max()

    if maximum != minimum:
        result[col + "_N"] = (
            (result[col] - minimum) /
            (maximum - minimum)
        )
    else:
        result[col + "_N"] = 0

# Lower calories, fat, sugar and sodium are preferred.
# Higher fiber, protein and vitamins are preferred.

positive_factors = [
    "fiber", "protein", "vit_a", "vit_c", "calcium"
]

negative_factors = [
    "calories", "total_fat", "sugar", "sodium"
]

positive_scores = result[
    [col + "_N" for col in positive_factors]
].mean(axis=1)

negative_scores = 1 - result[
    [col + "_N" for col in negative_factors]
].mean(axis=1)

# Equal weight for positive and negative factors

result["Overall_Health_Score"] = (
    (positive_scores + negative_scores) / 2
) * 100

print(result[
    ["Overall_Health_Score"]
].sort_values(
    "Overall_Health_Score", ascending=False
).round(2))


# END OF PROGRAM

print("\n" + "=" * 65)
print("          ALL FAST FOOD QUESTIONS COMPLETED")
print("=" * 65)
