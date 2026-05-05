import pandas as pd
import numpy as np
import os

# 1. Generate Synthetic HR Data
np.random.seed(42)
num_employees = 1000

data = {
    'Employee_ID': range(1001, 1001 + num_employees),
    'Department': np.random.choice(['Sales', 'Engineering', 'HR', 'Marketing'], num_employees, p=[0.3, 0.4, 0.1, 0.2]),
    'Tenure_Years': np.round(np.random.uniform(0.5, 15.0, num_employees), 1),
    'Salary_USD': np.random.normal(75000, 20000, num_employees).astype(int),
    'Satisfaction_Score': np.random.randint(1, 6, num_employees),
    'Attrition': np.random.choice(['Yes', 'No'], num_employees, p=[0.18, 0.82]) # 18% turnover rate
}

df = pd.DataFrame(data)

# Introduce a pattern: Lower satisfaction and lower tenure correlate with Attrition
df.loc[(df['Satisfaction_Score'] <= 2) & (df['Tenure_Years'] < 2), 'Attrition'] = 'Yes'

# Save to CSV for Power BI
csv_path = 'hr_attrition_data.csv'
df.to_csv(csv_path, index=False)
print(f"Data saved to {csv_path}")

# 2. Basic Exploratory Data Analysis (EDA)
print("\n--- EDA Summary ---")
print(f"Total Attrition Rate: {(df['Attrition'] == 'Yes').mean() * 100:.2f}%")
print("\nAttrition by Department:")
print(df[df['Attrition'] == 'Yes'].groupby('Department')['Employee_ID'].count())