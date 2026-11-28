
import sqlite3
import pandas as pd
from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
DB_DIR = BASE_DIR / "database"

DB_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DB_DIR / "european_economy.db"

# Load processed datasets
prices = pd.read_csv(DATA_DIR / "clean_prices.csv")
earnings = pd.read_csv(DATA_DIR / "clean_earnings.csv")
consumer = pd.read_csv(DATA_DIR / "clean_consumer_prices.csv")
affordability = pd.read_csv(
    DATA_DIR / "european_affordability.csv"
)

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)

# Create database tables
tables = {
    "price_levels": prices,
    "net_earnings": earnings,
    "consumer_prices": consumer,
    "affordability": affordability
}

for name, df in tables.items():
    df.to_sql(
        name,
        conn,
        if_exists="replace",
        index=False
    )

    print(f"Table created: {name} | Rows: {len(df)}")

# Create unique indexes
conn.executescript("""
                   CREATE UNIQUE INDEX IF NOT EXISTS idx_prices
                       ON price_levels(country_code, year);

                   CREATE UNIQUE INDEX IF NOT EXISTS idx_earnings
                       ON net_earnings(country_code, year);

                   CREATE UNIQUE INDEX IF NOT EXISTS idx_consumer
                       ON consumer_prices(country_code, year, category);

                   CREATE UNIQUE INDEX IF NOT EXISTS idx_affordability
                       ON affordability(country_code, year);
                   """)

conn.commit()

# Display database tables
print("\nDatabase tables:")

result = pd.read_sql_query("""
                           SELECT name
                           FROM sqlite_master
                           WHERE type = 'table';
                           """, conn)

print(result.to_string(index=False))

conn.close()

print("\nDatabase created successfully!")
print("Database location:", DB_PATH)
