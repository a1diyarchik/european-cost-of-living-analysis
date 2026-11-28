
-- European Cost of Living Analytics
-- Author: Aldiyar Nassyrov
-- Source: Eurostat


-- 1. Top 10 countries with the lowest price levels

SELECT
    country,
    price_index
FROM price_levels
WHERE year = 2025
ORDER BY price_index ASC
    LIMIT 10;


-- 2. Top 10 countries by purchasing power

SELECT
    country,
    monthly_net_earnings_eur,
    price_index,
    adjusted_monthly_earnings
FROM affordability
WHERE year = 2025
ORDER BY adjusted_monthly_earnings DESC
    LIMIT 10;


-- 3. Average earnings and price levels by year

SELECT
    year,
    COUNT(*) AS countries,
    ROUND(AVG(price_index), 2) AS avg_price_index,
    ROUND(AVG(monthly_net_earnings_eur), 2) AS avg_salary,
    ROUND(AVG(adjusted_monthly_earnings), 2)
    AS avg_adjusted_salary
FROM affordability
GROUP BY year
ORDER BY year;


-- 4. Countries with prices below the EU average

SELECT
    country,
    price_index,
    monthly_net_earnings_eur,
    adjusted_monthly_earnings
FROM affordability
WHERE year = 2025
  AND price_index < 100
ORDER BY adjusted_monthly_earnings DESC;


-- 5. Price level changes between 2014 and 2025

SELECT
    p1.country,
    p1.price_index AS price_2014,
    p2.price_index AS price_2025,
    ROUND(
            p2.price_index - p1.price_index, 2
    ) AS change_in_index_points
FROM price_levels p1
         JOIN price_levels p2
              ON p1.country_code = p2.country_code
WHERE p1.year = 2014
  AND p2.year = 2025
ORDER BY change_in_index_points DESC;


-- 6. Purchasing power ranking using window function

SELECT
    country,
    adjusted_monthly_earnings,
    DENSE_RANK() OVER (
        ORDER BY adjusted_monthly_earnings DESC
    ) AS purchasing_power_rank
FROM affordability
WHERE year = 2025;


-- 7. Average price index by consumer category

SELECT
    category,
    ROUND(AVG(category_price_index), 2)
                                 AS average_price_index,
    COUNT(DISTINCT country_code) AS countries
FROM consumer_prices
WHERE year = 2025
GROUP BY category
ORDER BY average_price_index DESC;


-- 8. Year-over-year net earnings growth

WITH earnings_history AS (
    SELECT
        country,
    year,
    annual_net_earnings_eur,
    LAG(annual_net_earnings_eur) OVER (
    PARTITION BY country_code
    ORDER BY year
    ) AS previous_earnings,
    LAG(year) OVER (
    PARTITION BY country_code
    ORDER BY year
    ) AS previous_year
FROM net_earnings
    )

SELECT
    country,
    year,
    annual_net_earnings_eur,
    ROUND(
    (annual_net_earnings_eur - previous_earnings)
    * 100.0 / NULLIF(previous_earnings, 0), 2
    ) AS earnings_growth_pct
FROM earnings_history
WHERE year = 2025
  AND previous_year = year - 1
ORDER BY earnings_growth_pct DESC;
