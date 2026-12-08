
from db_tools import q

# C1: Count products per source
print("\n========== C1: PRODUCTS PER SOURCE ==========")

sql1 = """
SELECT
    sources.name AS source,
    COUNT(products.product_id) AS total_products
FROM sources
JOIN products
    ON sources.source_id = products.source_id
GROUP BY sources.name;
"""

result1 = q(sql1)
print(result1)


# C2: Get the latest price of each product
print("\n========== C2: LATEST PRODUCT PRICES ==========")

sql2 = """
SELECT
    products.name AS product_name,
    sources.name AS source,
    price_history.price,
    price_history.scraped_date
FROM price_history
JOIN products
    ON price_history.product_id = products.product_id
JOIN sources
    ON products.source_id = sources.source_id
WHERE price_history.scraped_date = (
    SELECT MAX(ph.scraped_date)
    FROM price_history AS ph
    WHERE ph.product_id = price_history.product_id
)
ORDER BY products.name;
"""

result2 = q(sql2)
print(result2.head(10))


# C3: Get price history for one product
print("\n========== C3: PRODUCT PRICE HISTORY ==========")

product_name = "Packard 255 G2"

sql3 = """
SELECT
    products.name AS product_name,
    price_history.price,
    price_history.scraped_date
FROM products
JOIN price_history
    ON products.product_id = price_history.product_id
WHERE products.name = ?
ORDER BY price_history.scraped_date;
"""

result3 = q(sql3, (product_name,))
print(result3)


# C4: Average daily price per source
print("\n========== C4: DAILY AVERAGE PRICE ==========")

sql4 = """
SELECT
    sources.name AS source,
    price_history.scraped_date,
    ROUND(AVG(price_history.price), 2) AS average_price
FROM price_history
JOIN products
    ON price_history.product_id = products.product_id
JOIN sources
    ON products.source_id = sources.source_id
GROUP BY
    sources.name,
    price_history.scraped_date
ORDER BY
    price_history.scraped_date,
    sources.name;
"""

result4 = q(sql4)
print(result4.head(20))


# C5: Compare first-day and last-day prices

print("\n========== C5: PRICE CHANGE COMPARISON ==========")

# Get all available dates
dates_df = q("""
SELECT DISTINCT scraped_date
FROM price_history
ORDER BY scraped_date
""")

dates = dates_df["scraped_date"].tolist()

first_day = dates[0]
last_day = dates[-1]

print("Comparing:", first_day, "and", last_day)

sql5 = """
SELECT
    s.name AS source,
    p.name AS product,
    a.price AS old_price,
    b.price AS new_price,
    ROUND(
        (b.price - a.price) / a.price * 100, 2
    ) AS change_pct
FROM price_history a
JOIN price_history b
    ON b.product_id = a.product_id
JOIN products p
    ON p.product_id = a.product_id
JOIN sources s
    ON s.source_id = p.source_id
WHERE a.scraped_date = ?
AND b.scraped_date = ?
ORDER BY change_pct
LIMIT 8;
"""

result5 = q(sql5, params=(first_day, last_day))

print(result5)


# C6: Find new products

print("\n========== C6: NEW PRODUCTS ==========")

# Find the latest five products first seen after day one
new_products = q("""
    SELECT
        s.name AS source,
        p.name AS product,
        MIN(h.scraped_date) AS first_seen
    FROM products p
    JOIN sources s
        ON s.source_id = p.source_id
    JOIN price_history h
        ON h.product_id = p.product_id
    GROUP BY s.name, p.name
    HAVING MIN(h.scraped_date) > (
        SELECT MIN(scraped_date)
        FROM price_history
    )
    ORDER BY first_seen DESC
    LIMIT 5
""")

print("\nLatest new products:")
print(new_products)


# Count all new products
how_many = q("""
    SELECT COUNT(*) AS new_products
    FROM (
        SELECT p.product_id
        FROM products p
        JOIN price_history h
            ON h.product_id = p.product_id
        GROUP BY p.product_id
        HAVING MIN(h.scraped_date) > (
            SELECT MIN(scraped_date)
            FROM price_history
        )
    )
""")

print("\nTotal new products:")
print(how_many)



# C7: Four assignment questions

# C7.1: Count out-of-stock products in Computers
print("\n========== C7.1: OUT OF STOCK PRODUCTS ==========")

sql7_1 = """
SELECT
    s.name AS source,
    COUNT(*) AS total_products,
    COUNT(p.product_id) FILTER (
        WHERE h.in_stock = 0
    ) AS out_of_stock,
    COUNT(h.in_stock) AS products_with_stock_data
FROM products p
JOIN sources s ON s.source_id = p.source_id
JOIN price_history h ON h.product_id = p.product_id
WHERE s.name = 'Computers'
AND h.scraped_date = (
    SELECT MAX(scraped_date) FROM price_history
)
GROUP BY s.name;
"""

print(q(sql7_1))


# C7.2: Find the five cheapest products
print("\n========== C7.2: FIVE CHEAPEST PRODUCTS ==========")

sql7_2 = """
SELECT
    s.name AS source,
    p.name AS product,
    h.price
FROM products p
JOIN sources s ON s.source_id = p.source_id
JOIN price_history h ON h.product_id = p.product_id
WHERE h.scraped_date = (
    SELECT MAX(scraped_date) FROM price_history
)
ORDER BY h.price ASC
LIMIT 5;
"""

print(q(sql7_2))


# C7.3: Minimum, maximum and average price per source
print("\n========== C7.3: PRICE SUMMARY BY SOURCE ==========")

sql7_3 = """
SELECT
    s.name AS source,
    ROUND(MIN(h.price), 2) AS minimum_price,
    ROUND(MAX(h.price), 2) AS maximum_price,
    ROUND(AVG(h.price), 2) AS average_price
FROM products p
JOIN sources s ON s.source_id = p.source_id
JOIN price_history h ON h.product_id = p.product_id
WHERE h.scraped_date = (
    SELECT MAX(scraped_date) FROM price_history
)
GROUP BY s.name;
"""

print(q(sql7_3))


# C7.4: Find products with price increases above 15%
print("\n========== C7.4: PRICE INCREASES ABOVE 15% ==========")

sql7_4 = """
SELECT
    s.name AS source,
    p.name AS product,
    ROUND(a.price, 2) AS first_price,
    ROUND(b.price, 2) AS latest_price,
    ROUND(
        (b.price - a.price) / a.price * 100, 2
    ) AS change_pct
FROM price_history a
JOIN price_history b
    ON b.product_id = a.product_id
JOIN products p
    ON p.product_id = a.product_id
JOIN sources s
    ON s.source_id = p.source_id
WHERE a.scraped_date = (
    SELECT MIN(scraped_date) FROM price_history
)
AND b.scraped_date = (
    SELECT MAX(scraped_date) FROM price_history
)
AND b.price > a.price * 1.15
ORDER BY change_pct DESC;
"""

print(q(sql7_4))


print("\n========== SQL PRACTICE COMPLETED ==========")
