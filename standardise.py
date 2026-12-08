
import pandas as pd
from datetime import date
import os

# Dataset configuration
SITES = {
    "Computers": {
        "file": "data/computers.csv",
        "source_name": "Computers"
    },
    "Laptops": {
        "file": "data/laptops.csv",
        "source_name": "Laptops"
    }
}


def standardise_data(config):

    source_name = config["source_name"]
    file_path = config["file"]

    print(f"\nProcessing {source_name} dataset...")

    df = pd.read_csv(file_path)

    standard_df = pd.DataFrame()

    # Assign source name
    standard_df["source"] = [source_name] * len(df)

    # Product name
    standard_df["product_name"] = df["Product_Name"]

    # Price
    standard_df["price"] = pd.to_numeric(
        df["Price_USD"], errors="coerce"
    )

    # Rating
    if "Rating" in df.columns:
        standard_df["rating"] = pd.to_numeric(
            df["Rating"], errors="coerce"
        )
    else:
        standard_df["rating"] = pd.NA

    # Stock status
    if "In_Stock" in df.columns:
        standard_df["in_stock"] = df["In_Stock"]
    else:
        standard_df["in_stock"] = pd.NA

    # Scraped date
    if "Scraped_Date" in df.columns:
        standard_df["scraped_date"] = pd.to_datetime(
            df["Scraped_Date"], errors="coerce"
        ).dt.date
    else:
        standard_df["scraped_date"] = date.today()

    # Clean product names
    standard_df["product_name"] = (
        standard_df["product_name"].astype("string").str.strip()
    )

    # Remove missing names and prices
    standard_df = standard_df.dropna(
        subset=["product_name", "price"]
    )

    # Remove invalid prices
    standard_df = standard_df[standard_df["price"] > 0]

    # Remove duplicate product names
    standard_df = standard_df.drop_duplicates(
        subset=["product_name"]
    )

    print("Records after cleaning:", len(standard_df))
    print("Source assigned:", standard_df["source"].unique())

    return standard_df


# Process datasets
all_datasets = []

for config in SITES.values():

    cleaned_df = standardise_data(config)

    all_datasets.append(cleaned_df)


# Combine datasets
final_df = pd.concat(all_datasets, ignore_index=True)

# Create output folder
os.makedirs("output", exist_ok=True)

# Save standardised data
final_df.to_csv(
    "output/standardised_data.csv",
    index=False
)

print("\n========== STANDARDISATION COMPLETED ==========")
print("Total records:", len(final_df))

print("\nFirst 10 records:")
print(final_df.head(10))

print("\nMissing values:")
print(final_df.isnull().sum())

print("\nFile saved: output/standardised_data.csv")
