import json

from charts import load_history, movers

def compute_facts(history, threshold=10):
    """Calculate important facts from historical price data."""

    # Get first and last observation dates
    start_date = history["scraped_date"].min()
    end_date = history["scraped_date"].max()

    total_days = history["scraped_date"].nunique()

    # Get first-day and last-day product records
    first_day = history[
        history["scraped_date"] == start_date
    ].copy()

    last_day = history[
        history["scraped_date"] == end_date
    ].copy()

    # Calculate product counts and average prices
    source_summary = (
        last_day.groupby("source")
        .agg(
            total_products=("product", "nunique"),
            average_price=("price", "mean")
        )
        .round(2)
        .reset_index()
    )

    # Calculate price changes between first and last day
    changes = movers(history)

    # Count significant price drops and increases
    price_drops = changes[
        changes["change_pct"] <= -threshold
    ]

    price_rises = changes[
        changes["change_pct"] >= threshold
    ]

    # Identify new and removed products
    first_products = set(
        zip(first_day["source"], first_day["product"])
    )

    last_products = set(
        zip(last_day["source"], last_day["product"])
    )

    new_products = last_products - first_products
    removed_products = first_products - last_products

    # Identify the biggest price reduction
    biggest_drop = changes.sort_values(
        "change_pct"
    ).iloc[0]

    facts = {
        "start_date": start_date.strftime("%Y-%m-%d"),
        "end_date": end_date.strftime("%Y-%m-%d"),
        "total_days": int(total_days),
        "total_records": int(len(history)),

        "source_summary": source_summary.to_dict(
            orient="records"
        ),

        "threshold_percent": threshold,
        "price_drops": int(len(price_drops)),
        "price_rises": int(len(price_rises)),

        "new_products": len(new_products),
        "removed_products": len(removed_products),

        "biggest_drop": {
            "source": str(biggest_drop["source"]),
            "product": str(biggest_drop["product"]),
            "change_pct": float(biggest_drop["change_pct"])
        }
    }

    return facts

def facts_to_text(facts):
    """Convert calculated facts into readable text."""

    lines = []

    lines.append("STORE PRICE ANALYSIS REPORT")
    lines.append("=" * 40)

    lines.append(
        f"Observation Period: {facts['start_date']} "
        f"to {facts['end_date']}"
    )

    lines.append(
        f"Total Observation Days: {facts['total_days']}"
    )

    lines.append(
        f"Total Historical Records: {facts['total_records']}"
    )

    lines.append("\nWEBSITE SUMMARY")
    lines.append("-" * 40)

    for source in facts["source_summary"]:

        lines.append(
            f"{source['source']}: "
            f"{source['total_products']} products, "
            f"Average Price: ${source['average_price']:.2f}"
        )

    lines.append("\nPRICE MOVEMENTS")
    lines.append("-" * 40)

    lines.append(
        f"Price drops of at least {facts['threshold_percent']}%: "
        f"{facts['price_drops']}"
    )

    lines.append(
        f"Price increases of at least {facts['threshold_percent']}%: "
        f"{facts['price_rises']}"
    )

    lines.append(
        f"New Products: {facts['new_products']}"
    )

    lines.append(
        f"Removed Products: {facts['removed_products']}"
    )

    drop = facts["biggest_drop"]

    lines.append("\nBIGGEST PRICE REDUCTION")
    lines.append("-" * 40)

    lines.append(
        f"Product: {drop['product']}"
    )

    lines.append(
        f"Website: {drop['source']}"
    )

    lines.append(
        f"Price Change: {drop['change_pct']:.1f}%"
    )

    return "\n".join(lines)

if __name__ == "__main__":

    # Load historical data
    history = load_history()

    # Calculate insights
    facts = compute_facts(history)

    # Display JSON output
    print("\n========== JSON FACTS ==========")

    print(
        json.dumps(
            facts,
            indent=4
        )
    )

    # Convert facts into readable text
    summary = facts_to_text(facts)

    print("\n========== TEXT SUMMARY ==========")

    print(summary)

    # Save JSON file
    with open("facts.json", "w", encoding="utf-8") as file:
        json.dump(facts, file, indent=4)

    # Save text file
    with open("summary.txt", "w", encoding="utf-8") as file:
        file.write(summary)

    print("\nInsights generated successfully!")