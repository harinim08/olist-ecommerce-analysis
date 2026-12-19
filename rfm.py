import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

password = quote_plus("YOUR_PASSWORD")
engine = create_engine(f"mysql+pymysql://root:{password}@127.0.0.1:3306/olist")

query = """
SELECT c.customer_unique_id,
       MAX(o.order_purchase_timestamp) AS last_order_date,
       COUNT(DISTINCT o.order_id) AS frequency,
       ROUND(SUM(p.payment_value), 2) AS monetary
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN payments p ON o.order_id = p.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id
"""

df = pd.read_sql(query, engine)

print(df.head())
print("Total customers:", len(df))
# 1. Recency = days since the customer's last order
df["last_order_date"] = pd.to_datetime(df["last_order_date"])
today = df["last_order_date"].max() + pd.Timedelta(days=1)
df["recency"] = (today - df["last_order_date"]).dt.days

# 2. Scores from 1 to 5
df["R"] = pd.qcut(df["recency"], 5, labels=[5, 4, 3, 2, 1]).astype(int)
df["M"] = pd.qcut(df["monetary"], 5, labels=[1, 2, 3, 4, 5]).astype(int)

# 3. Segment names
def segment(row):
    if row["frequency"] >= 2:
        return "Loyal"
    elif row["R"] >= 4 and row["M"] >= 4:
        return "Champions"
    elif row["R"] >= 4:
        return "New Customers"
    elif row["R"] >= 2:
        return "At Risk"
    else:
        return "Lost"

df["segment"] = df.apply(segment, axis=1)

print(df[["recency", "frequency", "monetary", "R", "M", "segment"]].head())
print(df["segment"].value_counts())
# Revenue and average spend per segment
summary = df.groupby("segment").agg(
    customers=("customer_unique_id", "count"),
    total_revenue=("monetary", "sum"),
    avg_spend=("monetary", "mean")
).round(2).sort_values("total_revenue", ascending=False)

print(summary)

# Save for Power BI
df.to_csv("rfm_segments.csv", index=False)
summary.to_csv("segment_summary.csv")
print("Files saved!")