"""Step 3: map the cleaned PostgreSQL rows to RDF instances (N-Triples, one file per entity) in data/rdf.

Reads Postgres, not the CSVs, so both stores hold identical data. Vocabulary (the ontology must match):
    ex:  http://example.org/olist#       classes and properties
    id:  http://example.org/olist/id/    instances, e.g. id:lead/{mql_id}
Not mapped: payments, geolocation (outside the ontology spec).
"""
import json
import logging
import os
from pathlib import Path
from typing import NamedTuple
from urllib.parse import quote

from psycopg.rows import dict_row
from rdflib import Literal, Namespace, URIRef
from rdflib.namespace import RDF, RDFS

from src.etl.load_postgres import connect

log = logging.getLogger("etl.to_rdf")
OUT = Path(os.getenv("DATA_DIR", "data")) / "rdf"
EX = Namespace("http://example.org/olist#")


def iri(kind, *parts):
    return URIRef("http://example.org/olist/id/" + kind + "/" + "_".join(quote(str(p), safe="") for p in parts))


class Entity(NamedTuple):
    """One RDF file: a table/subquery whose rows become `cls` instances with IRI iri(kind, *keys).

    data: column -> property (literal)    refs: column -> (property, kind of the target)
    inv:  (property, kind, column) adds the reverse link  iri(kind, row[column]) property subject
    """
    name: str
    src: str
    kind: str
    keys: list
    cls: str = None
    data: dict = {}
    refs: dict = {}
    inv: tuple = None


def lookup(kind, cls, col, table):  # a labelled individual per distinct value of a column
    return Entity(kind, f"(SELECT DISTINCT {col} AS v FROM {table} WHERE {col} IS NOT NULL) t",
                  kind, ["v"], cls, data={"v": RDFS.label})


ENTITIES = [
    lookup("origin", "LeadOrigin", "origin", "marketing_qualified_leads"),
    lookup("landingPage", "LandingPage", "landing_page_id", "marketing_qualified_leads"),
    lookup("businessSegment", "BusinessSegment", "business_segment", "closed_deals"),
    lookup("businessType", "BusinessType", "business_type", "closed_deals"),
    Entity("category", """(SELECT c.name, t.product_category_name_english AS english FROM
              (SELECT product_category_name AS name FROM products WHERE product_category_name IS NOT NULL
               UNION SELECT product_category_name FROM product_category_name_translation) c
           LEFT JOIN product_category_name_translation t ON t.product_category_name = c.name) t""",
           "category", ["name"], "ProductCategory", data={"name": RDFS.label, "english": "englishName"}),
    Entity("lead", "marketing_qualified_leads", "lead", ["mql_id"], "Lead",
           data={"first_contact_date": "firstContactDate"},
           refs={"origin": ("hasOrigin", "origin"), "landing_page_id": ("arrivedVia", "landingPage")}),
    Entity("deal", "closed_deals", "deal", ["mql_id"], "Deal",
           data={"won_date": "wonDate", "lead_type": "leadType", "lead_behaviour_profile": "leadBehaviourProfile",
                 "has_company": "hasCompany", "has_gtin": "hasGtin", "average_stock": "averageStock",
                 "declared_product_catalog_size": "declaredProductCatalogSize",
                 "declared_monthly_revenue": "declaredMonthlyRevenue", "sdr_id": "sdrId", "sr_id": "srId"},
           refs={"mql_id": ("derivedFrom", "lead"), "seller_id": ("producesSeller", "seller"),
                 "business_segment": ("hasBusinessSegment", "businessSegment"),
                 "business_type": ("hasBusinessType", "businessType")},
           inv=("convertedTo", "lead", "mql_id")),
    # Sellers that only appear in closed deals still exist as sellers, without attributes.
    Entity("seller", """(SELECT * FROM sellers UNION ALL SELECT seller_id, NULL, NULL, NULL FROM closed_deals
           WHERE seller_id NOT IN (SELECT seller_id FROM sellers)) t""", "seller", ["seller_id"], "Seller",
           data={"seller_zip_code_prefix": "sellerZipCodePrefix", "seller_city": "sellerCity",
                 "seller_state": "sellerState"}),
    Entity("sells", "(SELECT DISTINCT seller_id, product_id FROM order_items) t", "seller", ["seller_id"],
           refs={"product_id": ("sells", "product")}),
    Entity("product", "products", "product", ["product_id"], "Product",
           data={"product_name_length": "productNameLength", "product_description_length": "productDescriptionLength",
                 "product_photos_qty": "productPhotosQty", "product_weight_g": "productWeightG",
                 "product_length_cm": "productLengthCm", "product_height_cm": "productHeightCm",
                 "product_width_cm": "productWidthCm"},
           refs={"product_category_name": ("belongsToCategory", "category")}),
    Entity("customer", "customers", "customer", ["customer_id"], "Customer",
           data={"customer_unique_id": "customerUniqueId", "customer_zip_code_prefix": "customerZipCodePrefix",
                 "customer_city": "customerCity", "customer_state": "customerState"}),
    Entity("order", "orders", "order", ["order_id"], "Order",
           data={"order_status": "orderStatus", "order_purchase_timestamp": "orderPurchaseTimestamp",
                 "order_approved_at": "orderApprovedAt", "order_delivered_carrier_date": "orderDeliveredCarrierDate",
                 "order_delivered_customer_date": "orderDeliveredCustomerDate",
                 "order_estimated_delivery_date": "orderEstimatedDeliveryDate"},
           refs={"customer_id": ("placedBy", "customer")}),
    Entity("order_item", "order_items", "orderItem", ["order_id", "order_item_id"], "OrderItem",
           data={"shipping_limit_date": "shippingLimitDate", "price": "price", "freight_value": "freightValue"},
           refs={"product_id": ("ofProduct", "product"), "seller_id": ("soldBy", "seller")},
           inv=("containsItem", "order", "order_id")),
    # review_id is reused across orders, so the order id is part of the IRI.
    Entity("review", "order_reviews", "review", ["review_id", "order_id"], "Review",
           data={"review_score": "reviewScore", "review_comment_title": "reviewCommentTitle",
                 "review_comment_message": "reviewCommentMessage", "review_creation_date": "reviewCreationDate",
                 "review_answer_timestamp": "reviewAnswerTimestamp"},
           inv=("hasReview", "order", "order_id")),
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    total = 0
    with connect() as conn:
        for e in ENTITIES:
            n = 0
            with open(OUT / f"{e.name}.nt", "w", encoding="utf-8", newline="\n") as fh:

                def add(s, p, o):
                    nonlocal n
                    if o is not None:  # NULL columns produce no triple
                        if isinstance(o, str) and not isinstance(o, URIRef):
                            # rdflib's n3() triple-quotes multi-line text, which N-Triples forbids.
                            # JSON string escaping is valid N-Triples.
                            term = json.dumps(o, ensure_ascii=False)
                        else:
                            term = (o if isinstance(o, URIRef) else Literal(o)).n3()
                        fh.write(f"{s.n3()} {p.n3()} {term} .\n")
                        n += 1

                with conn.cursor(name=f"export_{e.name}", row_factory=dict_row) as cur:
                    cur.execute(f"SELECT * FROM {e.src}")
                    for row in cur:
                        s = iri(e.kind, *(row[k] for k in e.keys))
                        if e.cls:
                            add(s, RDF.type, EX[e.cls])
                        for col, prop in e.data.items():
                            add(s, prop if isinstance(prop, URIRef) else EX[prop], row[col])
                        for col, (prop, kind) in e.refs.items():
                            if row[col] is not None:
                                add(s, EX[prop], iri(kind, row[col]))
                        if e.inv:
                            prop, kind, col = e.inv
                            add(iri(kind, row[col]), EX[prop], s)
            total += n
            log.info("%s.nt: %d triples", e.name, n)
    log.info("total %d triples", total)


if __name__ == "__main__":
    main()
