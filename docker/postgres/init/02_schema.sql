-- Relational copy of the two Olist datasets (condition A and NVIDIA Auto Ontology read this).
-- Types are final; cleaning (dates, dedup, category translation) is the ETL's job.
-- Column names follow the Kaggle CSVs, except the misspelt "*_lenght" columns, which are
-- corrected to "*_length" (the ETL must rename them).
-- Foreign keys are only declared where the source data is known to be consistent.
-- Load order: customers, sellers, products, orders, order_items, order_payments, order_reviews,
-- marketing_qualified_leads, closed_deals.

CREATE SCHEMA IF NOT EXISTS olist;
SET search_path TO olist, public;

-- ---------------------------------------------------------------- e-commerce dataset

CREATE TABLE product_category_name_translation (
    product_category_name         TEXT PRIMARY KEY,
    product_category_name_english TEXT NOT NULL
);

CREATE TABLE customers (
    customer_id              TEXT PRIMARY KEY,
    customer_unique_id       TEXT NOT NULL,
    customer_zip_code_prefix TEXT,
    customer_city            TEXT,
    customer_state           CHAR(2)
);

CREATE TABLE sellers (
    seller_id              TEXT PRIMARY KEY,
    seller_zip_code_prefix TEXT,
    seller_city            TEXT,
    seller_state           CHAR(2)
);

CREATE TABLE geolocation (
    geolocation_zip_code_prefix TEXT,
    geolocation_lat             DOUBLE PRECISION,
    geolocation_lng             DOUBLE PRECISION,
    geolocation_city            TEXT,
    geolocation_state           CHAR(2)
);

CREATE TABLE products (
    product_id                  TEXT PRIMARY KEY,
    product_category_name       TEXT,
    product_name_length         INTEGER,
    product_description_length  INTEGER,
    product_photos_qty          INTEGER,
    product_weight_g            INTEGER,
    product_length_cm           INTEGER,
    product_height_cm           INTEGER,
    product_width_cm            INTEGER
);

CREATE TABLE orders (
    order_id                       TEXT PRIMARY KEY,
    customer_id                    TEXT NOT NULL REFERENCES customers (customer_id),
    order_status                   TEXT NOT NULL,
    order_purchase_timestamp       TIMESTAMP,
    order_approved_at              TIMESTAMP,
    order_delivered_carrier_date   TIMESTAMP,
    order_delivered_customer_date  TIMESTAMP,
    order_estimated_delivery_date  TIMESTAMP
);

CREATE TABLE order_items (
    order_id             TEXT    NOT NULL REFERENCES orders (order_id),
    order_item_id        INTEGER NOT NULL,
    product_id           TEXT    NOT NULL REFERENCES products (product_id),
    seller_id            TEXT    NOT NULL REFERENCES sellers (seller_id),
    shipping_limit_date  TIMESTAMP,
    price                NUMERIC(10, 2),
    freight_value        NUMERIC(10, 2),
    PRIMARY KEY (order_id, order_item_id)
);

CREATE TABLE order_payments (
    order_id              TEXT    NOT NULL REFERENCES orders (order_id),
    payment_sequential    INTEGER NOT NULL,
    payment_type          TEXT,
    payment_installments  INTEGER,
    payment_value         NUMERIC(10, 2),
    PRIMARY KEY (order_id, payment_sequential)
);

-- review_id is not unique in the source data (same id reused across orders).
CREATE TABLE order_reviews (
    review_id                TEXT NOT NULL,
    order_id                 TEXT NOT NULL REFERENCES orders (order_id),
    review_score             SMALLINT CHECK (review_score BETWEEN 1 AND 5),
    review_comment_title     TEXT,
    review_comment_message   TEXT,
    review_creation_date     TIMESTAMP,
    review_answer_timestamp  TIMESTAMP,
    PRIMARY KEY (review_id, order_id)
);

-- ---------------------------------------------------------------- marketing funnel dataset

CREATE TABLE marketing_qualified_leads (
    mql_id             TEXT PRIMARY KEY,
    first_contact_date DATE,
    landing_page_id    TEXT,
    origin             TEXT
);

-- seller_id is not constrained to sellers(seller_id): not every closed deal's seller is
-- guaranteed to appear in the e-commerce sellers file.
CREATE TABLE closed_deals (
    mql_id                         TEXT PRIMARY KEY REFERENCES marketing_qualified_leads (mql_id),
    seller_id                      TEXT NOT NULL,
    sdr_id                         TEXT,
    sr_id                          TEXT,
    won_date                       TIMESTAMP,
    business_segment               TEXT,
    lead_type                      TEXT,
    lead_behaviour_profile         TEXT,
    has_company                    BOOLEAN,
    has_gtin                       BOOLEAN,
    average_stock                  TEXT,
    business_type                  TEXT,
    declared_product_catalog_size  NUMERIC,
    declared_monthly_revenue       NUMERIC(14, 2)
);

-- ---------------------------------------------------------------- indexes for the join path
-- leads -> closed deals -> sellers -> order items -> orders -> customers / products

CREATE INDEX idx_closed_deals_seller     ON closed_deals (seller_id);
CREATE INDEX idx_order_items_seller      ON order_items (seller_id);
CREATE INDEX idx_order_items_product     ON order_items (product_id);
CREATE INDEX idx_orders_customer         ON orders (customer_id);
CREATE INDEX idx_order_reviews_order     ON order_reviews (order_id);
CREATE INDEX idx_products_category       ON products (product_category_name);
CREATE INDEX idx_mql_origin              ON marketing_qualified_leads (origin);

-- Make the olist schema the default for the application role.
DO $$
BEGIN
    EXECUTE format('ALTER ROLE %I SET search_path TO olist, public', current_user);
END
$$;
