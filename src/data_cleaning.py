
import pandas as pd
from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Load raw datasets
prices = pd.read_csv(RAW_DIR / "price_levels.csv")
earnings = pd.read_csv(RAW_DIR / "annual_net_earnings.csv")
consumer = pd.read_csv(RAW_DIR / "consumer_price_levels.csv")

# Exclude non-European countries and regional aggregates
excluded_regions = [
    "US", "JP", "EU27_2020", "EU15", "EU28",
    "EA19", "EA20", "EA21", "CPC1"
]

# Common column names
common_columns = {
    "geo": "country_code",
    "Geopolitical entity (reporting)": "country",
    "TIME_PERIOD": "year",
    "OBS_FLAG": "status_flag"
}

# ==========================================
# 1. CLEAN PRICE LEVEL DATA
# ==========================================

prices = prices[
    (prices["indic_ppp"] == "PLI_EU27_2020") &
    (prices["ppp_cat18"] == "E011")
    ].copy()

prices = prices.rename(columns={
    **common_columns,
    "OBS_VALUE": "price_index"
})

prices = prices[
    ["country_code", "country", "year",
     "price_index", "status_flag"]
]

# ==========================================
# 2. CLEAN ANNUAL NET EARNINGS
# ==========================================

earnings = earnings[
    (earnings["currency"] == "EUR") &
    (earnings["estruct"] == "NET") &
    (earnings["ecase"] == "P1_NCH_AW100")
    ].copy()

earnings = earnings.rename(columns={
    **common_columns,
    "OBS_VALUE": "annual_net_earnings_eur"
})

earnings = earnings[
    ["country_code", "country", "year",
     "annual_net_earnings_eur", "status_flag"]
]

# ==========================================
# 3. CLEAN CONSUMER PRICE LEVELS
# ==========================================

categories = {
    "A0101": "Food and beverages",
    "A0103": "Clothing and footwear",
    "A0104": "Housing and utilities",
    "A0107": "Transport",
    "A0111": "Restaurants and accommodation"
}

consumer = consumer[
    (consumer["indic_ppp"] == "PLI_EU27_2020") &
    (consumer["ppp_cat18"].isin(categories))
    ].copy()

consumer["category"] = consumer["ppp_cat18"].map(categories)

consumer = consumer.rename(columns={
    **common_columns,
    "OBS_VALUE": "category_price_index"
})

consumer = consumer[
    ["country_code", "country", "year",
     "category", "category_price_index", "status_flag"]
]

# ==========================================
# 4. COMMON DATA CLEANING
# ==========================================

def clean_dataset(df, value_column):
    df = df[
        ~df["country_code"].isin(excluded_regions)
    ].copy()

    df = df[df["year"].between(2014, 2025)]

    df = df.dropna(subset=[
        "country_code", "country", "year", value_column
    ])

    df = df.drop_duplicates()

    return df.sort_values(
        ["country", "year"]
    ).reset_index(drop=True)


prices = clean_dataset(prices, "price_index")

earnings = clean_dataset(
    earnings, "annual_net_earnings_eur"
)

consumer = clean_dataset(
    consumer, "category_price_index"
)

# ==========================================
# 5. SAVE PROCESSED DATASETS
# ==========================================

prices.to_csv(
    PROCESSED_DIR / "clean_prices.csv", index=False
)

earnings.to_csv(
    PROCESSED_DIR / "clean_earnings.csv", index=False
)

consumer.to_csv(
    PROCESSED_DIR / "clean_consumer_prices.csv", index=False
)

# ==========================================
# 6. DISPLAY RESULTS
# ==========================================

datasets = {
    "Price Levels": prices,
    "Annual Net Earnings": earnings,
    "Consumer Prices": consumer
}

for name, df in datasets.items():
    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)
    print("Shape:", df.shape)
    print("Countries:", df["country_code"].nunique())
    print("Year range:", df["year"].min(), "-", df["year"].max())
    print("Duplicate rows:", df.duplicated().sum())
    print("\nFirst 5 rows:")
    print(df.head().to_string(index=False))

print("\nData cleaning completed successfully!")
print("Processed datasets saved to:", PROCESSED_DIR)
