
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_context("talk")
sns.set_style("whitegrid")

# Load dataset
try:
    df = pd.read_csv("dataset.csv")
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: dataset.csv not found. Please run generate_data.py first.")
    exit()

# Ensure output directory exists for images if needed, but we'll save in current dir
# 1. Bar Plot: Total Sales by Category
plt.figure(figsize=(10, 6))
category_sales = df.groupby('Category')['Sales'].sum().reset_index()
sns.barplot(x='Category', y='Sales', data=category_sales, palette='viridis')
plt.title('Total Sales by Category')
plt.xlabel('Category')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('bar_plot.png')
print("Saved bar_plot.png")
plt.close()

# 2. Line Chart: Sales Over Time
# Convert Date to datetime object if it's not already (read_csv reads as string)
df['Date'] = pd.to_datetime(df['Date'])
daily_sales = df.groupby('Date')['Sales'].sum().reset_index()

plt.figure(figsize=(12, 6))
sns.lineplot(x='Date', y='Sales', data=daily_sales, marker='o', color='b')
plt.title('Daily Sales Trend')
plt.xlabel('Date')
plt.ylabel('Sales ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('line_chart.png')
print("Saved line_chart.png")
plt.close()

# 3. Scatter Plot: Sales vs. Profit
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Sales', y='Profit', data=df, hue='Category', s=100, alpha=0.7)
plt.title('Sales vs. Profit Relationship')
plt.xlabel('Sales ($)')
plt.ylabel('Profit ($)')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig('scatter_plot.png')
print("Saved scatter_plot.png")
plt.close()

print("All visualizations created successfully.")
