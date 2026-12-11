# Benchmark questions

A readable copy of [`questions.json`](questions.json), which is the file the benchmark reads. The questions are frozen on 2026-12-10.

- Money is in Brazilian reais (BRL). Revenue means the sum of order item prices, without freight.
- Row order matters; column names and column order do not. Numbers are compared to 2 decimals.
- Each answer was returned by both the SQL and the SPARQL query.

## Overview

| ID | Level | Question |
| --- | --- | --- |
| [Q01](#q01) | Simple | How many marketing qualified leads have the origin 'paid_search'? |
| [Q02](#q02) | Simple | How many closed deals are there? |
| [Q03](#q03) | Simple | How many orders have the status 'delivered'? |
| [Q04](#q04) | Simple | How many payment records used boleto? |
| [Q05](#q05) | Simple | How many sellers are located in the state of São Paulo (SP)? |
| [Q06](#q06) | Simple | How many reviews gave a score of 1? |
| [Q07](#q07) | Simple | What is the total value of all payments? |
| [Q08](#q08) | Simple | What is the highest price of a single order item? |
| [Q09](#q09) | Join | Which lead origin produced the most closed deals, and how many? |
| [Q10](#q10) | Join | What are the three most common business types among closed deals, with their deal counts? |
| [Q11](#q11) | Join | How many closed deals led to a seller who has sold at least one order item? |
| [Q12](#q12) | Join | Which three product categories (English names) sold the most order items, and how many items did each sell? |
| [Q13](#q13) | Join | How many order items were sold by sellers in Minas Gerais (MG) to customers in São Paulo state (SP)? |
| [Q14](#q14) | Join | Among orders containing at least one item in the 'computers_accessories' category, how many distinct orders used each payment type? Order by number of orders, highest first. |
| [Q15](#q15) | Join | How many reviews with a score of 5 belong to orders that were delivered to the customer after the estimated delivery timestamp? |
| [Q16](#q16) | Aggregation | What percentage of leads converted into a closed deal for each of these origins: email, organic_search, paid_search, social? Order by origin name. |
| [Q17](#q17) | Aggregation | On average, how many calendar days passed between a lead's first contact date and the date its deal was won? Include every closed deal. |
| [Q18](#q18) | Aggregation | Among business segments with at least 30 closed deals, which three have the shortest average number of calendar days from first contact to won date, and what is each average? |
| [Q19](#q19) | Aggregation | What is the average review score for delivered orders that reached the customer after the estimated delivery timestamp? |
| [Q20](#q20) | Aggregation | Which month of 2018 (by purchase date) had the highest total item price from delivered orders, and what was that total? |
| [Q21](#q21) | Aggregation | What is the average number of installments for payments of type 'credit_card'? |
| [Q22](#q22) | Aggregation | What is the average freight value per order item for customers in the state of Amazonas (AM)? |
| [Q23](#q23) | Aggregation | How many people (unique customer IDs) placed more than one order? |
| [Q24](#q24) | Multi-hop | What is the total item price of everything sold by sellers acquired through social media (lead origin 'social')? |
| [Q25](#q25) | Multi-hop | Which lead origin generated the most item revenue (sum of item price) through the sellers it produced? Give the origin and its revenue. Treat 'unknown' as an origin like any other. |
| [Q26](#q26) | Multi-hop | Which three business segments have sellers with the highest total item revenue (sum of item price), and what is each total? |
| [Q27](#q27) | Multi-hop | How many unique customers (people) bought from sellers acquired through paid search (lead origin 'paid_search')? |
| [Q28](#q28) | Multi-hop | What is the total payment value of orders containing at least one item sold by a seller whose business type is 'manufacturer'? Count each payment once. |
| [Q29](#q29) | Multi-hop | What is the average score of reviews on orders that include an item from a seller acquired through organic search (lead origin 'organic_search')? Count each review once. |
| [Q30](#q30) | Multi-hop | How many geolocation records fall in the zip code areas of sellers acquired through the funnel? Count each record once. |

All SPARQL queries below start with these prefixes:

```sparql
PREFIX ex: <http://example.org/olist#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX fn: <http://www.w3.org/2005/xpath-functions#>
```

## Simple (8)

### Q01

**How many marketing qualified leads have the origin 'paid_search'?**

Answer: **1,586**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as leads
from marketing_qualified_leads
where origin = 'paid_search'
```

```sparql
SELECT (COUNT(?lead) AS ?leads) WHERE {
  ?lead a ex:Lead ;
  ex:hasOrigin/rdfs:label "paid_search"
}
```

</details>

### Q02

**How many closed deals are there?**

Answer: **842**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as deals
from closed_deals
```

```sparql
SELECT (COUNT(?d) AS ?deals) WHERE {
  ?d a ex:Deal
}
```

</details>

### Q03

**How many orders have the status 'delivered'?**

Answer: **96,478**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as orders
from orders
where order_status = 'delivered'
```

```sparql
SELECT (COUNT(?o) AS ?orders) WHERE {
  ?o a ex:Order ;
  ex:orderStatus "delivered"
}
```

</details>

### Q04

**How many payment records used boleto?**

Answer: **19,784**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as payments
from order_payments
where payment_type = 'boleto'
```

```sparql
SELECT (COUNT(?p) AS ?payments) WHERE {
  ?p ex:paymentType "boleto"
}
```

</details>

### Q05

**How many sellers are located in the state of São Paulo (SP)?**

Answer: **1,849**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as sellers
from sellers
where seller_state = 'SP'
```

```sparql
SELECT (COUNT(?s) AS ?sellers) WHERE {
  ?s a ex:Seller ;
  ex:sellerState "SP"
}
```

</details>

### Q06

**How many reviews gave a score of 1?**

Answer: **11,424**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as reviews
from order_reviews
where review_score = 1
```

```sparql
SELECT (COUNT(?r) AS ?reviews) WHERE {
  ?r ex:reviewScore 1
}
```

</details>

### Q07

**What is the total value of all payments?**

Answer: **16,008,872.12**

<details>
<summary>SQL and SPARQL</summary>

```sql
select sum(payment_value) as total_paid
from order_payments
```

```sparql
SELECT (SUM(?v) AS ?total_paid) WHERE {
  ?p ex:paymentValue ?v
}
```

</details>

### Q08

**What is the highest price of a single order item?**

Answer: **6,735**

<details>
<summary>SQL and SPARQL</summary>

```sql
select max(price) as max_price
from order_items
```

```sparql
SELECT (MAX(?price) AS ?max_price) WHERE {
  ?i ex:price ?price
}
```

</details>

## Join (7)

### Q09

**Which lead origin produced the most closed deals, and how many?**

Answer:

| origin | deals |
| --- | --- |
| organic_search | 271 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select l.origin, count(*) as deals
from marketing_qualified_leads l
join closed_deals d using (mql_id)
where l.origin is not null
group by l.origin
order by deals desc
limit 1
```

```sparql
SELECT ?origin (COUNT(?d) AS ?deals) WHERE {
  ?lead ex:hasOrigin/rdfs:label ?origin ;
  ex:convertedTo ?d
} GROUP BY ?origin ORDER BY DESC(?deals) LIMIT 1
```

</details>

### Q10

**What are the three most common business types among closed deals, with their deal counts?**

Answer:

| business type | deals |
| --- | --- |
| reseller | 587 |
| manufacturer | 242 |
| other | 3 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select business_type, count(*) as deals
from closed_deals
where business_type is not null
group by business_type
order by deals desc
limit 3
```

```sparql
SELECT ?business_type (COUNT(?d) AS ?deals) WHERE {
  ?d ex:hasBusinessType/rdfs:label ?business_type
} GROUP BY ?business_type ORDER BY DESC(?deals) LIMIT 3
```

</details>

### Q11

**How many closed deals led to a seller who has sold at least one order item?**

Answer: **380**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as deals
from closed_deals d
where exists (select 1
from order_items i
where i.seller_id = d.seller_id)
```

```sparql
SELECT (COUNT(?d) AS ?deals) WHERE {
  ?d ex:producesSeller ?s FILTER EXISTS {
    ?i ex:soldBy ?s
  }
}
```

</details>

### Q12

**Which three product categories (English names) sold the most order items, and how many items did each sell?**

Answer:

| category | items |
| --- | --- |
| bed_bath_table | 11,115 |
| health_beauty | 9,670 |
| sports_leisure | 8,641 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select t.product_category_name_english as category, count(*) as items
from order_items i
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
group by 1
order by items desc
limit 3
```

```sparql
SELECT ?category (COUNT(?i) AS ?items) WHERE {
  ?i ex:ofProduct/ex:belongsToCategory/ex:englishName ?category
} GROUP BY ?category ORDER BY DESC(?items) LIMIT 3
```

</details>

### Q13

**How many order items were sold by sellers in Minas Gerais (MG) to customers in São Paulo state (SP)?**

Answer: **2,964**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as items
from order_items i
join sellers s using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where s.seller_state = 'MG' and c.customer_state = 'SP'
```

```sparql
SELECT (COUNT(?i) AS ?items) WHERE {
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:customerState "SP" .
  ?i ex:soldBy/ex:sellerState "MG"
}
```

</details>

### Q14

**Among orders containing at least one item in the 'computers_accessories' category, how many distinct orders used each payment type? Order by number of orders, highest first.**

Answer:

| payment type | orders |
| --- | --- |
| credit_card | 4,737 |
| boleto | 1,723 |
| voucher | 228 |
| debit_card | 138 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select p.payment_type, count(distinct p.order_id) as orders
from order_payments p
where p.order_id in (select i.order_id
from order_items i
join products pr using (product_id)
join product_category_name_translation t using (product_category_name)
where t.product_category_name_english = 'computers_accessories')
group by p.payment_type
order by orders desc
```

```sparql
SELECT ?payment_type (COUNT(DISTINCT ?o) AS ?orders) WHERE {
  ?o ex:containsItem ?i ;
  ex:hasPayment ?p .
  ?i ex:ofProduct/ex:belongsToCategory/ex:englishName "computers_accessories" .
  ?p ex:paymentType ?payment_type
} GROUP BY ?payment_type ORDER BY DESC(?orders)
```

</details>

### Q15

**How many reviews with a score of 5 belong to orders that were delivered to the customer after the estimated delivery timestamp?**

Answer: **1,711**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as reviews
from order_reviews r
join orders o using (order_id)
where r.review_score = 5 and o.order_delivered_customer_date > o.order_estimated_delivery_date
```

```sparql
SELECT (COUNT(?r) AS ?reviews) WHERE {
  ?o ex:hasReview ?r ;
  ex:orderDeliveredCustomerDate ?d ;
  ex:orderEstimatedDeliveryDate ?e .
  ?r ex:reviewScore 5 FILTER(?d > ?e)
}
```

</details>

## Aggregation (8)

### Q16

**What percentage of leads converted into a closed deal for each of these origins: email, organic_search, paid_search, social? Order by origin name.**

Answer:

| origin | conversion pct |
| --- | --- |
| email | 3.04 |
| organic_search | 11.80 |
| paid_search | 12.30 |
| social | 5.56 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select l.origin, 100.0 * count(d.mql_id) / count(*) as conversion_pct
from marketing_qualified_leads l
left join closed_deals d using (mql_id)
where l.origin in ('email','organic_search','paid_search','social')
group by l.origin
order by l.origin
```

```sparql
SELECT ?origin (100.0 * COUNT(?d) / COUNT(?lead) AS ?conversion_pct) WHERE {
  ?lead ex:hasOrigin/rdfs:label ?origin FILTER(?origin IN ("email","organic_search","paid_search","social")) OPTIONAL {
    ?lead ex:convertedTo ?d
  }
} GROUP BY ?origin ORDER BY ?origin
```

</details>

### Q17

**On average, how many calendar days passed between a lead's first contact date and the date its deal was won? Include every closed deal.**

Answer: **48.44**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(d.won_date::date - l.first_contact_date) as avg_days
from marketing_qualified_leads l
join closed_deals d using (mql_id)
```

```sparql
SELECT (AVG(?days) AS ?avg_days) WHERE {
  ?lead ex:firstContactDate ?first ;
  ex:convertedTo/ex:wonDate ?won .
  BIND(xsd:dateTime(CONCAT(SUBSTR(STR(?won),1,10),"T00:00:00")) AS ?wonDay) BIND(xsd:dateTime(CONCAT(STR(?first),"T00:00:00")) AS ?firstDay) BIND(IF(?wonDay < ?firstDay, -1, 1) * ABS(fn:days-from-duration(?wonDay - ?firstDay)) AS ?days)
}
```

</details>

### Q18

**Among business segments with at least 30 closed deals, which three have the shortest average number of calendar days from first contact to won date, and what is each average?**

Answer:

| segment | avg days |
| --- | --- |
| pet | 29.13 |
| health_beauty | 35.05 |
| home_decor | 50.09 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select d.business_segment as segment, avg(d.won_date::date - l.first_contact_date) as avg_days
from marketing_qualified_leads l
join closed_deals d using (mql_id)
where d.business_segment is not null
group by 1
having count(*) >= 30
order by avg_days
limit 3
```

```sparql
SELECT ?segment (AVG(?days) AS ?avg_days) WHERE {
  ?lead ex:firstContactDate ?first ;
  ex:convertedTo ?d .
  ?d ex:wonDate ?won ;
  ex:hasBusinessSegment/rdfs:label ?segment .
  BIND(xsd:dateTime(CONCAT(SUBSTR(STR(?won),1,10),"T00:00:00")) AS ?wonDay) BIND(xsd:dateTime(CONCAT(STR(?first),"T00:00:00")) AS ?firstDay) BIND(IF(?wonDay < ?firstDay, -1, 1) * ABS(fn:days-from-duration(?wonDay - ?firstDay)) AS ?days)
} GROUP BY ?segment HAVING (COUNT(?d) >= 30) ORDER BY ?avg_days LIMIT 3
```

</details>

### Q19

**What is the average review score for delivered orders that reached the customer after the estimated delivery timestamp?**

Answer: **2.57**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(r.review_score) as avg_score
from order_reviews r
join orders o using (order_id)
where o.order_status = 'delivered' and o.order_delivered_customer_date > o.order_estimated_delivery_date
```

```sparql
SELECT (AVG(?s) AS ?avg_score) WHERE {
  ?o ex:orderStatus "delivered" ;
  ex:orderDeliveredCustomerDate ?d ;
  ex:orderEstimatedDeliveryDate ?e ;
  ex:hasReview/ex:reviewScore ?s FILTER(?d > ?e)
}
```

</details>

### Q20

**Which month of 2018 (by purchase date) had the highest total item price from delivered orders, and what was that total?**

Answer:

| month | revenue |
| --- | --- |
| 5 | 977,544.69 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select extract(month from o.order_purchase_timestamp)::int as month, sum(i.price) as revenue
from orders o
join order_items i using (order_id)
where o.order_status = 'delivered' and o.order_purchase_timestamp >= '2018-01-01' and o.order_purchase_timestamp < '2019-01-01'
group by 1
order by revenue desc
limit 1
```

```sparql
SELECT ?month (SUM(?price) AS ?revenue) WHERE {
  ?o ex:orderStatus "delivered" ;
  ex:orderPurchaseTimestamp ?t ;
  ex:containsItem/ex:price ?price FILTER(YEAR(?t) = 2018) BIND(MONTH(?t) AS ?month)
} GROUP BY ?month ORDER BY DESC(?revenue) LIMIT 1
```

</details>

### Q21

**What is the average number of installments for payments of type 'credit_card'?**

Answer: **3.51**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(payment_installments) as avg_installments
from order_payments
where payment_type = 'credit_card'
```

```sparql
SELECT (AVG(?n) AS ?avg_installments) WHERE {
  ?p ex:paymentType "credit_card" ;
  ex:paymentInstallments ?n
}
```

</details>

### Q22

**What is the average freight value per order item for customers in the state of Amazonas (AM)?**

Answer: **33.21**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(i.freight_value) as avg_freight
from order_items i
join orders o using (order_id)
join customers c using (customer_id)
where c.customer_state = 'AM'
```

```sparql
SELECT (AVG(?f) AS ?avg_freight) WHERE {
  ?o ex:placedBy/ex:customerState "AM" ;
  ex:containsItem/ex:freightValue ?f
}
```

</details>

### Q23

**How many people (unique customer IDs) placed more than one order?**

Answer: **2,997**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as customers
from (select c.customer_unique_id
from customers c
join orders o using (customer_id)
group by 1
having count(*) > 1) x
```

```sparql
SELECT (COUNT(*) AS ?customers) WHERE {
  SELECT ?u WHERE {
    ?o ex:placedBy/ex:customerUniqueId ?u
  } GROUP BY ?u HAVING (COUNT(?o) > 1)
}
```

</details>

## Multi-hop (7)

### Q24

**What is the total item price of everything sold by sellers acquired through social media (lead origin 'social')?**

Answer: **43,477.99**

<details>
<summary>SQL and SPARQL</summary>

```sql
select sum(i.price) as revenue
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
where l.origin = 'social'
```

```sparql
SELECT (SUM(?price) AS ?revenue) WHERE {
  ?lead ex:hasOrigin/rdfs:label "social" ;
  ex:convertedTo/ex:producesSeller ?seller .
  ?i ex:soldBy ?seller ;
  ex:price ?price
}
```

</details>

### Q25

**Which lead origin generated the most item revenue (sum of item price) through the sellers it produced? Give the origin and its revenue. Treat 'unknown' as an origin like any other.**

Answer:

| origin | revenue |
| --- | --- |
| unknown | 213,742.70 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select l.origin, sum(i.price) as revenue
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
where l.origin is not null
group by 1
order by revenue desc
limit 1
```

```sparql
SELECT ?origin (SUM(?price) AS ?revenue) WHERE {
  ?lead ex:hasOrigin/rdfs:label ?origin ;
  ex:convertedTo/ex:producesSeller ?seller .
  ?i ex:soldBy ?seller ;
  ex:price ?price
} GROUP BY ?origin ORDER BY DESC(?revenue) LIMIT 1
```

</details>

### Q26

**Which three business segments have sellers with the highest total item revenue (sum of item price), and what is each total?**

Answer:

| segment | revenue |
| --- | --- |
| watches | 117,278.87 |
| health_beauty | 90,835.82 |
| household_utilities | 51,568.76 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select d.business_segment as segment, sum(i.price) as revenue
from closed_deals d
join order_items i using (seller_id)
where d.business_segment is not null
group by 1
order by revenue desc
limit 3
```

```sparql
SELECT ?segment (SUM(?price) AS ?revenue) WHERE {
  ?d ex:hasBusinessSegment/rdfs:label ?segment ;
  ex:producesSeller ?s .
  ?i ex:soldBy ?s ;
  ex:price ?price
} GROUP BY ?segment ORDER BY DESC(?revenue) LIMIT 3
```

</details>

### Q27

**How many unique customers (people) bought from sellers acquired through paid search (lead origin 'paid_search')?**

Answer: **1,234**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(distinct c.customer_unique_id) as customers
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where l.origin = 'paid_search'
```

```sparql
SELECT (COUNT(DISTINCT ?u) AS ?customers) WHERE {
  ?lead ex:hasOrigin/rdfs:label "paid_search" ;
  ex:convertedTo/ex:producesSeller ?s .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:customerUniqueId ?u
}
```

</details>

### Q28

**What is the total payment value of orders containing at least one item sold by a seller whose business type is 'manufacturer'? Count each payment once.**

Answer: **97,914.78**

<details>
<summary>SQL and SPARQL</summary>

```sql
select sum(p.payment_value) as total_paid
from order_payments p
where p.order_id in (select i.order_id
from closed_deals d
join order_items i using (seller_id)
where d.business_type = 'manufacturer')
```

```sparql
SELECT (SUM(?v) AS ?total_paid) WHERE {
  {
    SELECT DISTINCT ?o WHERE {
      ?d ex:hasBusinessType/rdfs:label "manufacturer" ;
      ex:producesSeller ?s .
      ?i ex:soldBy ?s .
      ?o ex:containsItem ?i
    }
  } ?o ex:hasPayment/ex:paymentValue ?v
}
```

</details>

### Q29

**What is the average score of reviews on orders that include an item from a seller acquired through organic search (lead origin 'organic_search')? Count each review once.**

Answer: **4.36**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(review_score) as avg_score
from order_reviews
where order_id in (select i.order_id
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
where l.origin = 'organic_search')
```

```sparql
SELECT (AVG(?score) AS ?avg_score) WHERE {
  {
    SELECT DISTINCT ?o WHERE {
      ?lead ex:hasOrigin/rdfs:label "organic_search" ;
      ex:convertedTo/ex:producesSeller ?s .
      ?i ex:soldBy ?s .
      ?o ex:containsItem ?i
    }
  } ?o ex:hasReview/ex:reviewScore ?score
}
```

</details>

### Q30

**How many geolocation records fall in the zip code areas of sellers acquired through the funnel? Count each record once.**

Answer: **33,186**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as records
from geolocation
where geolocation_zip_code_prefix in (select s.seller_zip_code_prefix
from closed_deals d
join sellers s using (seller_id))
```

```sparql
SELECT (COUNT(DISTINCT ?g) AS ?records) WHERE {
  ?d ex:producesSeller/ex:locatedIn ?z .
  ?g ex:inZipArea ?z
}
```

</details>
