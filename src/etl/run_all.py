"""Run the ETL: download -> load_postgres -> to_rdf -> load_fuseki."""
import logging

from src.etl import download, load_fuseki, load_postgres, to_rdf

if __name__ == "__main__":
    for step in (download, load_postgres, to_rdf, load_fuseki):
        logging.getLogger("etl").info("== %s ==", step.__name__)
        step.main()
