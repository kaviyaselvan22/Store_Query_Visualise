# Store, Query and Visualise Price Data

## 1. Project Overview

This project collects, stores, analyses and visualises product price information from Computers and Laptops datasets.

Python, Pandas, SQLite and Plotly are used to process the data, perform SQL queries, calculate price movements and create interactive visualisations.

The project also generates automated insights and an HTML report.

**Note:** Historical prices in this project are simulated for practice and do not represent actual historical market prices.

## 2. Technologies Used

- Python
- Pandas
- NumPy
- SQLite
- Plotly
- VS Code

## 3. Datasets Used

Two datasets are used in this project:

| Dataset | Number of Products | Description |
|---|---:|---|
| Computers | 23 | Product information collected from a static e-commerce test website |
| Laptops | 15 | Laptop product information from the laptop dataset |

**Total Products:** 38

## 4. Data Processing

The project follows these steps:

1. Collect product information.
2. Clean and standardise the datasets.
3. Combine the datasets into a common format.
4. Generate simulated 14-day price history.
5. Store the data in an SQLite database.
6. Execute SQL queries.
7. Create interactive Plotly charts.
8. Generate automated insights.
9. Create the final HTML report.

## 5. Database Structure

The SQLite database is named `prices.db`.

It contains three tables:

### Sources

Stores information about the data sources.

### Products

Stores product details and connects products to their respective sources.

### Price History

Stores product prices and stock information across observation dates.

**Database relationship:**

- One source can have multiple products.
- One product can have multiple price-history records.

## 6. Interactive Visualisations

Four interactive charts were created using Plotly.

### Chart 1 – Product Price Trend

Shows the price movement of a selected product over the observation period. A moving average helps identify the overall trend.

### Chart 2 – Website Price Index

Compares average product price levels across websites. The first observation day is set to an index value of 100.

### Chart 3 – Biggest Price Changes

Highlights products with the largest price reductions and price increases.

Green represents price reductions, while red represents price increases.

### Chart 4 – Daily Price Activity

Shows the number of products whose prices changed each day for each website.

## 7. Automated Insights

The analysis covers 14 observation days, from 24 November 2026 to 7 December 2026.

| Metric | Result |
|---|---:|
| Total historical records | 532 |
| Computers products | 23 |
| Laptops products | 15 |
| Computers average price | $821.24 |
| Laptops average price | $792.66 |
| Price drops of at least 10% | 0 |
| Price rises of at least 10% | 0 |
| New products | 0 |
| Removed products | 0 |
| Biggest price reduction | -4.7% |

The biggest price reduction was observed for an Asus VivoBook product in the Computers dataset.

## 8. Generated Files

Important project output files:

- `output/standardised_data.csv`
- `prices.db`
- `facts.json`
- `summary.txt`
- `takeaways.txt`
- `chart1_trend.html`
- `chart2_index.html`
- `chart3_movers.html`
- `chart4_activity.html`
- `report.html`

## 9. Problems Encountered and Solutions

| Problem | Solution |
|---|---|
| Different datasets had different column structures | Standardised the columns into a common format |
| Product data needed to be combined | Used Pandas to combine the datasets |
| Historical price information was not available | Generated simulated price history for practice |
| Data needed to be stored and queried | Created an SQLite database with three related tables |
| Charts needed to be interactive | Used Plotly to create interactive HTML charts |
| Insights needed to be generated automatically | Created Python functions to calculate facts and summaries |

## 10. How to Run the Project

Open the project folder in VS Code and activate the virtual environment.

On Windows Command Prompt:

```bash
venv\Scripts\activate.bat
```

Install dependencies if they are not already installed:

```bash
pip install pandas numpy plotly
```

Run the Python scripts in the appropriate order:

```bash
python standardise.py
python price_history.py
python build_db.py
python sql_practice.py
python try_charts.py
python insights.py
python make_report.py
```

Open `report.html` in a web browser to view the final interactive report.

## 11. Conclusion

This project demonstrates how Python can be used to collect, clean, standardise, store, query and visualise product price data.

It combines data processing, SQL analysis, interactive visualisation and automated reporting in one workflow.