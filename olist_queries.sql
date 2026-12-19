-- Olist E-commerce Analysis (MySQL)

-- Rename tables
RENAME TABLE olist_orders_dataset TO orders;
RENAME TABLE olist_order_items_dataset TO order_items;
RENAME TABLE olist_customers_dataset TO customers;
RENAME TABLE olist_products_dataset TO products;
RENAME TABLE olist_order_payments_dataset TO payments;

-- Clean dates
UPDATE orders SET order_approved_at = NULL WHERE order_approved_at = '';
UPDATE orders SET order_delivered_carrier_date = NULL WHERE order_delivered_carrier_date = '';
UPDATE orders SET order_delivered_customer_date = NULL WHERE order_delivered_customer_date = '';
ALTER TABLE orders
  MODIFY order_purchase_timestamp DATETIME,
  MODIFY order_approved_at DATETIME,
  MODIFY order_delivered_carrier_date DATETIME,
  MODIFY order_delivered_customer_date DATETIME,
  MODIFY order_estimated_delivery_date DATETIME;

-- 1. Monthly revenue
SELECT DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS month,
       ROUND(SUM(p.payment_value), 2) AS revenue,
       COUNT(DISTINCT o.order_id) AS orders
FROM orders o
JOIN payments p ON o.order_id = p.order_id
WHERE o.order_status = 'delivered'
GROUP BY month
ORDER BY month;

-- 2. Top 10 categories by revenue
SELECT pr.product_category_name AS category,
       ROUND(SUM(oi.price), 2) AS revenue,
       COUNT(*) AS items_sold
FROM order_items oi
JOIN products pr ON oi.product_id = pr.product_id
GROUP BY pr.product_category_name
ORDER BY revenue DESC
LIMIT 10;

-- 3. Repeat customers
WITH cust_orders AS (
  SELECT c.customer_unique_id,
         COUNT(DISTINCT o.order_id) AS total_orders
  FROM orders o
  JOIN customers c ON o.customer_id = c.customer_id
  GROUP BY c.customer_unique_id
)
SELECT total_orders, COUNT(*) AS customers
FROM cust_orders
GROUP BY total_orders
ORDER BY total_orders;