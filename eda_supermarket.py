import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
print(os.getcwd())

df = pd.read_csv("supermarket_sales.csv")

# Convert date column
df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')

# Basic Info
print("\nFirst 5 Rows:\n", df.head())
print("\nColumns:\n", df.columns)
print("\nMissing Values:\n", df.isnull().sum())

# -------------------------
# EDA VISUALIZATIONS
# -------------------------

# 1. Sales by City
plt.figure()
sns.barplot(x='City', y='Total', data=df)
plt.title("Sales by City")
plt.savefig("sales_by_city.png")
plt.show()

# 2. Sales by Gender
plt.figure()
sns.barplot(x='Gender', y='Total', data=df)
plt.title("Sales by Gender")
plt.savefig("sales_by_gender.png")
plt.show()

# 3. Product Line Count
plt.figure()
sns.countplot(y='Product line', data=df)
plt.title("Product Line Distribution")
plt.savefig("product_line.png")
plt.show()

# 4. Payment Method
plt.figure()
sns.countplot(x='Payment', data=df)
plt.title("Payment Methods")
plt.savefig("payment_methods.png")
plt.show()

# 5. Correlation Heatmap
plt.figure()
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Heatmap")
plt.savefig("correlation.png")
plt.show()

# 6. Daily Sales Trend
daily_sales = df.groupby('Date')['Total'].sum()

plt.figure()
daily_sales.plot(marker='o')
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.savefig("daily_sales.png")
plt.show()

print("\n✅ EDA Completed Successfully!")