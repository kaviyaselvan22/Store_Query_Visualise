
from charts import load_history, movers

history = load_history()

print("History shape:")
print(history.shape)

print("\nColumn data types:")
print(history.dtypes)

print("\nFirst 3 records:")
print(history.head(3))

m = movers(history)

print("\nThree biggest price reductions:")
print(m.nsmallest(3, "change_pct"))


from charts import trend_chart

# Find the product with the biggest price reduction
top = movers(history).nsmallest(
    1, "change_pct"
).iloc[0]

# Generate Chart 1
fig = trend_chart(
    history,
    top["source"],
    top["product"]
)

# Save chart as HTML
fig.write_html("chart1_trend.html")

# Open chart in browser
fig.show()

print("\nChart 1 created successfully!")

from charts import index_chart

# Create Chart 2
fig = index_chart(history)

# Save chart as HTML
fig.write_html("chart2_index.html")

# Display chart
fig.show()

print("Chart 2 created successfully!")

from charts import movers_chart

# Create Chart 3
fig = movers_chart(history)

# Save chart as HTML
fig.write_html("chart3_movers.html")

# Display chart
fig.show()

print("Chart 3 created successfully!")

from charts import activity_chart

# Create Chart 4
fig = activity_chart(history)

# Save chart as HTML
fig.write_html("chart4_activity.html")

# Display chart
fig.show()

print("Chart 4 created successfully!")

