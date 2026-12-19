# Olist E-commerce Sales & Customer Analysis

End-to-end analysis of a Brazilian e-commerce dataset using **MySQL, Python (Pandas), and Power BI**. The goal: find where revenue comes from and why customers don't come back.

## Business Problem
An online marketplace wants to understand its sales growth, best-performing categories, and customer retention.

## Dataset
[Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle): about 99K orders from 2016 to 2018. All amounts are in Brazilian Real (R$).

## Tools
- **MySQL:** data cleaning, joins, CTEs, aggregations
- **Python (Pandas, SQLAlchemy):** RFM customer segmentation
- **Power BI:** 2-page interactive dashboard

## Key Insights
1. **Strong growth:** Monthly revenue grew about 6x between Jan and Oct 2017, with a peak around Nov 2017 (Black Friday).
2. **Top categories:** Health & Beauty (R$1.26M) and Watches & Gifts (R$1.21M) lead in revenue. Watches & Gifts earns almost as much from far fewer items (5,991 vs 9,670), so it is a premium category.
3. **Low retention:** Only 3.1% of customers (2,997 of 96,096) placed a second order.
4. **Loyal customers are worth more:** Loyal and Champion customers spend about R$300 on average, over 4x more than New Customers (R$73).
5. **Biggest opportunity:** 14,446 high-value, recent customers (15.5%) have bought only once. Converting some of them into repeat buyers is the fastest way to grow revenue.

## Recommendations
- Launch a follow-up campaign (discount or reminder) for **Champions** within a few weeks of their first purchase.
- Run a win-back offer for **Lost** customers, who previously spent about R$160 each.
- Promote premium categories like Watches & Gifts, which earn well per item.

## Approach
1. Loaded 5 tables into MySQL and cleaned the date columns.
2. Wrote SQL queries for revenue trend, category performance, and repeat purchases (`olist_queries.sql`).
3. Pulled customer data into Python and calculated **Recency, Frequency, Monetary** values (`rfm.py`).
4. Scored customers and grouped them into 5 segments: Champions, Loyal, New Customers, At Risk, Lost.
5. Built a Power BI dashboard with a segment filter.

## Dashboard
![Customer Segments](dashboard_page1.jpg)
![Sales Performance](dashboard_page2.jpg)

## Files
| File | Description |
|---|---|
| `olist_queries.sql` | SQL cleaning and analysis queries |
| `rfm.py` | Python RFM segmentation script |
| `rfm_segments.csv` | Customer-level segment output |
| `Olist Sales Dashboard.pbix` | Power BI dashboard |

## Author
Harini | [LinkedIn](https://linkedin.com/in/harinitechie) | [GitHub](https://github.com/harinim08)
