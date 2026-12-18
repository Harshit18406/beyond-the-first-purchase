WITH delivered AS (
  SELECT c.customer_unique_id AS buyer, o.order_purchase_timestamp AS bought,
         o.order_delivered_customer_date AS arrived,
         o.order_estimated_delivery_date AS promised,
         MIN(o.order_purchase_timestamp) OVER (PARTITION BY c.customer_unique_id) AS started
  FROM orders o JOIN customers c ON c.customer_id=o.customer_id
  WHERE o.order_status='delivered'
), initial_orders AS (
  SELECT buyer, MIN(started) AS first_at, MAX(arrived) AS completed,
         MAX(CASE WHEN DATE(arrived)>DATE(promised) THEN 1 ELSE 0 END) AS late
  FROM delivered WHERE bought=started
  GROUP BY buyer
  HAVING COUNT(arrived)=COUNT(*)
), eligible AS (
  SELECT * FROM initial_orders
  WHERE TO_SECONDS(completed)+90*86400 < TO_SECONDS('2018-08-16 00:00:00')
), outcomes AS (
  SELECT e.buyer, e.first_at, e.late,
         MIN(CASE WHEN d.bought>e.completed THEN
             TO_SECONDS(d.bought)-TO_SECONDS(e.completed) END) AS elapsed
  FROM eligible e JOIN delivered d ON e.buyer=d.buyer
  GROUP BY e.buyer,e.first_at,e.late,e.completed
)

SELECT SUBSTR(first_at,1,7) AS acquired,COUNT(*) AS customers,
       SUM(CASE WHEN elapsed <= 90*86400 THEN 1 ELSE 0 END) AS repeaters,100.0*AVG(late) AS late,100.0*AVG(CASE WHEN elapsed<=30*86400 THEN 1 ELSE 0 END) AS day_30,
100.0*AVG(CASE WHEN elapsed<=60*86400 THEN 1 ELSE 0 END) AS day_60,
100.0*AVG(CASE WHEN elapsed<=90*86400 THEN 1 ELSE 0 END) AS day_90
FROM outcomes GROUP BY SUBSTR(first_at,1,7) ORDER BY acquired;
