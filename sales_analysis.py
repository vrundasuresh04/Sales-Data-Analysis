import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/sales_data.csv")

# Display first 5 rows
print("First 5 rows:")
print(df.head())

# Basic info
print("\nDataset Info:")
print(df.info())

# Data Cleaning
df.dropna(inplace=True)

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Create Month column
df['Month'] = df['Date'].dt.month

# Total Revenue
total_revenue = df['Revenue'].sum()
print(f"\nTotal Revenue: {total_revenue}")

# Monthly Sales Trend
monthly_sales = df.groupby('Month')['Revenue'].sum()

plt.figure()
monthly_sales.plot(kind='line')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()

# Product-wise Revenue
product_sales = df.groupby('Product')['Revenue'].sum()

plt.figure()
product_sales.plot(kind='bar')
plt.title("Product-wise Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.show()

print("\nAnalysis Completed Successfully!")