import pandas as pd

# Create a sample dataset
data = {
    "Product": ["Laptop", "Tablet", "Phone", "Laptop", "Phone"],
    "Region": ["US", "US", "EU", "EU", "US"],
    "Sales": [1200, 800, 600, 1500, 700]
}

# Load into a DataFrame
df = pd.DataFrame(data)

# Show the first few rows
print("DataFrame:")
print(df.head())

# Group by product and sum sales
print("\nTotal Sales by Product:")
print(df.groupby("Product")["Sales"].sum())

# Filter rows where sales > 1000
print("\nHigh Sales (>1000):")
print(df[df["Sales"] > 1000])

# Add a new calculated column
df["Tax"] = df["Sales"] * 0.1
print("\nDataFrame with Tax column:")
print(df)