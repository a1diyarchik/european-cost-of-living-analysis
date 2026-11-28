
import pandas as pd
from pathlib import Path

# Define the data directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

# Load datasets
prices = pd.read_csv(DATA_DIR / "price_levels.csv")
earnings = pd.read_csv(DATA_DIR / "annual_net_earnings.csv")
consumer = pd.read_csv(DATA_DIR / "consumer_price_levels.csv")

# Store datasets
datasets = {
    "Price Level Indices": prices,
    "Annual Net Earnings": earnings,
    "Consumer Price Levels": consumer
}

# Inspect each dataset
for name, df in datasets.items():
    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    print("\nDataset shape:")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:")
    print(df.duplicated().sum())
