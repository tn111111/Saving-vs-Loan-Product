import pandas as pd

# 1. Load the data
# This reads the CSV file and stores it in a variable called 'df' (short for DataFrame)
df = pd.read_csv('bank_data_2025.csv')

# 2. See the first 5 rows
print("--- FIRST 5 ROWS ---")
print(df.head())

# 3. Get a summary of the columns
print("\n--- DATA INFO ---")
print(df.info())

# 4. Get statistical summary of the numbers
print("\n--- STATISTICS ---")
print(df.describe())

import pandas as pd

# Load the data again to be sure
df = pd.read_csv('bank_data_2025.csv')

# --- STEP 6: CLEANING ---
# 1. Remove any duplicate rows (if any)
df = df.drop_duplicates()

# 2. Fill or drop missing values (checking if any exist)
df = df.dropna()

print("Cleaning complete. Data is ready!")

# --- STEP 7: ANALYSIS ---
# 1. Compare total money in Savings vs Loans
# We tell pandas: "Group by Product_Type and SUM the Amount"
comparison = df.groupby('Product_Type')['Amount'].sum()

print("\n--- TOTAL PERFORMANCE ---")
print(comparison)

# 2. Count how many customers have each product
counts = df.groupby('Product_Type')['Customer_ID'].count()

print("\n--- NUMBER OF CUSTOMERS PER PRODUCT ---")
print(counts)

import matplotlib.pyplot as plt
import seaborn as sns

# 1. Set the visual style
sns.set_theme(style="whitegrid")

# 2. Create a Bar Chart (Comparison of Totals)
plt.figure(figsize=(10, 6)) # This sets the size of the window
sns.barplot(x='Product_Type', y='Amount', data=df, estimator=sum, errorbar=None, palette='viridis')

# Adding labels so people know what they are looking at
plt.title('Total Bank Volume: Savings vs Loans (2025)')
plt.xlabel('Product Type')
plt.ylabel('Total Amount (in Millions)')

# 3. SAVE THE GRAPH
plt.savefig('comparison_chart.png')
print("Success! 'comparison_chart.png' has been saved to your folder.")

# 4. Clear the plot to make a new one
plt.clf()

# 5. Create a Trend Line (How performance changed over the months)
# First, we need to sort the data by date so the line flows correctly
df = df.sort_values('Transaction_Date')

plt.figure(figsize=(12, 6))
sns.lineplot(x='Transaction_Date', y='Amount', hue='Product_Type', data=df)

plt.title('Monthly Performance Trend (Jan - Dec 2025)')
plt.xticks(rotation=45) # Tilts the dates so they don't overlap

# SAVE THE SECOND GRAPH
plt.savefig('trend_line.png')
print("Success! 'trend_line.png' has been saved to your folder.")

# 1. Create a function to calculate profit based on the product type
def calculate_profit(row):
    if row['Product_Type'] == 'Loan':
        return row['Amount'] * 0.05  # 5% Profit on Loans
    else:
        return -(row['Amount'] * 0.02) # 2% Cost (Negative Profit) on Savings

# 2. Apply the function to create a new 'Profit' column
df['Profit'] = df.apply(calculate_profit, axis=1)

# 3. Create a 'Risk_Score' column (Only for Loans, Savings are low risk)
# We use 1 for Savings and a random 5-10 for Loans


# 4. Let's see the new columns
print("\n--- DATA WITH NEW FEATURES (PROFIT & RISK) ---")
print(df[['Product_Type', 'Amount', 'Profit', 'Risk_Score']].head())

# 5. Save the updated data to a new CSV so we don't lose our work
df.to_csv('bank_data_with_features.csv', index=False)