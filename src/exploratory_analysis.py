
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from scipy.stats import pearsonr

# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "visualizations"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load processed datasets
df = pd.read_csv(DATA_DIR / "european_affordability.csv")
prices = pd.read_csv(DATA_DIR / "clean_prices.csv")
consumer = pd.read_csv(DATA_DIR / "clean_consumer_prices.csv")

# Visualization settings
sns.set_theme(style="whitegrid", palette="muted")

plt.rcParams["figure.dpi"] = 150
plt.rcParams["axes.titlesize"] = 16
plt.rcParams["axes.labelsize"] = 12

# Select latest available year
latest_year = df["year"].max()
latest = df[df["year"] == latest_year].copy()

# Save visualization
def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        OUTPUT_DIR / filename,
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()
    print(f"Chart saved: {filename}")


# ==========================================
# 1. COST OF LIVING RANKING
# ==========================================

price_latest = prices[
    prices["year"] == latest_year
    ].sort_values("price_index")

plt.figure(figsize=(12, 11))

colors = [
    "#2A9D8F" if value < 100 else "#E76F51"
    for value in price_latest["price_index"]
]

plt.barh(
    price_latest["country"],
    price_latest["price_index"],
    color=colors
)

plt.axvline(
    100,
    color="black",
    linestyle="--",
    label="EU Average = 100"
)

plt.title(f"Cost of Living Across Europe ({latest_year})")
plt.xlabel("Price Level Index")
plt.ylabel("Country")
plt.legend()

save_chart("01_cost_of_living.png")


# ==========================================
# 2. MONTHLY NET EARNINGS
# ==========================================

salary_data = latest.sort_values(
    "monthly_net_earnings_eur"
)

plt.figure(figsize=(12, 10))

plt.barh(
    salary_data["country"],
    salary_data["monthly_net_earnings_eur"],
    color="#457B9D"
)

plt.title(f"Monthly Net Earnings in Europe ({latest_year})")
plt.xlabel("Monthly Net Earnings (EUR)")
plt.ylabel("Country")

save_chart("02_monthly_earnings.png")


# ==========================================
# 3. PURCHASING POWER COMPARISON
# ==========================================

top_countries = latest.nlargest(
    10, "adjusted_monthly_earnings"
)

comparison = top_countries[[
    "country",
    "monthly_net_earnings_eur",
    "adjusted_monthly_earnings"
]].set_index("country")

comparison = comparison.rename(columns={
    "monthly_net_earnings_eur": "Nominal earnings",
    "adjusted_monthly_earnings": "Price-adjusted earnings"
})

comparison.sort_values(
    "Price-adjusted earnings"
).plot(
    kind="barh",
    figsize=(12, 7),
    color=["#457B9D", "#2A9D8F"]
)

plt.title(f"Nominal vs Price-Adjusted Earnings ({latest_year})")
plt.xlabel("Monthly Earnings")
plt.ylabel("Country")

save_chart("03_purchasing_power.png")


# ==========================================
# 4. HISTORICAL PRICE LEVEL TRENDS
# ==========================================

selected_countries = [
    "Italy",
    "Germany",
    "Poland",
    "France",
    "Switzerland",
    "Bulgaria"
]

trend = prices[
    prices["country"].isin(selected_countries)
]

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=trend,
    x="year",
    y="price_index",
    hue="country",
    marker="o"
)

plt.axhline(
    100,
    color="gray",
    linestyle="--"
)

plt.title("European Price Level Trends (2014–2025)")
plt.xlabel("Year")
plt.ylabel("Price Level Index")
plt.legend(title="Country")

save_chart("04_price_trends.png")


# ==========================================
# 5. INCOME VS COST OF LIVING
# ==========================================

plt.figure(figsize=(11, 7))

sns.regplot(
    data=latest,
    x="price_index",
    y="monthly_net_earnings_eur",
    scatter_kws={
        "s": 80,
        "alpha": 0.8
    },
    line_kws={"color": "#E76F51"}
)

correlation, p_value = pearsonr(
    latest["price_index"],
    latest["monthly_net_earnings_eur"]
)

# Label selected countries
for _, row in latest.iterrows():
    if row["country"] in [
        "Italy", "Germany", "Poland",
        "Luxembourg", "Bulgaria",
        "Switzerland", "Denmark"
    ]:
        plt.annotate(
            row["country"],
            (
                row["price_index"],
                row["monthly_net_earnings_eur"]
            ),
            fontsize=9,
            xytext=(5, 5),
            textcoords="offset points"
        )

plt.title(
    f"Income vs Cost of Living ({latest_year})\n"
    f"Pearson correlation: {correlation:.3f}"
)

plt.xlabel("Price Level Index")
plt.ylabel("Monthly Net Earnings (EUR)")

save_chart("05_income_vs_prices.png")


# ==========================================
# 6. CONSUMER PRICE HEATMAP
# ==========================================

consumer_latest = consumer[
    consumer["year"] == latest_year
    ]

heatmap_data = consumer_latest.pivot(
    index="country",
    columns="category",
    values="category_price_index"
)

plt.figure(figsize=(12, 13))

sns.heatmap(
    heatmap_data,
    annot=True,
    fmt=".0f",
    cmap="RdYlGn_r",
    center=100,
    linewidths=0.5,
    cbar_kws={"label": "Price Level Index"}
)

plt.title(f"Consumer Price Comparison ({latest_year})")
plt.xlabel("Consumer Category")
plt.ylabel("Country")
plt.xticks(rotation=30, ha="right")

save_chart("06_consumer_heatmap.png")


# ==========================================
# 7. STATISTICAL SUMMARY
# ==========================================

print("\n" + "=" * 60)
print("EXPLORATORY DATA ANALYSIS RESULTS")
print("=" * 60)

print("\nDescriptive statistics:")

print(latest[[
    "price_index",
    "monthly_net_earnings_eur",
    "adjusted_monthly_earnings"
]].describe().round(2))

print("\nPearson correlation:", round(correlation, 4))
print("P-value:", f"{p_value:.6g}")

print("\nCountry coverage:")
print("Countries with price data:", len(price_latest))
print("Countries with matched earnings:", len(latest))

print("\nEDA completed successfully!")
print("Visualizations saved to:", OUTPUT_DIR)
