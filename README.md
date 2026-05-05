# HR Attrition Analytics

A Python-based project that generates synthetic HR employee data and performs exploratory data analysis (EDA), designed to feed into a Power BI dashboard.

## Overview

- Generates 1,000 synthetic employee records with realistic attrition patterns
- Applies a behavioral rule: employees with low satisfaction (≤2) and short tenure (<2 years) are marked as attrited
- Exports data to CSV for use in Power BI or other BI tools
- Prints a basic EDA summary to the console

## Dashboard Preview

![HR Attrition Dashboard](Screenshot.png)

## Project Structure

```
HR-Attrition-Analytics/
├── attrition_eda.py          # Data generation and EDA script
├── hr_attrition_data.csv     # Generated dataset (auto-created on run)
├── requirements.txt          # Python dependencies
└── Screenshot.png            # Power BI dashboard screenshot
```

## Setup & Usage

```bash
pip install -r requirements.txt
python attrition_eda.py
```

## Key Insights

- ~18% baseline attrition rate
- Attrition is elevated in employees with satisfaction score ≤ 2 and tenure < 2 years
- Breakdown available by Department: Sales, Engineering, HR, Marketing
