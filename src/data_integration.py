
import pandas as pd
from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Load cleaned datasets
prices = pd.read_csv(DATA_DIR / "clean_prices.csv")
earnings = pd.read_csv(DATA_DIR / "clean_earnings.csv")

# Rename observation flags
prices = prices.rename(columns={
    "status_flag": "price_status_flag"
})

earnings = earnings.rename(columns={
    "status_flag": "earnings_status_flag"
})

# Merge datasets by country code and year
merged = pd.merge(
    prices,
    earnings.drop(columns=["country"]),
    on=["country_code", "year"],
    how="inner",
    validate="one_to_one"
)

# Check that price indices are positive
if (merged["price_index"] <= 0).any():
    raise ValueError("Invalid price index detected.")

# Calculate monthly net earnings
merged["monthly_net_earnings_eur"] = (
        merged["annual_net_earnings_eur"] / 12
)

# Calculate price-adjusted annual earnings
merged["adjusted_annual_earnings"] = (
        merged["annual_net_earnings_eur"]
        / merged["price_index"] * 100
)

# Calculate price-adjusted monthly earnings
merged["adjusted_monthly_earnings"] = (
        merged["adjusted_annual_earnings"] / 12
)

# Calculate price difference from the EU average
merged["price_difference_eu_pct"] = (
        merged["price_index"] - 100
)

# Round calculated values
numeric_columns = [
    "monthly_net_earnings_eur",
    "adjusted_annual_earnings",
    "adjusted_monthly_earnings",
    "price_difference_eu_pct"
]

merged[numeric_columns] = merged[numeric_columns].round(2)

# Sort data
merged = merged.sort_values(
    ["country", "year"]
).reset_index(drop=True)

# Save integrated dataset
output_path = DATA_DIR / "european_affordability.csv"
merged.to_csv(output_path, index=False)

# Display dataset information
print("=" * 60)
print("EUROPEAN AFFORDABILITY DATASET")
print("=" * 60)

print("Shape:", merged.shape)
print("Countries:", merged["country_code"].nunique())
print("Year range:", merged["year"].min(),
      "-", merged["year"].max())
print("Duplicate rows:", merged.duplicated().sum())

# Display merged data
print("\nFirst 5 rows:")
print(merged.head().to_string(index=False))

# Select the latest available year
latest_year = merged["year"].max()
latest_data = merged[merged["year"] == latest_year]

# Top 5 most affordable countries by adjusted earnings
top_affordable = latest_data.nlargest(
    5, "adjusted_monthly_earnings"
)

print(f"\nTOP 5 COUNTRIES BY ADJUSTED EARNINGS ({latest_year})")

print(top_affordable[[
    "country",
    "price_index",
    "monthly_net_earnings_eur",
    "adjusted_monthly_earnings"
]].to_string(index=False))

# Top 5 countries with the lowest price levels
cheapest = latest_data.nsmallest(5, "price_index")

print(f"\nTOP 5 COUNTRIES WITH LOWEST PRICES ({latest_year})")

print(cheapest[[
    "country",
    "price_index"
]].to_string(index=False))

print("\nData integration completed successfully!")
print("File saved to:", output_path)
