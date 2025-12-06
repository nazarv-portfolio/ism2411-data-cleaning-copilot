# ISM2411 Data Cleaning with Copilot
This project is a small Python pipeline that cleans a messy sales dataset. 

# Breakdown
1) Loads raw sales data from `data/raw/sales_data_raw.csv`.
2) Standardizes column names.
3) Converts price and quantity to numeric values to avoid errors.
4) Removes missing or invalid rows to make the result neat and clean.
5) Saves new cleaned data to `data/processed/sales_data_clean.csv`.

# Instructions
1) Have Python and Paandas installed
2) From the project root, run: python src/data_cleaning.py

 