import json

from charts import (
    load_history,
    movers,
    trend_chart,
    index_chart,
    movers_chart,
    activity_chart
)

from insights import (
    compute_facts,
    facts_to_text
)
# Load historical data
history = load_history()

# Calculate automated insights
facts = compute_facts(history)

# Generate readable summary
summary = facts_to_text(facts)

# Save JSON facts
with open("facts.json", "w", encoding="utf-8") as file:
    json.dump(facts, file, indent=4)

# Save text summary
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write(summary)

# Create the four charts
top = movers(history).nsmallest(
    1, "change_pct"
).iloc[0]

fig1 = trend_chart(
    history,
    top["source"],
    top["product"]
)

fig2 = index_chart(history)

fig3 = movers_chart(history)

fig4 = activity_chart(history)

# Convert charts into HTML
chart1 = fig1.to_html(full_html=False, include_plotlyjs="cdn")
chart2 = fig2.to_html(full_html=False, include_plotlyjs=False)
chart3 = fig3.to_html(full_html=False, include_plotlyjs=False)
chart4 = fig4.to_html(full_html=False, include_plotlyjs=False)

# Create HTML report
html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Store Price Analysis Report</title>

    <meta charset="UTF-8">

    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f6f9;
            margin: 30px;
            color: #333;
        }}

        .container {{
            max-width: 1200px;
            margin: auto;
        }}

        h1 {{
            text-align: center;
            color: #1f3c88;
        }}

        h2 {{
            color: #1f3c88;
            border-bottom: 2px solid #ddd;
            padding-bottom: 8px;
        }}

        .section {{
            background: white;
            padding: 20px;
            margin-bottom: 25px;
            border-radius: 10px;
        }}

        pre {{
            white-space: pre-wrap;
            font-size: 15px;
            line-height: 1.6;
        }}

        .footer {{
            text-align: center;
            color: #777;
            padding: 20px;
        }}
    </style>
</head>

<body>

<div class="container">

    <h1>Store Price Analysis Dashboard</h1>

    <div class="section">
        <h2>Project Overview</h2>

        <p>
            This report analyses product prices from
            Computers and Laptops datasets.
        </p>

        <p>
            Observation Period:
            {facts['start_date']} to {facts['end_date']}
        </p>

        <p>
            Total Observation Days:
            {facts['total_days']}
        </p>

        <p>
            Total Historical Records:
            {facts['total_records']}
        </p>
    </div>

    <div class="section">
        <h2>Automated Insights</h2>

        <pre>{summary}</pre>
    </div>

    <div class="section">
        <h2>Chart 1 - Product Price Trend</h2>
        {chart1}
    </div>

    <div class="section">
        <h2>Chart 2 - Website Price Index</h2>
        {chart2}
    </div>

    <div class="section">
        <h2>Chart 3 - Biggest Price Changes</h2>
        {chart3}
    </div>

    <div class="section">
        <h2>Chart 4 - Daily Price Activity</h2>
        {chart4}
    </div>

    <div class="footer">
        <p>Store, Query and Visualise Price Data</p>
        <p>Historical prices are simulated for practice.</p>
    </div>

</div>

</body>
</html>
"""

# Save final HTML report
with open("report.html", "w", encoding="utf-8") as file:
    file.write(html)

print("Final report generated successfully!")
print("File created: report.html")
print("File created: summary.txt")
print("File created: facts.json")