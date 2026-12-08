
import pandas as pd
import numpy as np

def simulate_history(snapshot, days=14, seed=1):

    rng = np.random.default_rng(seed)

    history = []

    today = pd.Timestamp.today().normalize()

    dates = pd.date_range(
        end=today,
        periods=days
    )

    for _, product in snapshot.iterrows():

        original_price = product["price"]

        for i, current_date in enumerate(dates):

            if i == days - 1:
                price = original_price

            else:
                change = rng.uniform(-0.05, 0.05)

                price = original_price * (1 + change)

            history.append({
                "source": product["source"],
                "product_name": product["product_name"],
                "price": round(price, 2),
                "rating": product["rating"],
                "in_stock": product["in_stock"],
                "scraped_date": current_date.date()
            })

    return pd.DataFrame(history)


# Load standardised dataset
df = pd.read_csv("output/standardised_data.csv")

# Generate simulated history
history_df = simulate_history(df, days=14)

# Create output folder
import os
os.makedirs("output", exist_ok=True)

# Save historical data
history_df.to_csv(
    "output/simulated_price_history.csv",
    index=False
)

print("========== PRICE HISTORY CREATED ==========")

print("Total records:", len(history_df))

print("\nFirst 10 records:")
print(history_df.head(10))

print("\nUnique dates:", history_df["scraped_date"].nunique())

print("\nFile saved: output/simulated_price_history.csv")
