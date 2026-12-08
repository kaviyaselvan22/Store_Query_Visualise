
import pandas as pd
import plotly.express as px
import plotly.io as pio

from db_tools import q

# Set default chart style
pio.templates.default = "plotly_white"

# SQL query to load price history from SQLite
HISTORY_SQL = """
    SELECT
        s.name AS source,
        p.name AS product,
        p.rating,
        h.price,
        h.in_stock,
        h.scraped_date
    FROM price_history h
    JOIN products p
        ON p.product_id = h.product_id
    JOIN sources s
        ON s.source_id = p.source_id
"""


def load_history():
    """Load all product prices from the database."""

    df = q(HISTORY_SQL)

    df["scraped_date"] = pd.to_datetime(
        df["scraped_date"]
    )

    return df.sort_values(
        ["source", "product", "scraped_date"]
    ).reset_index(drop=True)


def movers(history):
    """Calculate percentage price change for each product."""

    start = history["scraped_date"].min()
    end = history["scraped_date"].max()

    first_day = history[
        history["scraped_date"] == start
    ][["source", "product", "price"]]

    last_day = history[
        history["scraped_date"] == end
    ][["source", "product", "price"]]

    m = first_day.merge(
        last_day,
        on=["source", "product"],
        suffixes=("_start", "_end")
    )

    m["change_pct"] = (
        (m["price_end"] - m["price_start"])
        / m["price_start"] * 100
    ).round(1)

    return m


def trend_chart(history, source, product, window=3):
    """Chart 1: Product price trend with moving average."""

    # Filter one product
    one = history[
        (history["source"] == source)
        & (history["product"] == product)
    ].copy()

    # Calculate 3-day moving average
    one["moving_avg"] = (
        one["price"].rolling(window).mean()
    )

    # Calculate percentage price change
    change = (
        (one["price"].iloc[-1] - one["price"].iloc[0])
        / one["price"].iloc[0] * 100
    )

    # Create dynamic chart title
    title = (
        f"{product} ({source}): "
        f"{change:+.1f}% price change"
    )

    # Create line chart
    fig = px.line(
        one,
        x="scraped_date",
        y=["price", "moving_avg"],
        markers=True,
        title=title,
        labels={
            "scraped_date": "Date",
            "value": "Price (USD)",
            "variable": "Price Type"
        }
    )

    return fig

def index_chart(history):
    """Chart 2: Average price index by website (first day = 100)."""

    h = history.sort_values("scraped_date").copy()

    # Calculate each product's price index
    first_price = h.groupby(
        ["source", "product"]
    )["price"].transform("first")

    h["price_index"] = (
        h["price"] / first_price * 100
    )

    # Calculate daily average index for each website
    daily = (
        h.groupby(["scraped_date", "source"])["price_index"]
        .mean()
        .round(2)
        .reset_index()
    )

    # Create line chart
    fig = px.line(
        daily,
        x="scraped_date",
        y="price_index",
        color="source",
        markers=True,
        title="Price Index by Website (First Day = 100)",
        labels={
            "scraped_date": "Date",
            "price_index": "Price Index",
            "source": "Website"
        }
    )

    # Add reference line at 100
    fig.add_hline(
        y=100,
        line_dash="dot",
        line_color="grey"
    )

    return fig

def movers_chart(history, top=8):
    """Chart 3: Show the biggest price drops and increases."""

    m = movers(history)

    start = history["scraped_date"].min()
    end = history["scraped_date"].max()

    # Get the biggest price drops and increases
    big = pd.concat([
        m.nsmallest(top, "change_pct"),
        m.nlargest(top, "change_pct")
    ])

    big = big.drop_duplicates(
        ["source", "product"]
    )

    big = big.sort_values("change_pct")

    # Identify price direction
    big["direction"] = big["change_pct"].apply(
        lambda v: "Price drop" if v < 0 else "Price rise"
    )

    # Create shorter product labels
    big["label"] = (
        big["product"].str.slice(0, 38)
        + " ("
        + big["source"]
        + ")"
    )

    # Create horizontal bar chart
    fig = px.bar(
        big,
        x="change_pct",
        y="label",
        orientation="h",
        color="direction",
        color_discrete_map={
            "Price drop": "#2F855A",
            "Price rise": "#C53030"
        },
        title=f"Biggest Price Changes, {start:%d %b} to {end:%d %b}",
        labels={
            "change_pct": "Price Change (%)",
            "label": "Product"
        }
    )

    fig.update_layout(
        legend_title_text="",
        height=600
    )

    return fig

def activity_chart(history):
    """Chart 4: Count products whose prices changed each day."""

    h = history.sort_values(
        ["source", "product", "scraped_date"]
    ).copy()

    # Get the previous day's price
    h["previous"] = (
        h.groupby(["source", "product"])["price"].shift()
    )

    # Check whether the price changed
    h["changed"] = (
        h["previous"].notna()
        & (h["price"] != h["previous"])
    )

    # Count changed products per day and website
    daily = (
        h.groupby(["scraped_date", "source"])["changed"]
        .sum()
        .reset_index(name="products_changed")
    )

    # Create grouped bar chart
    fig = px.bar(
        daily,
        x="scraped_date",
        y="products_changed",
        color="source",
        barmode="group",
        title="Products Whose Price Changed, per Day",
        labels={
            "scraped_date": "Date",
            "products_changed": "Number of Products Changed",
            "source": "Website"
        }
    )

    return fig

