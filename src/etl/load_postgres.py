"""Step 2: clean the raw CSVs and load them into PostgreSQL (schema `olist`, see docker/postgres/init).

One transaction: truncate, then reload every table. Cleaning: trim whitespace, empty -> NULL,
integer columns rounded (CSV stores them as "40.0"), zip codes padded to 5 digits, states upper-cased,
`*_lenght` columns renamed, duplicate keys dropped, rows with an unknown parent key dropped.
Dates, numbers and booleans are parsed by PostgreSQL itself during COPY.
"""
import logging
import os
from pathlib import Path

import numpy as np
import pandas as pd
import psycopg

log = logging.getLogger("etl.load_postgres")
RAW = Path(os.getenv("DATA_DIR", "data")) / "raw"

# (table, primary key, foreign-key columns checked against the primary keys loaded earlier).
# Order satisfies the foreign keys in 02_schema.sql. No primary key means full-row dedupe.
TABLES = [
    ("product_category_name_translation", ["product_category_name"], []),
    ("customers", ["customer_id"], []),
    ("sellers", ["seller_id"], []),
    ("geolocation", [], []),
    ("products", ["product_id"], []),
    ("orders", ["order_id"], ["customer_id"]),
    ("order_items", ["order_id", "order_item_id"], ["order_id", "product_id", "seller_id"]),
    ("order_payments", ["order_id", "payment_sequential"], ["order_id"]),
    ("order_reviews", ["review_id", "order_id"], ["order_id"]),
    ("marketing_qualified_leads", ["mql_id"], []),
    ("closed_deals", ["mql_id"], ["mql_id"]),
]

# Product categories used by products but missing from the translation file.
EXTRA_TRANSLATIONS = [
    ("pc_gamer", "pc_gamer"),
    ("portateis_cozinha_e_preparadores_de_alimentos", "portable_kitchen_and_food_preparers"),
]


def connect():
    return psycopg.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"), port=os.getenv("POSTGRES_PORT", "5432"),
        user=os.environ["POSTGRES_USER"], password=os.environ["POSTGRES_PASSWORD"],
        dbname=os.environ["POSTGRES_DB"],
    )


def clean(table, pk, fks, int_cols, keys):
    name = "product_category_name_translation.csv" if table.startswith("product_category") else f"olist_{table}_dataset.csv"
    df = pd.read_csv(RAW / name, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    df = df.apply(lambda c: c.str.strip()).replace("", np.nan)
    df.columns = df.columns.str.replace("lenght", "length")
    if table.startswith("product_category"):
        df = pd.concat([pd.DataFrame(EXTRA_TRANSLATIONS, columns=df.columns), df])
    if table == "order_reviews":  # keep the latest answer for a repeated (review_id, order_id)
        df = df.sort_values("review_answer_timestamp", na_position="first")
    for col in df.columns:
        if col in int_cols:
            df[col] = pd.to_numeric(df[col], errors="coerce").round().astype("Int64")
        elif col.endswith("zip_code_prefix"):
            df[col] = df[col].str.zfill(5)
        elif col.endswith("_state"):
            df[col] = df[col].str.upper()
    df = df.drop_duplicates(subset=pk or None, keep="last")
    for col in fks:
        df = df[df[col].isin(keys[col])]
    if len(pk) == 1:
        keys[pk[0]] = set(df[pk[0]])
    return df


def main():
    keys = {}
    with connect() as conn, conn.cursor() as cur:
        cur.execute("TRUNCATE " + ", ".join(f"olist.{t}" for t, _, _ in TABLES))
        for table, pk, fks in TABLES:
            cur.execute(
                "SELECT column_name FROM information_schema.columns WHERE table_schema = 'olist' "
                "AND table_name = %s AND data_type IN ('integer', 'smallint')", (table,))
            df = clean(table, pk, fks, {r[0] for r in cur.fetchall()}, keys)
            with cur.copy(f"COPY olist.{table} ({', '.join(df.columns)}) FROM STDIN WITH (FORMAT csv, NULL '')") as copy:
                copy.write(df.to_csv(index=False, header=False, na_rep=""))
            log.info("olist.%s: %d rows", table, len(df))


if __name__ == "__main__":
    main()
