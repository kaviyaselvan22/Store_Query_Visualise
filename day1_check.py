import pandas as pd

from db_tools import q


# Expected data sources
SITES = ["Computers", "Laptops"]


# Load the standardised dataset
real_data = pd.read_csv(
    "output/standardised_data.csv"
)


# Check 1: Verify the number of sources
sources_in_db = q(
    "SELECT COUNT(*) AS n FROM sources"
).loc[0, "n"]

assert sources_in_db == len(SITES), (
    "The number of websites in the database is wrong"
)

print("Source count check passed!")


# Check 2: Verify every product has price history
orphans = q("""
    SELECT COUNT(*) AS n
    FROM products p
    WHERE NOT EXISTS (
        SELECT 1
        FROM price_history h
        WHERE h.product_id = p.product_id
    )
""").loc[0, "n"]

assert orphans == 0, (
    "Some products have no price history"
)

print("Product history check passed!")


# Check 3: Compare latest database prices
for source in SITES:

    real = real_data[
        real_data["source"] == source
    ][["product_name", "price"]]

    in_db = q("""
        SELECT
            p.name AS product_name,
            h.price AS db_price
        FROM price_history h
        JOIN products p
            ON p.product_id = h.product_id
        JOIN sources s
            ON s.source_id = p.source_id
        WHERE s.name = ?
        AND h.scraped_date = (
            SELECT MAX(scraped_date)
            FROM price_history
        )
    """, params=(source,))

    check = real.merge(
        in_db,
        on="product_name"
    )

    assert len(check) == len(real), (
        f"{source}: Some products are missing"
    )

    assert (
        (check["price"] - check["db_price"]).abs() < 0.01
    ).all(), (
        f"{source}: Prices do not match"
    )

    print(
        source,
        "matches your snapshot:",
        len(check),
        "products"
    )


print("\nDay 1 checks passed!")