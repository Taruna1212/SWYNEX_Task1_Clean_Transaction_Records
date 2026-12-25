import pandas as pd

df = pd.read_csv("Input/Retail_Sales_Analysis/retail-sales-raw.csv")

# Display first five records
print(df.head())

# Display last five records
print(df.tail())

# Display total rows and columns
print(df.shape)

# Display column names
print(df.columns)

# Display information
print(df.info())

# Check missing values
print(df.isnull().sum())

# Check duplicate records
print(df.duplicated().sum())

# Display statistical information
print(df.describe())