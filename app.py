
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="European Cost of Living Analytics",
    page_icon="🌍",
    layout="wide"
)

# ==========================================
# 2. CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #0E1728;
    color: #E2E8F0;
}

[data-testid="stSidebar"] {
    background-color: #111D30;
}

[data-testid="stMetric"] {
    background-color: #19263B;
    border: 1px solid #29394F;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #5EEAD4;
}

h1, h2, h3 {
    color: #F1F5F9;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOAD DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"


@st.cache_data
def load_data():
    affordability = pd.read_csv(
        DATA_DIR / "european_affordability.csv"
    )

    prices = pd.read_csv(
        DATA_DIR / "clean_prices.csv"
    )

    consumer = pd.read_csv(
        DATA_DIR / "clean_consumer_prices.csv"
    )

    return affordability, prices, consumer


df, prices, consumer = load_data()

# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🌍 Europe Analytics")

st.sidebar.caption(
    "Explore economic indicators across Europe"
)

years = sorted(prices["year"].unique())

selected_year = st.sidebar.selectbox(
    "Select year",
    years,
    index=len(years) - 1
)

countries = sorted(prices["country"].unique())

selected_countries = st.sidebar.multiselect(
    "Select countries",
    countries,
    default=countries
)

st.sidebar.divider()
st.sidebar.markdown("### Data Sources")
st.sidebar.markdown("[Eurostat](https://ec.europa.eu/eurostat)")
st.sidebar.caption("Price levels and annual net earnings")

# Filter datasets
filtered = df[
    (df["year"] == selected_year) &
    (df["country"].isin(selected_countries))
    ].copy()

filtered_prices = prices[
    (prices["year"] == selected_year) &
    (prices["country"].isin(selected_countries))
    ].copy()

filtered_consumer = consumer[
    (consumer["year"] == selected_year) &
    (consumer["country"].isin(selected_countries))
    ].copy()

if filtered_prices.empty:
    st.warning("Please select at least one country with data.")
    st.stop()

# ==========================================
# 5. HEADER
# ==========================================

st.title("🌍 European Cost of Living Analytics")

st.markdown(
    "An interactive analysis of European price levels, "
    "net earnings and purchasing power."
)

st.caption(
    f"Reference year: {selected_year} | "
    "Source: Eurostat | EU price level = 100"
)

st.divider()

# ==========================================
# 6. KEY PERFORMANCE INDICATORS
# ==========================================

col1, col2, col3, col4 = st.columns(4)

avg_price = filtered_prices["price_index"].mean()

col1.metric(
    "Countries with price data",
    filtered_prices["country"].nunique()
)

col2.metric(
    "Average price index",
    f"{avg_price:.2f}"
)

if not filtered.empty:

    avg_salary = filtered[
        "monthly_net_earnings_eur"
    ].mean()

    avg_adjusted = filtered[
        "adjusted_monthly_earnings"
    ].mean()

    col3.metric(
        "Average net monthly salary",
        f"€{avg_salary:,.0f}"
    )

    col4.metric(
        "Price-adjusted monthly earnings",
        f"{avg_adjusted:,.0f}"
    )

else:
    col3.metric("Average net monthly salary", "N/A")
    col4.metric("Price-adjusted monthly earnings", "N/A")

st.caption(
    f"Earnings indicators cover "
    f"{filtered['country_code'].nunique()} countries. "
    "Country averages are unweighted."
)

# ==========================================
# 7. DASHBOARD TABS
# ==========================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🌍 Overview",
    "💶 Income & Purchasing Power",
    "📈 Historical Trends",
    "🛒 Consumer Prices",
    "📋 Data Explorer"
])


def style_chart(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#19263B",
        plot_bgcolor="#19263B",
        font_color="#E2E8F0",
        margin=dict(l=30, r=30, t=60, b=30)
    )

    return fig


# ==========================================
# 8. OVERVIEW TAB
# ==========================================

with tab1:

    st.subheader("European Price Level Map")

    # Convert Eurostat codes to ISO-3 country codes
    iso_codes = {
        "AL": "ALB", "AT": "AUT", "BA": "BIH",
        "BE": "BEL", "BG": "BGR", "CH": "CHE",
        "CY": "CYP", "CZ": "CZE", "DE": "DEU",
        "DK": "DNK", "EE": "EST", "EL": "GRC",
        "GR": "GRC", "ES": "ESP", "FI": "FIN",
        "FR": "FRA", "HR": "HRV", "HU": "HUN",
        "IE": "IRL", "IS": "ISL", "IT": "ITA",
        "LT": "LTU", "LU": "LUX", "LV": "LVA",
        "ME": "MNE", "MK": "MKD", "MT": "MLT",
        "NL": "NLD", "NO": "NOR", "PL": "POL",
        "PT": "PRT", "RO": "ROU", "RS": "SRB",
        "SE": "SWE", "SI": "SVN", "SK": "SVK",
        "TR": "TUR", "UK": "GBR", "GB": "GBR",
        "XK": "XKX", "LI": "LIE"
    }

    map_data = filtered_prices.copy()

    map_data["iso3"] = map_data[
        "country_code"
    ].map(iso_codes)

    fig = px.choropleth(
        map_data,
        locations="iso3",
        color="price_index",
        hover_name="country",
        scope="europe",
        color_continuous_scale="RdYlGn_r",
        color_continuous_midpoint=100,
        labels={"price_index": "Price Level Index"},
        height=550
    )

    fig.update_geos(
        bgcolor="#19263B",
        showframe=False,
        showcoastlines=True,
        landcolor="#334155",
        showland=True
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    st.caption(
        "Green represents relatively lower price levels. "
        "Red represents relatively higher price levels. "
        "Some territories may not be supported by the map."
    )

    st.subheader("Cost of Living Ranking")

    ranking = filtered_prices.sort_values(
        "price_index"
    )

    fig = px.bar(
        ranking,
        x="price_index",
        y="country",
        orientation="h",
        color="price_index",
        color_continuous_scale="RdYlGn_r",
        color_continuous_midpoint=100,
        labels={
            "price_index": "Price Level Index",
            "country": "Country"
        },
        height=max(400, len(ranking) * 25)
    )

    fig.add_vline(
        x=100,
        line_dash="dash",
        annotation_text="EU Average"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )


# ==========================================
# 9. INCOME AND PURCHASING POWER
# ==========================================

with tab2:

    st.subheader("Income and Purchasing Power")

    if filtered.empty:

        st.warning(
            "No matched earnings data for this selection."
        )

    else:

        col1, col2 = st.columns(2)

        with col1:

            salary_ranking = filtered.nlargest(
                15, "monthly_net_earnings_eur"
            ).sort_values("monthly_net_earnings_eur")

            fig = px.bar(
                salary_ranking,
                x="monthly_net_earnings_eur",
                y="country",
                orientation="h",
                title="Top 15 Monthly Net Salaries",
                labels={
                    "monthly_net_earnings_eur": "EUR",
                    "country": "Country"
                },
                color_discrete_sequence=["#38BDF8"],
                height=500
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        with col2:

            power_ranking = filtered.nlargest(
                15, "adjusted_monthly_earnings"
            ).sort_values("adjusted_monthly_earnings")

            fig = px.bar(
                power_ranking,
                x="adjusted_monthly_earnings",
                y="country",
                orientation="h",
                title="Top 15 Price-Adjusted Earnings",
                labels={
                    "adjusted_monthly_earnings":
                        "Price-adjusted earnings",
                    "country": "Country"
                },
                color_discrete_sequence=["#2DD4BF"],
                height=500
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        st.subheader("Income vs Cost of Living")

        correlation = filtered["price_index"].corr(
            filtered["monthly_net_earnings_eur"]
        )

        fig = px.scatter(
            filtered,
            x="price_index",
            y="monthly_net_earnings_eur",
            hover_name="country",
            color="adjusted_monthly_earnings",
            color_continuous_scale="Teal",
            labels={
                "price_index": "Price Level Index",
                "monthly_net_earnings_eur": "Net Salary (EUR)",
                "adjusted_monthly_earnings": "Adjusted Earnings"
            },
            height=500
        )

        fig.update_traces(
            marker=dict(size=12, opacity=0.85)
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

        if pd.notna(correlation):

            st.metric(
                "Pearson Correlation",
                f"{correlation:.3f}"
            )

        st.caption(
            "Correlation does not imply causation. "
            "Price-adjusted earnings represent a relative "
            "purchasing power measure, not disposable savings."
        )


# ==========================================
# 10. HISTORICAL TRENDS
# ==========================================

with tab3:

    st.subheader("Historical Price Level Trends")

    default_countries = [
        country for country in
        ["Italy", "Germany", "Poland",
         "France", "Bulgaria"]
        if country in selected_countries
    ]

    trend_countries = st.multiselect(
        "Countries to compare",
        selected_countries,
        default=default_countries
    )

    trend_data = prices[
        prices["country"].isin(trend_countries)
    ].sort_values("year")

    if not trend_data.empty:

        fig = px.line(
            trend_data,
            x="year",
            y="price_index",
            color="country",
            markers=True,
            title="Relative Price Levels: 2014–2025",
            labels={
                "year": "Year",
                "price_index": "Price Level Index",
                "country": "Country"
            },
            height=500
        )

        fig.add_hline(
            y=100,
            line_dash="dash"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

        st.caption(
            "Changes in relative price indices "
            "are not equivalent to inflation rates."
        )

    earnings_trend = df[
        df["country"].isin(trend_countries)
    ].sort_values("year")

    if not earnings_trend.empty:

        fig = px.line(
            earnings_trend,
            x="year",
            y="monthly_net_earnings_eur",
            color="country",
            markers=True,
            title="Monthly Net Earnings Over Time",
            labels={
                "year": "Year",
                "monthly_net_earnings_eur": "EUR",
                "country": "Country"
            },
            height=500
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ==========================================
# 11. CONSUMER PRICE ANALYSIS
# ==========================================

with tab4:

    st.subheader("Consumer Price Comparison")

    if filtered_consumer.empty:

        st.warning(
            "Consumer category data is unavailable "
            "for this selection. Try years 2022–2025."
        )

    else:

        heatmap_data = filtered_consumer.pivot(
            index="country",
            columns="category",
            values="category_price_index"
        )

        fig = px.imshow(
            heatmap_data,
            text_auto=".0f",
            aspect="auto",
            color_continuous_scale="RdYlGn_r",
            color_continuous_midpoint=100,
            labels={
                "x": "Consumer Category",
                "y": "Country",
                "color": "Price Index"
            },
            height=max(400, len(heatmap_data) * 28)
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

        st.subheader("Compare a Consumer Category")

        categories = sorted(
            filtered_consumer["category"].unique()
        )

        category = st.selectbox(
            "Select category",
            categories
        )

        category_data = filtered_consumer[
            filtered_consumer["category"] == category
            ].sort_values("category_price_index")

        fig = px.bar(
            category_data,
            x="country",
            y="category_price_index",
            color="category_price_index",
            color_continuous_scale="RdYlGn_r",
            color_continuous_midpoint=100,
            labels={
                "country": "Country",
                "category_price_index": "Price Index"
            },
            height=500
        )

        fig.add_hline(y=100, line_dash="dash")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# ==========================================
# 12. DATA EXPLORER
# ==========================================

with tab5:

    st.subheader("Explore the Dataset")

    display_data = filtered[[
        "country",
        "year",
        "price_index",
        "monthly_net_earnings_eur",
        "adjusted_monthly_earnings"
    ]].sort_values(
        "adjusted_monthly_earnings",
        ascending=False
    )

    st.dataframe(
        display_data,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="Download CSV",
        data=display_data.to_csv(index=False),
        file_name=f"european_affordability_{selected_year}.csv",
        mime="text/csv"
    )

    st.markdown("### Methodology")

    st.markdown("""
    - **Price Level Index:** Relative consumer price level,
      where the EU average equals 100.
    - **Monthly Net Earnings:** Annual net earnings divided by 12.
    - **Price-Adjusted Earnings:** Net earnings divided by
      the price level index and multiplied by 100.
    - **Earnings profile:** Single worker without children
      earning 100% of the average wage.
    - **Limitations:** Country coverage varies by year.
      These indicators do not represent actual student budgets.
    """)

# ==========================================
# 13. FOOTER
# ==========================================

st.divider()

st.markdown("""
**European Cost of Living Analytics**

Data Analytics Portfolio Project

Python · Pandas · SQL · SQLite · Plotly · Streamlit

Data provided by Eurostat.
""")
