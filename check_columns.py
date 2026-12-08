
import pandas as pd

files = [
    "data/computers.csv",
    "data/laptops.csv"
]

for file in files:
    df = pd.read_csv(file)

    print("\n================================")
    print("FILE:", file)
    print("================================")

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nFirst 3 Records:")
    print(df.head(3))

    print("\nData Types:")
    print(df.dtypes)
