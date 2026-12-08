
import pandas as pd

# Create sample laptop data
data = {
    "Product_Name": [
        "Dell Inspiron 15",
        "HP Pavilion 14",
        "Lenovo IdeaPad Slim 3",
        "ASUS Vivobook 15",
        "Acer Aspire 5",
        "Apple MacBook Air M2",
        "Lenovo ThinkPad E14",
        "HP Victus Gaming 15",
        "ASUS TUF Gaming F15",
        "Dell Vostro 3520",
        "Acer Nitro 5",
        "MSI Modern 14",
        "Samsung Galaxy Book 4",
        "Lenovo Yoga Slim 6",
        "HP Envy x360"
    ],

    "Price_USD": [
        599.99, 649.99, 529.99, 579.99, 699.99,
        999.99, 799.99, 899.99, 1099.99, 549.99,
        949.99, 729.99, 849.99, 899.99, 1049.99
    ],

    "Rating": [
        4.2, 4.3, 4.1, 4.4, 4.0,
        4.8, 4.5, 4.4, 4.6, 4.0,
        4.5, 4.2, 4.3, 4.5, 4.6
    ],

    "In_Stock": [
        True, True, True, False, True,
        True, False, True, True, True,
        False, True, True, True, False
    ],

    "Scraped_Date": [
        "2026-12-07"
    ] * 15
}

# Convert data into a DataFrame
df = pd.DataFrame(data)

# Save as CSV
df.to_csv("data/laptops.csv", index=False)

print("Laptop dataset created successfully!")
print("Total laptop records:", len(df))
print("\nFirst 5 records:")
print(df.head())

print("\nCSV file saved inside the data folder.")

