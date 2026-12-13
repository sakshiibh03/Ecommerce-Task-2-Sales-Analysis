# Ecommerce-Task-2-Sales-Analysis
Sales analysis of an e-commerce dataset using Python
# E-Commerce Sales Data Analysis

## Project Overview

This repository contains the sales data analysis completed as part of the Week 1 Data Science Internship assignment.

The objective was to analyse the cleaned e-commerce dataset and identify meaningful patterns in sales performance, product categories, regional contribution and customer purchasing behaviour.

Python was used to calculate key performance indicators, examine sales trends and generate business insights from the available transaction data.

## Objectives

- Calculate important sales performance indicators.
- Analyse monthly and weekly revenue trends.
- Identify the highest revenue generating products and categories.
- Compare sales performance across cities.
- Examine customer purchase frequency and repeat customer contribution.
- Analyse revenue across different customer groups.
- Study the distribution of transactions by delivery status.
- Translate analytical results into practical business findings.

## Dataset

The analysis used the cleaned dataset produced during Task 1.

**Dataset:** `ecommerce_cleaned.csv`

The cleaned dataset contained 579 records and 23 columns, including the original transaction fields and additional data quality flags.

## Analysis Performed

### 1. Key Performance Indicators

The following KPIs were calculated using delivered transactions with positive quantities:

| KPI | Result |
|---|---:|
| Total Revenue | ₹1,198,512.75 |
| Total Orders | 285 |
| Average Order Value | ₹4,187.77 |
| Total Units Sold | 997 |
| Top Selling Category by Units | Home & Kitchen |
| Top Revenue Generating Product | Cricket Kit |

### 2. Monthly and Weekly Sales Trends

- Analysed revenue movement across months and weeks.
- Identified the highest and lowest revenue months.
- Calculated month over month revenue growth.
- Examined fluctuations in weekly sales.

**Key observation:** December 2024 recorded the highest monthly revenue of ₹108,884.22, while May 2025 recorded the lowest at ₹15,867.96.

### 3. Category Analysis

Revenue was compared across product categories.

| Category | Revenue |
|---|---:|
| Sports | ₹356,089.93 |
| Fashion | ₹298,560.47 |
| Home & Kitchen | ₹276,028.91 |
| Electronics | ₹180,150.02 |
| Beauty | ₹81,287.42 |
| Unknown | ₹6,396.00 |

**Key observation:** Sports generated the highest category revenue, while Home & Kitchen recorded the highest number of units sold, with 238 units.

### 4. Regional Sales Analysis

Sales revenue was compared across cities to identify stronger and weaker performing locations.

**Key observation:** Kolkata recorded the highest revenue at ₹167,818.99, followed by Pune at ₹152,082.51 and Bengaluru at ₹141,982.61.

### 5. Customer Analysis

Customers were classified according to their number of distinct orders.

| Customer Type | Customers | Revenue Contribution |
|---|---:|---:|
| Repeat Customers | 81 (63.28%) | 80.46% |
| One-Time Customers | 47 (36.72%) | 19.54% |

**Key observation:** Repeat customers contributed a larger share of the revenue included in the customer analysis.

### 6. Delivery Status Analysis

Transactions were also examined by delivery status to understand the distribution of delivered, shipped, processing, returned and cancelled orders.

This analysis helped distinguish recorded transaction amounts from revenue associated with delivered sales.

## Tools and Technologies

- **Python** – Data analysis and calculations
- **Pandas** – Data filtering, grouping and aggregation
- **NumPy** – Numerical operations and customer classification
- **Matplotlib** – Data visualisation
- **Jupyter Notebook** – Interactive analysis environment

## Key Business Findings

- Sports was the highest revenue generating category.
- Home & Kitchen led in total units sold.
- Cricket Kit was the highest revenue generating individual product.
- Kolkata recorded the highest city revenue.
- Repeat customers accounted for 63.28% of identified customers and contributed 80.46% of the revenue included in the customer analysis.
- Sales revenue fluctuated considerably across the analysed period.

## Files Included

- `Sales_Analysis.ipynb` – Notebook containing the sales analysis, calculations and findings.
- `ecommerce_cleaned.csv` – Cleaned dataset used for analysis, if included in this repository.

## Limitations and Assumptions

- Revenue was calculated using recorded transaction amounts for delivered records with positive quantities. It does not confirm actual cash collection.
- Two delivered records with missing Order IDs were included in revenue but excluded from the distinct order count and AOV calculation.
- Customer analysis excluded records with missing customer or order identifiers.
- Some amount mismatches were retained and flagged for review.
- Missing or invalid order dates were excluded from time based analysis.
- The available two-year period is not sufficient to establish a reliable seasonal pattern.
- Profitability could not be calculated because product cost and expense information was not available.

## Conclusion

The sales analysis provided an overview of the e-commerce business's revenue performance, product contribution, regional distribution and customer behaviour.

The findings highlight the importance of examining multiple business measures together. Revenue, order volume, units sold and customer contribution each provide a different perspective on business performance.

The analysis serves as a foundation for the visualisation and dashboard work completed in Task 3.
