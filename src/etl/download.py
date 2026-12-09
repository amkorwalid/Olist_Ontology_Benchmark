"""Step 1: fetch both Olist datasets from Kaggle into data/raw (skipped if the CSVs are already there)."""
import logging
import os
from pathlib import Path

log = logging.getLogger("etl.download")
RAW = Path(os.getenv("DATA_DIR", "data")) / "raw"

DATASETS = {
    "olistbr/brazilian-ecommerce": [
        "olist_customers_dataset.csv", "olist_geolocation_dataset.csv", "olist_order_items_dataset.csv",
        "olist_order_payments_dataset.csv", "olist_order_reviews_dataset.csv", "olist_orders_dataset.csv",
        "olist_products_dataset.csv", "olist_sellers_dataset.csv", "product_category_name_translation.csv",
    ],
    "olistbr/marketing-funnel-olist": [
        "olist_marketing_qualified_leads_dataset.csv", "olist_closed_deals_dataset.csv",
    ],
}


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    for slug, files in DATASETS.items():
        if all((RAW / f).is_file() for f in files):
            log.info("%s: already present", slug)
            continue
        # Imported lazily: the kaggle package fails at import time without credentials.
        from kaggle.api.kaggle_api_extended import KaggleApi

        api = KaggleApi()
        api.authenticate()  # reads KAGGLE_USERNAME / KAGGLE_KEY
        api.dataset_download_files(slug, path=str(RAW), unzip=True, quiet=True)
        log.info("%s: downloaded", slug)


if __name__ == "__main__":
    main()
