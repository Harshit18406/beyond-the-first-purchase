# Source files

Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle. Extract the nine CSVs into `data/raw/` without changing their names. Follow the dataset publisher’s terms when reusing the source.

| File | Unit and use |
|---|---|
| olist_customers_dataset.csv | Maps order-specific customer IDs to a persistent buyer and location |
| olist_orders_dataset.csv | Order status, purchase time, delivery and promised date |
| olist_order_items_dataset.csv | Individual item price, freight, product and seller |
| olist_order_payments_dataset.csv | Payment records within an order |
| olist_order_reviews_dataset.csv | Review scores and response times |
| olist_products_dataset.csv | Product category labels |
| product_category_name_translation.csv | English labels for product categories |
| olist_sellers_dataset.csv | Seller state |
| olist_geolocation_dataset.csv | Location records used in the initial audit |

Notebook 01 writes five analysis tables to `data/processed/`. Notebook 02 adds the category lookup. Notebooks 03 and 04 create customer tables in `reports/retention/`. Keep these files, the seller extract and the Power BI input local. Committed reports contain summary counts and model results.
