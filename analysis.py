import pandas as pd
import numpy as np
import random
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Create the Full 2025 Dataset
num_rows = 100
dates = pd.date_range(start='2025-01-01', end='2025-12-31', periods=num_rows)
product_types = [random.choice(['Savings', 'Loan']) for _ in range(num_rows)]
amounts = [random.randint(1000, 50000) for _ in range(num_rows)]

# Create the table (DataFrame)
df = pd.DataFrame({
    'Transaction_Date': dates,
    'Product_Type': product_types,
    'Amount': amounts
})

# 2. Feature Engineering (Adding Profit and Risk)
# Logic: 5% profit on Loans, 2% cost on Savings
df['Profit'] = df.apply(lambda x: x['Amount'] * 0.05 if x['Product_Type'] == 'Loan' else -(x['Amount'] * 0.02), axis=1)
# Logic: Random risk (5-10) for Loans, 1 for Savings
df['Risk_Score'] = df['Product_Type'].apply(lambda x: random.randint(5, 10) if x == 'Loan' else 1)

# 3. Data Visualization
sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6))
sns.barplot(x='Product_Type', y='Amount', data=df, estimator=sum, palette='viridis', errorbar=None)
plt.title('Total Bank Volume: Savings vs Loans (2025)')
plt.savefig('final_comparison_chart.png')

# 4. Final Summary Table
summary_report = df.groupby('Product_Type').agg({
    'Amount': 'sum',
    'Profit': 'sum',
    'Risk_Score': 'mean'
})

print("--- FINAL PROJECT SUMMARY ---")
print(summary_report)
print("\nSuccess! Your data is analyzed and your chart 'final_comparison_chart.png' is saved.")