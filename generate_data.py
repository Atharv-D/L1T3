
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Seed for reproducibility
np.random.seed(42)
random.seed(42)

# Generate synthetic data
num_rows = 100
categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Books', 'Sports']
dates = [datetime(2023, 1, 1) + timedelta(days=i) for i in range(num_rows)]

data = {
    'Date': dates,
    'Category': [random.choice(categories) for _ in range(num_rows)],
    'Sales': np.random.normal(loc=200, scale=50, size=num_rows).round(2),
    'Profit': np.random.normal(loc=50, scale=20, size=num_rows).round(2),
    'Units Sold': np.random.randint(1, 20, size=num_rows)
}

df = pd.DataFrame(data)

# Ensure no negative sales or profit for simplicity in this basic task
df['Sales'] = df['Sales'].abs()
df['Profit'] = df['Profit'].abs()

file_path = "dataset.csv"
df.to_csv(file_path, index=False)
print(f"Dataset generated and saved to {file_path}")
print(df.head())
