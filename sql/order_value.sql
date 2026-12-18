WITH order_totals AS (
 SELECT o.order_id, SUM(i.price) AS goods
 FROM orders o JOIN order_items i ON o.order_id=i.order_id
 WHERE o.order_status='delivered' AND o.order_purchase_timestamp<'2018-08-16 00:00:00'
 GROUP BY o.order_id
)
SELECT COUNT(*) AS orders_count, SUM(goods) AS merchandise, AVG(goods) AS aov FROM order_totals;
