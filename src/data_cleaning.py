"""
data_cleaning.py
Loads raw sales data, cleans it, and saves a cleaned and processed CSV.
"""

import pandas as pd

# What: Load CSV into a DataFrame
# Why: Keep file loading separate and reusable
def load_data(file_path: str):
    df = pd.read_csv(file_path)
    return df

# What: Standardize column names like lowercase, underscores and no extra spaces
# Why: Ensures consistent access to columns
def clean_column_names(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df

# What: Convert price and qty to numeric
# Why: Allows numeric operations and comparisons as well as avoids type errors
def convert_columns_to_numeric(df):
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['qty'] = pd.to_numeric(df['qty'], errors='coerce')
    return df

# What: Drop rows with missing price or qty
# Why: Missing values can break calculations
def handle_missing_values(df):
    df = df.dropna(subset=['price', 'qty'])
    return df

# What: Remove rows with negative price or qty
# Why: Negative values are data entry errors
def remove_invalid_rows(df):
    df = df[(df['price'] >= 0) & (df['qty'] >= 0)]
    return df
   

if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df = load_data(raw_path)
    df = clean_column_names(df)
    df = convert_columns_to_numeric(df)
    df = handle_missing_values(df)
    df = remove_invalid_rows(df)

    df.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df.head())
