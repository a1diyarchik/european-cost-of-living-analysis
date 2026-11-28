
import sqlite3
import pandas as pd
from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "database" / "european_economy.db"
SQL_PATH = BASE_DIR / "sql" / "analysis.sql"
OUTPUT_DIR = BASE_DIR / "sql" / "results"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Read SQL file
sql_text = SQL_PATH.read_text(encoding="utf-8")

# Separate SQL queries
queries = [
    query.strip()
    for query in sql_text.split(";")
    if query.strip()
]

# Query descriptions
titles = [
    "Lowest Price Levels",
    "Purchasing Power",
    "Annual Economic Trends",
    "Affordable Countries",
    "Price Level Changes",
    "Purchasing Power Ranking",
    "Consumer Category Analysis",
    "Annual Earnings Growth"
]

# Connect to database
conn = sqlite3.connect(DB_PATH)

# Execute SQL queries
for i, query in enumerate(queries):

    print("\n" + "=" * 60)
    print(f"QUERY {i + 1}: {titles[i]}")
    print("=" * 60)

    result = pd.read_sql_query(query, conn)

    print(result.to_string(index=False))

    # Save query results
    filename = f"query_{i + 1:02d}.csv"

    result.to_csv(
        OUTPUT_DIR / filename,
        index=False
    )

    print(f"\nResult saved: {filename}")

conn.close()

print("\nAll SQL queries completed successfully!")
