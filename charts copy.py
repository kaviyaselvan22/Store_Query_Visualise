
import pandas as pd
import plotly.express as px
import os

# Create charts folder
os.makedirs("charts", exist_ok=True)

# Load standardised dataset
df = pd.read_csv("output/standardised_data.csv")

# Get the latest available price for each product
df["scraped_date"] = pd.to_datetime(df["scraped_date"])

latest_date = df["scraped_date"].max()

latest_df = df[df["scraped_date"] == latest_date].copy()

# Create interactive bar chart
fig = px.bar(
    latest_df,
    x="product_name",
    y="price",
    color="source",
    title="Product Price Comparison - Computers vs Laptops",
    labels={
        "product_name": "Product Name",
        "price": "Price (USD)",
        "source": "Product Source"
    },
    hover_data=["source", "price"]
)

# Improve chart appearance
fig.update_layout(
    xaxis_tickangle=-45,
    template="plotly_white",
    height=650,
    width=1200
)

# Display chart
fig.show()

# Save interactive chart
fig.write_html("charts/product_price_comparison.html")

print("Chart 1 created successfully!")

 
# ==========================================
# CHART 2: DAILY AVERAGE PRICE TREND
# ==========================================

# Load simulated price history
history_df = pd.read_csv(
    "output/simulated_price_history.csv"
)

# Convert date column
history_df["scraped_date"] = pd.to_datetime(
    history_df["scraped_date"]
)

# Calculate daily average price by source
daily_avg = (
    history_df.groupby(
        ["scraped_date", "source"]
    )["price"]
    .mean()
    .reset_index()
)

# Create interactive line chart
fig2 = px.line(
    daily_avg,
    x="scraped_date",
    y="price",
    color="source",
    markers=True,
    title="Daily Average Product Price Trend",
    labels={
        "scraped_date": "Date",
        "price": "Average Price (USD)",
        "source": "Product Source"
    }
)

# Improve chart appearance
fig2.update_layout(
    template="plotly_white",
    height=600,
    width=1100
)

# Display chart
fig2.show()

# Save chart
fig2.write_html(
    "charts/daily_average_price_trend.html"
)

print("Chart 2 created successfully!")


# ==========================================
# CHART 3: AVERAGE PRICE BY SOURCE
# ==========================================

# Calculate average price for each source
avg_source = (
    df.groupby("source")["price"]
    .mean()
    .reset_index()
)

# Create interactive bar chart
fig3 = px.bar(
    avg_source,
    x="source",
    y="price",
    color="source",
    title="Average Product Price by Source",
    labels={
        "source": "Product Source",
        "price": "Average Price (USD)"
    },
    text_auto=".2f"
)

# Improve chart appearance
fig3.update_layout(
    template="plotly_white",
    height=550,
    width=900,
    showlegend=False
)

# Display chart
fig3.show()

# Save chart
fig3.write_html(
    "charts/average_price_by_source.html"
)

print("Chart 3 created successfully!")


# ==========================================
# CHART 4: BIGGEST PRICE REDUCTIONS
# ==========================================

# Get first and latest prices for each product
price_comparison = (
    history_df.sort_values("scraped_date")
    .groupby(
        ["product_name", "source"]
    )
    .agg(
        first_price=("price", "first"),
        latest_price=("price", "last")
    )
    .reset_index()
)

# Calculate price reduction
price_comparison["price_reduction"] = (
    price_comparison["first_price"]
    - price_comparison["latest_price"]
)

# Select products with price reductions
reductions = price_comparison[
    price_comparison["price_reduction"] > 0
].sort_values(
    "price_reduction",
    ascending=False
).head(10)

# Create interactive bar chart
fig4 = px.bar(
    reductions,
    x="price_reduction",
    y="product_name",
    color="source",
    orientation="h",
    title="Top 10 Products with Biggest Price Reductions",
    labels={
        "product_name": "Product Name",
        "price_reduction": "Price Reduction (USD)",
        "source": "Product Source"
    }
)

# Improve chart appearance
fig4.update_layout(
    template="plotly_white",
    height=650,
    width=1100,
    yaxis={"categoryorder": "total ascending"}
)

# Display chart
fig4.show()

# Save chart
fig4.write_html(
    "charts/biggest_price_reductions.html"
)

print("Chart 4 created successfully!")
