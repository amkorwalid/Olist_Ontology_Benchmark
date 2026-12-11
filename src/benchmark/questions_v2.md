# Benchmark questions

A readable copy of [`questions_v2.json`](questions_v2.json). Status: frozen on 2026-12-11.

- Money is in Brazilian reais (BRL). Revenue means the sum of order item prices, without freight.
- Row order matters; column names and column order do not. Numbers are compared to 2 decimals.
- Each answer was returned by both the SQL and the SPARQL query.

## Overview

| ID | Level | Question |
| --- | --- | --- |
| [Q001](#q001) | Direct | How many orders purchased in 2017 have no customer delivery date recorded? |
| [Q002](#q002) | Direct | How many orders with the status 'delivered' reached the customer after their estimated delivery date? |
| [Q003](#q003) | Direct | How many order items have a freight value higher than their price? |
| [Q004](#q004) | Direct | What percentage (0 to 100) of reviews include a comment message? |
| [Q005](#q005) | Direct | In 2018, which hour of the day (0 to 23) had the most order purchases, and how many orders were placed in that hour? |
| [Q006](#q006) | Direct | How many products have a volume (length × height × width) above 50,000 cubic centimetres while weighing less than 1,000 grams? |
| [Q007](#q007) | Direct | How many marketing qualified leads first contacted Olist between 1 January and 31 March 2018 (inclusive) and have no origin recorded? |
| [Q008](#q008) | Direct | What is the average declared monthly revenue of the closed deals that declared a monthly revenue above 0? |
| [Q009](#q009) | Direct | How many zip code prefixes in the geolocation data have records in more than one state? |
| [Q010](#q010) | Direct | How many reviews were answered more than 7 days (168 hours) after they were created? |
| [Q011](#q011) | Join | How many order items were sold by a seller located in the same state as the customer who placed the order? |
| [Q012](#q012) | Join | How many order items were sold by a seller located in the same city and the same state as the customer who placed the order? |
| [Q013](#q013) | Join | How many distinct people (unique customer IDs) bought from at least one seller located in 'PR' and from at least one seller located in 'SC'? |
| [Q014](#q014) | Join | How many sellers acquired through a closed deal sold items to customers in each of the three states 'SP', 'RJ' and 'MG'? |
| [Q015](#q015) | Join | How many orders contain at least one item in the category 'bed_bath_table' and at least one item in the category 'furniture_decor' (English category names)? |
| [Q016](#q016) | Join | How many orders were paid with both a 'voucher' payment and a 'credit_card' payment? |
| [Q017](#q017) | Join | How many reviews with a score of 1 were given to orders with the status 'delivered' that reached the customer on or before the estimated delivery date? |
| [Q018](#q018) | Join | How many distinct products were bought by at least one customer in 'SP' and by at least one customer in 'RJ'? |
| [Q019](#q019) | Join | How many sellers sold at least one product in the category 'watches_gifts' and at least one in the category 'health_beauty' (English category names)? |
| [Q020](#q020) | Join | How many closed deals produced a seller who sold at least one item whose English product category name is exactly the deal's business segment? |
| [Q021](#q021) | Join | How many customers (customer IDs) are located in a zip code prefix where at least one seller is also located? |
| [Q022](#q022) | Join | How many order items were sold by sellers whose zip code prefix has no geolocation record? |
| [Q023](#q023) | Join | How many distinct product categories (English names) were sold by sellers acquired through leads with the origin 'social'? |
| [Q024](#q024) | Join | How many orders placed by customers in 'AM' contain at least one item from a seller located in 'SP'? |
| [Q025](#q025) | Join | How many orders contain the same product more than once (at least two order items of one product)? |
| [Q026](#q026) | Join | How many distinct people (unique customer IDs) placed an order that contains a product in the category 'baby' (English name) and gave that same order a review score of 1 or 2? |
| [Q027](#q027) | Join | How many products were sold both by at least one seller located in 'SP' and by at least one seller located outside 'SP'? |
| [Q028](#q028) | Join | How many orders were placed by a person (unique customer ID) who had already placed another order with an earlier purchase timestamp? |
| [Q029](#q029) | Join | How many leads arrived through a landing page from which no lead was ever converted into a closed deal? |
| [Q030](#q030) | Join | How many order items did sellers acquired through closed deals sell to customers located in the seller's own state? |
| [Q031](#q031) | Join | How many distinct people (unique customer IDs) bought from sellers whose closed deal has the business type 'manufacturer'? |
| [Q032](#q032) | Join | How many orders have at least one 'boleto' payment and contain at least one item whose freight value is higher than its price? |
| [Q033](#q033) | Join | How many sellers sold at least one item to a customer located in the same zip code prefix as the seller? |
| [Q034](#q034) | Join | How many products in the category 'computers_accessories' (English name) were never bought by a customer located in 'SP'? |
| [Q035](#q035) | Join | Which three customer states received items from the largest number of distinct sellers acquired through closed deals? Give each state and its number of such sellers. |
| [Q036](#q036) | Join | How many orders contain a product weighing more than 10,000 grams that was sold by a seller located in a different state from the customer who placed the order? |
| [Q037](#q037) | Join | How many order items in orders with the status 'delivered' were handed to the carrier after the item's shipping limit date? |
| [Q038](#q038) | Join | How many reviews were created before the purchase timestamp of the order they review? |
| [Q039](#q039) | Join | How many closed deals came from leads with the origin 'social' and produced a seller located in 'SP' who sold at least one item to a customer outside 'SP'? |
| [Q040](#q040) | Join | How many geolocation records lie in zip code prefixes where at least one customer and at least one seller are located? |
| [Q041](#q041) | Aggregation | What is the average number of items per order, over the orders that have at least one item? |
| [Q042](#q042) | Aggregation | What is the average total payment per order, where an order's total is the sum of its payment values? Use the orders that have at least one payment. |
| [Q043](#q043) | Aggregation | For each payment type with at least 1,000 payment records, what is the average payment value? Order from the highest average to the lowest. |
| [Q044](#q044) | Aggregation | Among product categories (English names) with at least 200 order items, which five have the highest average item price? Give each category and its average price. |
| [Q045](#q045) | Aggregation | Among orders with the status 'delivered' that have a customer delivery date, what percentage (0 to 100) reached the customer after the estimated delivery date? |
| [Q046](#q046) | Aggregation | Consider orders with the status 'delivered' that have a customer delivery date. Among customer states with at least 1,000 such orders, which three have the highest percentage (0 to 100) of them reaching the customer after the estimated delivery date? Give each state and its percentage. |
| [Q047](#q047) | Aggregation | For orders with exactly 1, 2 and 3 items, what is the average review score? Count every review of those orders. Give the number of items and the average score, ordered by the number of items. |
| [Q048](#q048) | Aggregation | Which calendar month (year and month of the purchase timestamp) had the most distinct people (unique customer IDs) placing orders? Give the year, the month number (1 to 12) and the number of people. |
| [Q049](#q049) | Aggregation | Among sellers with at least 50 order items, how many have an average review score below 3.5? A seller's average is taken over the reviews of the distinct orders that contain the seller's items, each review counted once per seller. |
| [Q050](#q050) | Aggregation | What is the largest number of orders placed by a single person (unique customer ID), and how many people placed exactly that many orders? |
| [Q051](#q051) | Aggregation | Among seller states with at least 1,000 order items, which three have the highest freight share, defined as the total freight value of their items divided by the total item price, times 100? Give each state and its share. |
| [Q052](#q052) | Aggregation | Among orders with more than one payment record, what is the average number of payment records per order? |
| [Q053](#q053) | Aggregation | For orders with the status 'delivered' that have a customer delivery date, what is the average number of full days (complete 24-hour periods) from purchase to delivery, for orders purchased in 2017 and in 2018 separately? Give the year and the average, ordered by year. |
| [Q054](#q054) | Aggregation | Among customer states with at least 500 orders that contain items, which state has the highest average order value, where an order's value is the sum of its items' price plus freight? Give the state and the average. |
| [Q055](#q055) | Aggregation | For each review score from 1 to 5, what is the average number of full days (complete 24-hour periods) from purchase to customer delivery of the reviewed orders? Use orders with the status 'delivered' that have a delivery date, and count every review. Give the score and the average, ordered by score. |
| [Q056](#q056) | Aggregation | Which three sellers had the highest total item revenue from orders purchased in 2018 (any order status)? Give each seller's city, state and revenue. |
| [Q057](#q057) | Aggregation | Over the orders that have at least one item, what are the maximum and the average number of distinct sellers per order? |
| [Q058](#q058) | Aggregation | For each purchase year, how many orders were placed and what was the total payment value of those orders? Give the year, the number of orders and the total, ordered by year. |
| [Q059](#q059) | Aggregation | For each purchase year, what percentage (0 to 100) of the orders have the status 'canceled'? Give the year and the percentage, ordered by year. |
| [Q060](#q060) | Aggregation | Which five product categories (English names) were sold by the largest number of distinct sellers? Give each category and its number of sellers. |
| [Q061](#q061) | Aggregation | Among product categories (English names) with at least 100 products that have a recorded weight, which has the highest average product weight in grams? Give the category and the average weight. |
| [Q062](#q062) | Aggregation | Among landing pages with at least 100 leads, what is the highest conversion rate (closed deals divided by leads, times 100), and how many leads did that landing page have? Give the rate and the number of leads. |
| [Q063](#q063) | Aggregation | For each lead type with at least 10 closed deals that declared a product catalog size, what is the average declared catalog size of those deals? Give the lead type and the average, from the highest average to the lowest. |
| [Q064](#q064) | Aggregation | Which sales rep (sr_id) closed the most deals? Give the sales rep, the number of deals and the percentage (0 to 100) of all closed deals that this represents. |
| [Q065](#q065) | Aggregation | For each month from January to May 2018, compare the deals won in that month with the leads that first contacted Olist in that month. Which month had the highest ratio of won deals to new leads, times 100? Give the month number and the ratio. |
| [Q066](#q066) | Aggregation | How many order items fall into each price band: under 50, 50 to under 100, 100 to under 500, and 500 or more? Give each band's lower bound (0, 50, 100 or 500) and its number of items, ordered by lower bound. |
| [Q067](#q067) | Aggregation | Which three customer cities (a city together with its state) have the most distinct people (unique customer IDs)? Give the city, the state and the number of people. |
| [Q068](#q068) | Aggregation | Comparing each month of 2017 from February to December with the month before it, which month had the largest increase in the number of orders purchased? Give the month number and the increase. |
| [Q069](#q069) | Aggregation | What percentage (0 to 100) of the total item revenue comes from the ten sellers with the highest item revenue? |
| [Q070](#q070) | Aggregation | How many products were sold at more than one distinct price? |
| [Q071](#q071) | Combined | For each lead origin, compute the item revenue per closed deal: the total item revenue of the sellers produced by that origin's closed deals, divided by the origin's number of closed deals (deals whose seller sold nothing count too). Which three origins have the highest value? Give each origin and its revenue per deal. |
| [Q072](#q072) | Combined | Among business segments whose acquired sellers' orders received at least 100 reviews, which three have the highest average review score? Count each review once per segment, even if the order has several items from the segment's sellers. Give each segment and its average. |
| [Q073](#q073) | Combined | For closed deals whose lead behaviour profile is exactly one of 'cat', 'eagle', 'wolf' or 'shark', what is the average item revenue per deal for each profile, counting deals whose seller sold nothing as 0? Give the profile and the average, from the highest average to the lowest. |
| [Q074](#q074) | Combined | Which sales development rep (sdr_id) qualified the closed deals whose sellers generated the most total item revenue? Give the SDR and the revenue. |
| [Q075](#q075) | Combined | Consider the orders with the status 'delivered' and a customer delivery date that contain items from sellers acquired through closed deals. Among lead origins with at least 300 such orders, which origin has the highest percentage (0 to 100) of those orders reaching the customer after the estimated delivery date? Count each order once per origin. Give the origin and the percentage. |
| [Q076](#q076) | Combined | How many distinct people (unique customer IDs) bought from sellers whose closed deal declared has_gtin as true, and how many from sellers whose deal declared it as false? Give the has_gtin value and the number of people, from the most people to the fewest. |
| [Q077](#q077) | Combined | Take the landing page whose leads were converted into the most closed deals. How many closed deals did it produce, and what total item revenue did the sellers from those deals generate? |
| [Q078](#q078) | Combined | What total item revenue did sellers acquired through closed deals make in the first 90 days after their deal's won date, counting orders purchased from the won date (inclusive) up to 90 days later (exclusive)? |
| [Q079](#q079) | Combined | For sellers acquired through leads with the origin 'paid_search', which product category (English name) generated the most item revenue? Give the category and the revenue. |
| [Q080](#q080) | Combined | Which three customer states bought the most order items from sellers acquired through leads with the origin 'organic_search'? Give each state and its number of items. |
| [Q081](#q081) | Combined | How many people (unique customer IDs) who placed more than one order bought at least once from a seller acquired through a closed deal? |
| [Q082](#q082) | Combined | For each business type, give the number of closed deals, the number of those deals whose seller sold at least one item, and the total item revenue of those sellers. Order from the most deals to the fewest. |
| [Q083](#q083) | Combined | What is the average total payment of the orders that contain at least one item from a seller acquired through a closed deal? An order's total payment is the sum of its payment values; count each order once. |
| [Q084](#q084) | Combined | Among lead origins whose acquired sellers sold at least 1,000 order items, which origin has the highest freight share on those items (total freight value divided by total item price, times 100)? Give the origin and the share. |
| [Q085](#q085) | Combined | In which month of 2018 (by purchase date) did sellers acquired through closed deals make the most item revenue? Give the month number and the revenue. |
| [Q086](#q086) | Combined | For the three sellers acquired through closed deals with the highest total item revenue, give each seller's lead origin, business segment and revenue, from the highest revenue to the lowest. |
| [Q087](#q087) | Combined | What percentage (0 to 100) of the item revenue of sellers acquired through closed deals came from customers located in the seller's own state? |
| [Q088](#q088) | Combined | Among business segments with at least 20 closed deals, which segment has the highest percentage (0 to 100) of deals whose seller sold at least one item? Give the segment and the percentage. |
| [Q089](#q089) | Combined | Among sellers acquired through closed deals that sold at least one item, what is the average number of distinct product categories (English names) each sold? Items whose product has no category add no category. |
| [Q090](#q090) | Combined | Which sales rep (sr_id) closed deals whose sellers' orders received the most reviews with a score of 1? Count each review once per sales rep. Give the sales rep and the number of reviews. |
| [Q091](#q091) | Combined | For each lead type whose acquired sellers' orders received at least 100 reviews, what is the average review score? Count each review once per lead type. Give the lead type and the average, from the highest to the lowest. |
| [Q092](#q092) | Combined | How many distinct customer zip code prefixes without any geolocation record belong to customers who bought from sellers acquired through closed deals? |
| [Q093](#q093) | Combined | Which lead origin's acquired sellers had the most distinct orders paid at least partly with 'boleto'? Give the origin and the number of orders. |
| [Q094](#q094) | Combined | How many sellers acquired through closed deals made their first sale less than 30 days after their deal's won date? A seller's first sale is the earliest purchase timestamp of an order containing one of its items. |
| [Q095](#q095) | Combined | For sellers acquired through closed deals that made at least one sale, what is the average number of full days (complete 24-hour periods) from the deal's won date to the seller's first sale? A seller's first sale is the earliest purchase timestamp of an order containing one of its items. |
| [Q096](#q096) | Combined | Among product categories (English names) with at least 1,000 order items, which three have the highest percentage (0 to 100) of their item revenue coming from sellers acquired through closed deals? Give each category and its percentage. |
| [Q097](#q097) | Combined | How many people (unique customer IDs) bought from sellers acquired through leads of at least two different origins? |
| [Q098](#q098) | Combined | For each lead origin, count the distinct customer cities (a city together with its state) its acquired sellers sold to. Which three origins reached the most cities? Give each origin and its number of cities. |
| [Q099](#q099) | Combined | Among business segments with at least 200 orders containing items from their acquired sellers, which segment has the highest average order value, where an order's value is the sum of the prices of the items from that segment's sellers in the order? Give the segment and the average. |
| [Q100](#q100) | Combined | For leads that first contacted Olist in 2018 and were converted into closed deals, what item revenue did their sellers generate from orders purchased in 2018, by lead origin? Give the three origins with the most revenue and their revenue. |

All SPARQL queries below start with these prefixes:

```sparql
PREFIX ex: <http://example.org/olist#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX fn: <http://www.w3.org/2005/xpath-functions#>
```

## Direct (10)

### Q001

**How many orders purchased in 2017 have no customer delivery date recorded?**

Answer: **1,675**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as orders
from orders
where order_purchase_timestamp >= '2017-01-01' and order_purchase_timestamp < '2018-01-01' and order_delivered_customer_date is null
```

```sparql
SELECT (COUNT(?o) AS ?orders) WHERE {
  ?o a ex:Order ;
  ex:orderPurchaseTimestamp ?t FILTER(YEAR(?t) = 2017) FILTER NOT EXISTS {
    ?o ex:orderDeliveredCustomerDate ?d
  }
}
```

</details>

### Q002

**How many orders with the status 'delivered' reached the customer after their estimated delivery date?**

Answer: **7,826**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as orders
from orders o
where o.order_status = 'delivered' and o.order_delivered_customer_date > o.order_estimated_delivery_date
```

```sparql
SELECT (COUNT(?o) AS ?orders) WHERE {
  ?o ex:orderStatus "delivered" ;
  ex:orderDeliveredCustomerDate ?d ;
  ex:orderEstimatedDeliveryDate ?e FILTER(?d > ?e)
}
```

</details>

### Q003

**How many order items have a freight value higher than their price?**

Answer: **4,124**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as items
from order_items
where freight_value > price
```

```sparql
SELECT (COUNT(?i) AS ?items) WHERE {
  ?i ex:price ?p ;
  ex:freightValue ?f FILTER(?f > ?p)
}
```

</details>

### Q004

**What percentage (0 to 100) of reviews include a comment message?**

Answer: **41.27**

<details>
<summary>SQL and SPARQL</summary>

```sql
select 100.0 * count(review_comment_message) / count(*) as pct
from order_reviews
```

```sparql
SELECT ((100 * SUM(IF(BOUND(?m), 1, 0)) / COUNT(?r)) AS ?pct) WHERE {
  ?r a ex:Review OPTIONAL {
    ?r ex:reviewCommentMessage ?m
  }
}
```

</details>

### Q005

**In 2018, which hour of the day (0 to 23) had the most order purchases, and how many orders were placed in that hour?**

Answer:

| hour | orders |
| --- | --- |
| 16 | 3,693 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select extract(hour
from order_purchase_timestamp)::int as hour, count(*) as orders
from orders
where order_purchase_timestamp >= '2018-01-01' and order_purchase_timestamp < '2019-01-01'
group by 1
order by orders desc
limit 1
```

```sparql
SELECT ?hour (COUNT(?o) AS ?orders) WHERE {
  ?o ex:orderPurchaseTimestamp ?t FILTER(YEAR(?t) = 2018) BIND(HOURS(?t) AS ?hour)
} GROUP BY ?hour ORDER BY DESC(?orders) LIMIT 1
```

</details>

### Q006

**How many products have a volume (length × height × width) above 50,000 cubic centimetres while weighing less than 1,000 grams?**

Answer: **56**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as products
from products
where product_length_cm * product_height_cm * product_width_cm > 50000 and product_weight_g < 1000
```

```sparql
SELECT (COUNT(?p) AS ?products) WHERE {
  ?p ex:productLengthCm ?l ;
  ex:productHeightCm ?h ;
  ex:productWidthCm ?w ;
  ex:productWeightG ?g FILTER(?l * ?h * ?w > 50000 && ?g < 1000)
}
```

</details>

### Q007

**How many marketing qualified leads first contacted Olist between 1 January and 31 March 2018 (inclusive) and have no origin recorded?**

Answer: **21**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as leads
from marketing_qualified_leads
where first_contact_date between '2018-01-01' and '2018-03-31' and origin is null
```

```sparql
SELECT (COUNT(?l) AS ?leads) WHERE {
  ?l a ex:Lead ;
  ex:firstContactDate ?d FILTER(?d >= "2018-01-01"^^xsd:date && ?d <= "2018-03-31"^^xsd:date) FILTER NOT EXISTS {
    ?l ex:hasOrigin ?o
  }
}
```

</details>

### Q008

**What is the average declared monthly revenue of the closed deals that declared a monthly revenue above 0?**

Answer: **1,372,977.91**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(declared_monthly_revenue) as avg_revenue
from closed_deals
where declared_monthly_revenue > 0
```

```sparql
SELECT (AVG(?r) AS ?avg_revenue) WHERE {
  ?d ex:declaredMonthlyRevenue ?r FILTER(?r > 0)
}
```

</details>

### Q009

**How many zip code prefixes in the geolocation data have records in more than one state?**

Answer: **8**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as zip_prefixes
from (select geolocation_zip_code_prefix
from geolocation
group by 1
having count(distinct geolocation_state) > 1) x
```

```sparql
SELECT (COUNT(*) AS ?zip_prefixes) WHERE {
  SELECT ?z WHERE {
    ?g ex:inZipArea ?z ;
    ex:geoState ?s
  } GROUP BY ?z HAVING (COUNT(DISTINCT ?s) > 1)
}
```

</details>

### Q010

**How many reviews were answered more than 7 days (168 hours) after they were created?**

Answer: **4,914**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as reviews
from order_reviews
where review_answer_timestamp > review_creation_date + interval '7 days'
```

```sparql
SELECT (COUNT(?r) AS ?reviews) WHERE {
  ?r ex:reviewCreationDate ?c ;
  ex:reviewAnswerTimestamp ?a FILTER(?a > ?c + "P7D"^^xsd:dayTimeDuration)
}
```

</details>

## Join (30)

### Q011

**How many order items were sold by a seller located in the same state as the customer who placed the order?**

Answer: **40,756**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as items
from order_items i
join sellers s using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where s.seller_state = c.customer_state
```

```sparql
SELECT (COUNT(?i) AS ?items) WHERE {
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:customerState ?st .
  ?i ex:soldBy/ex:sellerState ?st
}
```

</details>

### Q012

**How many order items were sold by a seller located in the same city and the same state as the customer who placed the order?**

Answer: **5,848**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as items
from order_items i
join sellers s using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where s.seller_state = c.customer_state and s.seller_city = c.customer_city
```

```sparql
SELECT (COUNT(?i) AS ?items) WHERE {
  ?o ex:containsItem ?i ;
  ex:placedBy ?c .
  ?c ex:customerCity ?city ;
  ex:customerState ?st .
  ?i ex:soldBy ?s .
  ?s ex:sellerCity ?city ;
  ex:sellerState ?st
}
```

</details>

### Q013

**How many distinct people (unique customer IDs) bought from at least one seller located in 'PR' and from at least one seller located in 'SC'?**

Answer: **28**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as people
from (select c.customer_unique_id
from customers c
join orders o using (customer_id)
join order_items i using (order_id)
join sellers s using (seller_id)
where s.seller_state in ('PR', 'SC')
group by 1
having count(distinct s.seller_state) = 2) x
```

```sparql
SELECT (COUNT(*) AS ?people) WHERE {
  SELECT ?u WHERE {
    ?o ex:placedBy/ex:customerUniqueId ?u ;
    ex:containsItem/ex:soldBy/ex:sellerState ?st FILTER(?st IN ("PR", "SC"))
  } GROUP BY ?u HAVING (COUNT(DISTINCT ?st) = 2)
}
```

</details>

### Q014

**How many sellers acquired through a closed deal sold items to customers in each of the three states 'SP', 'RJ' and 'MG'?**

Answer: **106**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as sellers
from (select d.seller_id
from closed_deals d
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where c.customer_state in ('SP', 'RJ', 'MG')
group by 1
having count(distinct c.customer_state) = 3) x
```

```sparql
SELECT (COUNT(*) AS ?sellers) WHERE {
  SELECT ?s WHERE {
    ?d ex:producesSeller ?s .
    ?i ex:soldBy ?s .
    ?o ex:containsItem ?i ;
    ex:placedBy/ex:customerState ?st FILTER(?st IN ("SP", "RJ", "MG"))
  } GROUP BY ?s HAVING (COUNT(DISTINCT ?st) = 3)
}
```

</details>

### Q015

**How many orders contain at least one item in the category 'bed_bath_table' and at least one item in the category 'furniture_decor' (English category names)?**

Answer: **70**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as orders
from orders o
where exists (select 1
from order_items i
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
where i.order_id = o.order_id and t.product_category_name_english = 'bed_bath_table') and exists (select 1
from order_items i
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
where i.order_id = o.order_id and t.product_category_name_english = 'furniture_decor')
```

```sparql
SELECT (COUNT(DISTINCT ?o) AS ?orders) WHERE {
  ?o ex:containsItem/ex:ofProduct/ex:belongsToCategory/ex:englishName "bed_bath_table" .
  ?o ex:containsItem/ex:ofProduct/ex:belongsToCategory/ex:englishName "furniture_decor"
}
```

</details>

### Q016

**How many orders were paid with both a 'voucher' payment and a 'credit_card' payment?**

Answer: **2,245**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as orders
from (select order_id
from order_payments
where payment_type in ('voucher', 'credit_card')
group by 1
having count(distinct payment_type) = 2) x
```

```sparql
SELECT (COUNT(DISTINCT ?o) AS ?orders) WHERE {
  ?o ex:hasPayment/ex:paymentType "voucher" ;
  ex:hasPayment/ex:paymentType "credit_card"
}
```

</details>

### Q017

**How many reviews with a score of 1 were given to orders with the status 'delivered' that reached the customer on or before the estimated delivery date?**

Answer: **5,851**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as reviews
from order_reviews r
join orders o using (order_id)
where r.review_score = 1 and o.order_status = 'delivered' and o.order_delivered_customer_date <= o.order_estimated_delivery_date
```

```sparql
SELECT (COUNT(?r) AS ?reviews) WHERE {
  ?o ex:orderStatus "delivered" ;
  ex:orderDeliveredCustomerDate ?d ;
  ex:orderEstimatedDeliveryDate ?e ;
  ex:hasReview ?r .
  ?r ex:reviewScore 1 FILTER(?d <= ?e)
}
```

</details>

### Q018

**How many distinct products were bought by at least one customer in 'SP' and by at least one customer in 'RJ'?**

Answer: **4,290**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as products
from (select i.product_id
from order_items i
join orders o using (order_id)
join customers c using (customer_id)
where c.customer_state in ('SP', 'RJ')
group by 1
having count(distinct c.customer_state) = 2) x
```

```sparql
SELECT (COUNT(*) AS ?products) WHERE {
  SELECT ?p WHERE {
    ?o ex:placedBy/ex:customerState ?st ;
    ex:containsItem/ex:ofProduct ?p FILTER(?st IN ("SP", "RJ"))
  } GROUP BY ?p HAVING (COUNT(DISTINCT ?st) = 2)
}
```

</details>

### Q019

**How many sellers sold at least one product in the category 'watches_gifts' and at least one in the category 'health_beauty' (English category names)?**

Answer: **25**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as sellers
from (select i.seller_id
from order_items i
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
where t.product_category_name_english in ('watches_gifts', 'health_beauty')
group by 1
having count(distinct t.product_category_name_english) = 2) x
```

```sparql
SELECT (COUNT(*) AS ?sellers) WHERE {
  SELECT ?s WHERE {
    ?i ex:soldBy ?s ;
    ex:ofProduct/ex:belongsToCategory/ex:englishName ?cat FILTER(?cat IN ("watches_gifts", "health_beauty"))
  } GROUP BY ?s HAVING (COUNT(DISTINCT ?cat) = 2)
}
```

</details>

### Q020

**How many closed deals produced a seller who sold at least one item whose English product category name is exactly the deal's business segment?**

Answer: **85**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as deals
from closed_deals d
where exists (select 1
from order_items i
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
where i.seller_id = d.seller_id and t.product_category_name_english = d.business_segment)
```

```sparql
SELECT (COUNT(DISTINCT ?d) AS ?deals) WHERE {
  ?d ex:hasBusinessSegment/rdfs:label ?seg ;
  ex:producesSeller ?s .
  ?i ex:soldBy ?s ;
  ex:ofProduct/ex:belongsToCategory/ex:englishName ?seg
}
```

</details>

### Q021

**How many customers (customer IDs) are located in a zip code prefix where at least one seller is also located?**

Answer: **27,888**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as customers
from customers
where customer_zip_code_prefix in (select seller_zip_code_prefix
from sellers)
```

```sparql
SELECT (COUNT(DISTINCT ?c) AS ?customers) WHERE {
  ?c a ex:Customer ;
  ex:locatedIn ?z .
  FILTER EXISTS {
    ?s a ex:Seller ;
    ex:locatedIn ?z
  }
}
```

</details>

### Q022

**How many order items were sold by sellers whose zip code prefix has no geolocation record?**

Answer: **253**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as items
from order_items i
join sellers s using (seller_id)
where not exists (select 1
from geolocation g
where g.geolocation_zip_code_prefix = s.seller_zip_code_prefix)
```

```sparql
SELECT (COUNT(?i) AS ?items) WHERE {
  ?i ex:soldBy ?s .
  ?s ex:locatedIn ?z FILTER NOT EXISTS {
    ?g ex:inZipArea ?z
  }
}
```

</details>

### Q023

**How many distinct product categories (English names) were sold by sellers acquired through leads with the origin 'social'?**

Answer: **26**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(distinct t.product_category_name_english) as categories
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
where l.origin = 'social'
```

```sparql
SELECT (COUNT(DISTINCT ?cat) AS ?categories) WHERE {
  ?lead ex:hasOrigin/rdfs:label "social" ;
  ex:convertedTo/ex:producesSeller ?s .
  ?i ex:soldBy ?s ;
  ex:ofProduct/ex:belongsToCategory/ex:englishName ?cat
}
```

</details>

### Q024

**How many orders placed by customers in 'AM' contain at least one item from a seller located in 'SP'?**

Answer: **100**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(distinct o.order_id) as orders
from orders o
join customers c using (customer_id)
join order_items i using (order_id)
join sellers s using (seller_id)
where c.customer_state = 'AM' and s.seller_state = 'SP'
```

```sparql
SELECT (COUNT(DISTINCT ?o) AS ?orders) WHERE {
  ?o ex:placedBy/ex:customerState "AM" ;
  ex:containsItem/ex:soldBy/ex:sellerState "SP"
}
```

</details>

### Q025

**How many orders contain the same product more than once (at least two order items of one product)?**

Answer: **6,968**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(distinct order_id) as orders
from (select order_id, product_id
from order_items
group by 1, 2
having count(*) > 1) x
```

```sparql
SELECT (COUNT(DISTINCT ?o) AS ?orders) WHERE {
  ?o ex:containsItem ?i1, ?i2 .
  ?i1 ex:ofProduct ?p .
  ?i2 ex:ofProduct ?p FILTER(?i1 != ?i2)
}
```

</details>

### Q026

**How many distinct people (unique customer IDs) placed an order that contains a product in the category 'baby' (English name) and gave that same order a review score of 1 or 2?**

Answer: **458**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(distinct c.customer_unique_id) as people
from customers c
join orders o using (customer_id)
join order_reviews r using (order_id)
where r.review_score <= 2 and exists (select 1
from order_items i
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
where i.order_id = o.order_id and t.product_category_name_english = 'baby')
```

```sparql
SELECT (COUNT(DISTINCT ?u) AS ?people) WHERE {
  ?o ex:placedBy/ex:customerUniqueId ?u ;
  ex:hasReview/ex:reviewScore ?score ;
  ex:containsItem/ex:ofProduct/ex:belongsToCategory/ex:englishName "baby" FILTER(?score <= 2)
}
```

</details>

### Q027

**How many products were sold both by at least one seller located in 'SP' and by at least one seller located outside 'SP'?**

Answer: **482**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as products
from (select i.product_id
from order_items i
join sellers s using (seller_id)
group by 1
having bool_or(s.seller_state = 'SP') and bool_or(s.seller_state <> 'SP')) x
```

```sparql
SELECT (COUNT(DISTINCT ?p) AS ?products) WHERE {
  ?i1 ex:ofProduct ?p ;
  ex:soldBy/ex:sellerState "SP" .
  ?i2 ex:ofProduct ?p ;
  ex:soldBy/ex:sellerState ?st FILTER(?st != "SP")
}
```

</details>

### Q028

**How many orders were placed by a person (unique customer ID) who had already placed another order with an earlier purchase timestamp?**

Answer: **3,067**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as orders
from orders o
join customers c using (customer_id)
where exists (select 1
from orders o2
join customers c2 using (customer_id)
where c2.customer_unique_id = c.customer_unique_id and o2.order_purchase_timestamp < o.order_purchase_timestamp)
```

```sparql
SELECT (COUNT(DISTINCT ?o) AS ?orders) WHERE {
  ?o ex:placedBy/ex:customerUniqueId ?u ;
  ex:orderPurchaseTimestamp ?t .
  ?o2 ex:placedBy/ex:customerUniqueId ?u ;
  ex:orderPurchaseTimestamp ?t2 FILTER(?t2 < ?t)
}
```

</details>

### Q029

**How many leads arrived through a landing page from which no lead was ever converted into a closed deal?**

Answer: **1,460**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as leads
from marketing_qualified_leads l
where l.landing_page_id is not null and not exists (select 1
from marketing_qualified_leads l2
join closed_deals d using (mql_id)
where l2.landing_page_id = l.landing_page_id)
```

```sparql
SELECT (COUNT(?l) AS ?leads) WHERE {
  ?l ex:arrivedVia ?page FILTER NOT EXISTS {
    ?l2 ex:arrivedVia ?page ;
    ex:convertedTo ?d
  }
}
```

</details>

### Q030

**How many order items did sellers acquired through closed deals sell to customers located in the seller's own state?**

Answer: **2,114**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as items
from closed_deals d
join sellers s using (seller_id)
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where c.customer_state = s.seller_state
```

```sparql
SELECT (COUNT(?i) AS ?items) WHERE {
  ?d ex:producesSeller ?s .
  ?s ex:sellerState ?st .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:customerState ?st
}
```

</details>

### Q031

**How many distinct people (unique customer IDs) bought from sellers whose closed deal has the business type 'manufacturer'?**

Answer: **584**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(distinct c.customer_unique_id) as people
from closed_deals d
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where d.business_type = 'manufacturer'
```

```sparql
SELECT (COUNT(DISTINCT ?u) AS ?people) WHERE {
  ?d ex:hasBusinessType/rdfs:label "manufacturer" ;
  ex:producesSeller ?s .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:customerUniqueId ?u
}
```

</details>

### Q032

**How many orders have at least one 'boleto' payment and contain at least one item whose freight value is higher than its price?**

Answer: **865**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as orders
from orders o
where exists (select 1
from order_payments p
where p.order_id = o.order_id and p.payment_type = 'boleto') and exists (select 1
from order_items i
where i.order_id = o.order_id and i.freight_value > i.price)
```

```sparql
SELECT (COUNT(DISTINCT ?o) AS ?orders) WHERE {
  ?o ex:hasPayment/ex:paymentType "boleto" ;
  ex:containsItem ?i .
  ?i ex:price ?p ;
  ex:freightValue ?f FILTER(?f > ?p)
}
```

</details>

### Q033

**How many sellers sold at least one item to a customer located in the same zip code prefix as the seller?**

Answer: **21**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(distinct s.seller_id) as sellers
from sellers s
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where c.customer_zip_code_prefix = s.seller_zip_code_prefix
```

```sparql
SELECT (COUNT(DISTINCT ?s) AS ?sellers) WHERE {
  ?s ex:locatedIn ?z .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:locatedIn ?z
}
```

</details>

### Q034

**How many products in the category 'computers_accessories' (English name) were never bought by a customer located in 'SP'?**

Answer: **682**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as products
from products p
join product_category_name_translation t using (product_category_name)
where t.product_category_name_english = 'computers_accessories' and not exists (select 1
from order_items i
join orders o using (order_id)
join customers c using (customer_id)
where i.product_id = p.product_id and c.customer_state = 'SP')
```

```sparql
SELECT (COUNT(?p) AS ?products) WHERE {
  ?p ex:belongsToCategory/ex:englishName "computers_accessories" FILTER NOT EXISTS {
    ?i ex:ofProduct ?p .
    ?o ex:containsItem ?i ;
    ex:placedBy/ex:customerState "SP"
  }
}
```

</details>

### Q035

**Which three customer states received items from the largest number of distinct sellers acquired through closed deals? Give each state and its number of such sellers.**

Answer:

| state | sellers |
| --- | --- |
| SP | 316 |
| RJ | 174 |
| MG | 171 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select c.customer_state as state, count(distinct d.seller_id) as sellers
from closed_deals d
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
group by 1
order by sellers desc
limit 3
```

```sparql
SELECT ?state (COUNT(DISTINCT ?s) AS ?sellers) WHERE {
  ?d ex:producesSeller ?s .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:customerState ?state
} GROUP BY ?state ORDER BY DESC(?sellers) LIMIT 3
```

</details>

### Q036

**How many orders contain a product weighing more than 10,000 grams that was sold by a seller located in a different state from the customer who placed the order?**

Answer: **2,897**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(distinct o.order_id) as orders
from orders o
join customers c using (customer_id)
join order_items i using (order_id)
join products p using (product_id)
join sellers s using (seller_id)
where p.product_weight_g > 10000 and s.seller_state <> c.customer_state
```

```sparql
SELECT (COUNT(DISTINCT ?o) AS ?orders) WHERE {
  ?o ex:placedBy/ex:customerState ?cst ;
  ex:containsItem ?i .
  ?i ex:ofProduct/ex:productWeightG ?w ;
  ex:soldBy/ex:sellerState ?sst FILTER(?w > 10000 && ?sst != ?cst)
}
```

</details>

### Q037

**How many order items in orders with the status 'delivered' were handed to the carrier after the item's shipping limit date?**

Answer: **10,270**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as items
from order_items i
join orders o using (order_id)
where o.order_status = 'delivered' and o.order_delivered_carrier_date > i.shipping_limit_date
```

```sparql
SELECT (COUNT(?i) AS ?items) WHERE {
  ?o ex:orderStatus "delivered" ;
  ex:orderDeliveredCarrierDate ?c ;
  ex:containsItem ?i .
  ?i ex:shippingLimitDate ?limit FILTER(?c > ?limit)
}
```

</details>

### Q038

**How many reviews were created before the purchase timestamp of the order they review?**

Answer: **74**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as reviews
from order_reviews r
join orders o using (order_id)
where r.review_creation_date < o.order_purchase_timestamp
```

```sparql
SELECT (COUNT(?r) AS ?reviews) WHERE {
  ?o ex:hasReview ?r ;
  ex:orderPurchaseTimestamp ?t .
  ?r ex:reviewCreationDate ?c FILTER(?c < ?t)
}
```

</details>

### Q039

**How many closed deals came from leads with the origin 'social' and produced a seller located in 'SP' who sold at least one item to a customer outside 'SP'?**

Answer: **14**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as deals
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join sellers s using (seller_id)
where l.origin = 'social' and s.seller_state = 'SP' and exists (select 1
from order_items i
join orders o using (order_id)
join customers c using (customer_id)
where i.seller_id = d.seller_id and c.customer_state <> 'SP')
```

```sparql
SELECT (COUNT(DISTINCT ?d) AS ?deals) WHERE {
  ?lead ex:hasOrigin/rdfs:label "social" ;
  ex:convertedTo ?d .
  ?d ex:producesSeller ?s .
  ?s ex:sellerState "SP" .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:customerState ?st FILTER(?st != "SP")
}
```

</details>

### Q040

**How many geolocation records lie in zip code prefixes where at least one customer and at least one seller are located?**

Answer: **188,363**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as records
from geolocation g
where g.geolocation_zip_code_prefix in (select customer_zip_code_prefix
from customers) and g.geolocation_zip_code_prefix in (select seller_zip_code_prefix
from sellers)
```

```sparql
SELECT (COUNT(?g) AS ?records) WHERE {
  {
    SELECT DISTINCT ?z WHERE {
      ?s a ex:Seller ;
      ex:locatedIn ?z FILTER EXISTS {
        ?c a ex:Customer ;
        ex:locatedIn ?z
      }
    }
  } ?g ex:inZipArea ?z
}
```

</details>

## Aggregation (30)

### Q041

**What is the average number of items per order, over the orders that have at least one item?**

Answer: **1.14**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*)::numeric / count(distinct order_id) as avg_items
from order_items
```

```sparql
SELECT ((COUNT(?i) / COUNT(DISTINCT ?o)) AS ?avg_items) WHERE {
  ?o ex:containsItem ?i
}
```

</details>

### Q042

**What is the average total payment per order, where an order's total is the sum of its payment values? Use the orders that have at least one payment.**

Answer: **160.99**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(total) as avg_total
from (select order_id, sum(payment_value) as total
from order_payments
group by 1) x
```

```sparql
SELECT (AVG(?total) AS ?avg_total) WHERE {
  SELECT ?o (SUM(?v) AS ?total) WHERE {
    ?o ex:hasPayment ?p .
    ?p ex:paymentValue ?v
  } GROUP BY ?o
}
```

</details>

### Q043

**For each payment type with at least 1,000 payment records, what is the average payment value? Order from the highest average to the lowest.**

Answer:

| payment type | avg value |
| --- | --- |
| credit_card | 163.32 |
| boleto | 145.03 |
| debit_card | 142.57 |
| voucher | 65.70 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select payment_type, avg(payment_value) as avg_value
from order_payments
group by 1
having count(*) >= 1000
order by avg_value desc
```

```sparql
SELECT ?type (AVG(?v) AS ?avg_value) WHERE {
  ?p ex:paymentType ?type ;
  ex:paymentValue ?v
} GROUP BY ?type HAVING (COUNT(?p) >= 1000) ORDER BY DESC(?avg_value)
```

</details>

### Q044

**Among product categories (English names) with at least 200 order items, which five have the highest average item price? Give each category and its average price.**

Answer:

| category | avg price |
| --- | --- |
| computers | 1,098.34 |
| home_appliances_2 | 476.12 |
| agro_industry_and_commerce | 342.12 |
| musical_instruments | 281.62 |
| small_appliances | 280.78 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select t.product_category_name_english as category, avg(i.price) as avg_price
from order_items i
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
group by 1
having count(*) >= 200
order by avg_price desc
limit 5
```

```sparql
SELECT ?category (AVG(?price) AS ?avg_price) WHERE {
  ?i ex:price ?price ;
  ex:ofProduct/ex:belongsToCategory/ex:englishName ?category
} GROUP BY ?category HAVING (COUNT(?i) >= 200) ORDER BY DESC(?avg_price) LIMIT 5
```

</details>

### Q045

**Among orders with the status 'delivered' that have a customer delivery date, what percentage (0 to 100) reached the customer after the estimated delivery date?**

Answer: **8.11**

<details>
<summary>SQL and SPARQL</summary>

```sql
select 100.0 * count(*) filter (where o.order_delivered_customer_date > o.order_estimated_delivery_date) / count(*) as pct_late
from orders o
where o.order_status = 'delivered' and o.order_delivered_customer_date is not null
```

```sparql
SELECT ((100 * SUM(IF(?d > ?e, 1, 0)) / COUNT(?o)) AS ?pct_late) WHERE {
  ?o ex:orderStatus "delivered" ;
  ex:orderDeliveredCustomerDate ?d ;
  ex:orderEstimatedDeliveryDate ?e
}
```

</details>

### Q046

**Consider orders with the status 'delivered' that have a customer delivery date. Among customer states with at least 1,000 such orders, which three have the highest percentage (0 to 100) of them reaching the customer after the estimated delivery date? Give each state and its percentage.**

Answer:

| state | pct late |
| --- | --- |
| CE | 15.32 |
| BA | 14.04 |
| RJ | 13.47 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select c.customer_state as state, 100.0 * count(*) filter (where o.order_delivered_customer_date > o.order_estimated_delivery_date) / count(*) as pct_late
from orders o
join customers c using (customer_id)
where o.order_status = 'delivered' and o.order_delivered_customer_date is not null
group by 1
having count(*) >= 1000
order by pct_late desc
limit 3
```

```sparql
SELECT ?state ((100 * SUM(IF(?d > ?e, 1, 0)) / COUNT(?o)) AS ?pct_late) WHERE {
  ?o ex:orderStatus "delivered" ;
  ex:orderDeliveredCustomerDate ?d ;
  ex:orderEstimatedDeliveryDate ?e ;
  ex:placedBy/ex:customerState ?state
} GROUP BY ?state HAVING (COUNT(?o) >= 1000) ORDER BY DESC(?pct_late) LIMIT 3
```

</details>

### Q047

**For orders with exactly 1, 2 and 3 items, what is the average review score? Count every review of those orders. Give the number of items and the average score, ordered by the number of items.**

Answer:

| items | avg score |
| --- | --- |
| 1 | 4.16 |
| 2 | 3.65 |
| 3 | 3.51 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select n as items, avg(r.review_score) as avg_score
from (select order_id, count(*) as n
from order_items
group by 1) x
join order_reviews r using (order_id)
where n <= 3
group by n
order by n
```

```sparql
SELECT ?items (AVG(?score) AS ?avg_score) WHERE {
  {
    SELECT ?o (COUNT(?i) AS ?items) WHERE {
      ?o ex:containsItem ?i
    } GROUP BY ?o
  } FILTER(?items <= 3) ?o ex:hasReview/ex:reviewScore ?score
} GROUP BY ?items ORDER BY ?items
```

</details>

### Q048

**Which calendar month (year and month of the purchase timestamp) had the most distinct people (unique customer IDs) placing orders? Give the year, the month number (1 to 12) and the number of people.**

Answer:

| year | month | people |
| --- | --- | --- |
| 2,017 | 11 | 7,430 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select extract(year
from o.order_purchase_timestamp)::int as year, extract(month from o.order_purchase_timestamp)::int as month, count(distinct c.customer_unique_id) as people
from orders o
join customers c using (customer_id)
group by 1, 2
order by people desc
limit 1
```

```sparql
SELECT ?year ?month (COUNT(DISTINCT ?u) AS ?people) WHERE {
  ?o ex:orderPurchaseTimestamp ?t ;
  ex:placedBy/ex:customerUniqueId ?u BIND(YEAR(?t) AS ?year) BIND(MONTH(?t) AS ?month)
} GROUP BY ?year ?month ORDER BY DESC(?people) LIMIT 1
```

</details>

### Q049

**Among sellers with at least 50 order items, how many have an average review score below 3.5? A seller's average is taken over the reviews of the distinct orders that contain the seller's items, each review counted once per seller.**

Answer: **21**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as sellers
from (select x.seller_id
from (select distinct seller_id, order_id
from order_items
where seller_id in (select seller_id
from order_items
group by 1
having count(*) >= 50)) x
join order_reviews r using (order_id)
group by 1
having avg(r.review_score) < 3.5) y
```

```sparql
SELECT (COUNT(*) AS ?sellers) WHERE {
  SELECT ?s WHERE {
    {
      SELECT ?s WHERE {
        ?i ex:soldBy ?s
      } GROUP BY ?s HAVING (COUNT(?i) >= 50)
    } {
      SELECT DISTINCT ?s ?o WHERE {
        ?o ex:containsItem/ex:soldBy ?s
      }
    } ?o ex:hasReview ?r .
    ?r ex:reviewScore ?score
  } GROUP BY ?s HAVING (AVG(?score) < 3.5)
}
```

</details>

### Q050

**What is the largest number of orders placed by a single person (unique customer ID), and how many people placed exactly that many orders?**

Answer:

| orders | people |
| --- | --- |
| 17 | 1 |

<details>
<summary>SQL and SPARQL</summary>

```sql
with n as (select c.customer_unique_id, count(*) as orders
from customers c
join orders o using (customer_id)
group by 1) select orders, count(*) as people
from n
where orders = (select max(orders)
from n)
group by orders
```

```sparql
SELECT ?orders (COUNT(?u) AS ?people) WHERE {
  {
    SELECT (MAX(?n) AS ?orders) WHERE {
      SELECT ?u (COUNT(?o) AS ?n) WHERE {
        ?o ex:placedBy/ex:customerUniqueId ?u
      } GROUP BY ?u
    }
  } {
    SELECT ?u (COUNT(?o) AS ?n) WHERE {
      ?o ex:placedBy/ex:customerUniqueId ?u
    } GROUP BY ?u
  } FILTER(?n = ?orders)
} GROUP BY ?orders
```

</details>

### Q051

**Among seller states with at least 1,000 order items, which three have the highest freight share, defined as the total freight value of their items divided by the total item price, times 100? Give each state and its share.**

Answer:

| state | freight share |
| --- | --- |
| MG | 21.02 |
| SP | 16.94 |
| SC | 16.85 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select s.seller_state as state, 100 * sum(i.freight_value) / sum(i.price) as freight_share
from order_items i
join sellers s using (seller_id)
group by 1
having count(*) >= 1000
order by freight_share desc
limit 3
```

```sparql
SELECT ?state ((100 * SUM(?f) / SUM(?p)) AS ?freight_share) WHERE {
  ?i ex:soldBy/ex:sellerState ?state ;
  ex:price ?p ;
  ex:freightValue ?f
} GROUP BY ?state HAVING (COUNT(?i) >= 1000) ORDER BY DESC(?freight_share) LIMIT 3
```

</details>

### Q052

**Among orders with more than one payment record, what is the average number of payment records per order?**

Answer: **2.50**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(n) as avg_payments
from (select order_id, count(*) as n
from order_payments
group by 1
having count(*) > 1) x
```

```sparql
SELECT (AVG(?n) AS ?avg_payments) WHERE {
  SELECT ?o (COUNT(?p) AS ?n) WHERE {
    ?o ex:hasPayment ?p
  } GROUP BY ?o HAVING (COUNT(?p) > 1)
}
```

</details>

### Q053

**For orders with the status 'delivered' that have a customer delivery date, what is the average number of full days (complete 24-hour periods) from purchase to delivery, for orders purchased in 2017 and in 2018 separately? Give the year and the average, ordered by year.**

Answer:

| year | avg days |
| --- | --- |
| 2,017 | 12.54 |
| 2,018 | 11.69 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select extract(year
from order_purchase_timestamp)::int as year, avg(extract(day
from order_delivered_customer_date - order_purchase_timestamp)) as avg_days
from orders
where order_status = 'delivered' and order_delivered_customer_date is not null and order_purchase_timestamp >= '2017-01-01' and order_purchase_timestamp < '2019-01-01'
group by 1
order by 1
```

```sparql
SELECT ?year (AVG(fn:days-from-duration(?d - ?t)) AS ?avg_days) WHERE {
  ?o ex:orderStatus "delivered" ;
  ex:orderPurchaseTimestamp ?t ;
  ex:orderDeliveredCustomerDate ?d BIND(YEAR(?t) AS ?year) FILTER(?year IN (2017, 2018))
} GROUP BY ?year ORDER BY ?year
```

</details>

### Q054

**Among customer states with at least 500 orders that contain items, which state has the highest average order value, where an order's value is the sum of its items' price plus freight? Give the state and the average.**

Answer:

| state | avg order value |
| --- | --- |
| PB | 265.01 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select c.customer_state as state, avg(x.total) as avg_order_value
from (select order_id, sum(price + freight_value) as total
from order_items
group by 1) x
join orders o using (order_id)
join customers c using (customer_id)
group by 1
having count(*) >= 500
order by avg_order_value desc
limit 1
```

```sparql
SELECT ?state (AVG(?total) AS ?avg_order_value) WHERE {
  {
    SELECT ?o (SUM(?p + ?f) AS ?total) WHERE {
      ?o ex:containsItem ?i .
      ?i ex:price ?p ;
      ex:freightValue ?f
    } GROUP BY ?o
  } ?o ex:placedBy/ex:customerState ?state
} GROUP BY ?state HAVING (COUNT(?o) >= 500) ORDER BY DESC(?avg_order_value) LIMIT 1
```

</details>

### Q055

**For each review score from 1 to 5, what is the average number of full days (complete 24-hour periods) from purchase to customer delivery of the reviewed orders? Use orders with the status 'delivered' that have a delivery date, and count every review. Give the score and the average, ordered by score.**

Answer:

| score | avg days |
| --- | --- |
| 1 | 20.85 |
| 2 | 16.19 |
| 3 | 13.79 |
| 4 | 11.85 |
| 5 | 10.22 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select r.review_score as score, avg(extract(day
from o.order_delivered_customer_date - o.order_purchase_timestamp)) as avg_days
from order_reviews r
join orders o using (order_id)
where o.order_status = 'delivered' and o.order_delivered_customer_date is not null
group by 1
order by 1
```

```sparql
SELECT ?score (AVG(fn:days-from-duration(?d - ?t)) AS ?avg_days) WHERE {
  ?o ex:orderStatus "delivered" ;
  ex:orderPurchaseTimestamp ?t ;
  ex:orderDeliveredCustomerDate ?d ;
  ex:hasReview/ex:reviewScore ?score
} GROUP BY ?score ORDER BY ?score
```

</details>

### Q056

**Which three sellers had the highest total item revenue from orders purchased in 2018 (any order status)? Give each seller's city, state and revenue.**

Answer:

| city | state | revenue |
| --- | --- | --- |
| guariba | SP | 138,414.60 |
| sao paulo | SP | 117,340.86 |
| ribeirao preto | SP | 113,628.97 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select s.seller_city as city, s.seller_state as state, sum(i.price) as revenue
from order_items i
join orders o using (order_id)
join sellers s using (seller_id)
where o.order_purchase_timestamp >= '2018-01-01' and o.order_purchase_timestamp < '2019-01-01'
group by s.seller_id, 1, 2
order by revenue desc
limit 3
```

```sparql
SELECT ?city ?state ?revenue WHERE {
  {
    SELECT ?s (SUM(?p) AS ?revenue) WHERE {
      ?o ex:containsItem ?i ;
      ex:orderPurchaseTimestamp ?t FILTER(YEAR(?t) = 2018) ?i ex:soldBy ?s ;
      ex:price ?p
    } GROUP BY ?s ORDER BY DESC(?revenue) LIMIT 3
  } ?s ex:sellerCity ?city ;
  ex:sellerState ?state
} ORDER BY DESC(?revenue)
```

</details>

### Q057

**Over the orders that have at least one item, what are the maximum and the average number of distinct sellers per order?**

Answer:

| max sellers | avg sellers |
| --- | --- |
| 5 | 1.01 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select max(n) as max_sellers, avg(n) as avg_sellers
from (select order_id, count(distinct seller_id) as n
from order_items
group by 1) x
```

```sparql
SELECT (MAX(?n) AS ?max_sellers) (AVG(?n) AS ?avg_sellers) WHERE {
  SELECT ?o (COUNT(DISTINCT ?s) AS ?n) WHERE {
    ?o ex:containsItem/ex:soldBy ?s
  } GROUP BY ?o
}
```

</details>

### Q058

**For each purchase year, how many orders were placed and what was the total payment value of those orders? Give the year, the number of orders and the total, ordered by year.**

Answer:

| year | orders | total |
| --- | --- | --- |
| 2,016 | 329 | 59,362.34 |
| 2,017 | 45,101 | 7,249,746.73 |
| 2,018 | 54,011 | 8,699,763.05 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select y.year, y.orders, p.total
from (select extract(year
from order_purchase_timestamp)::int as year, count(*) as orders
from orders
group by 1) y
join (select extract(year
from o.order_purchase_timestamp)::int as year, sum(p.payment_value) as total
from orders o
join order_payments p using (order_id)
group by 1) p using (year)
order by year
```

```sparql
SELECT ?year ?orders ?total WHERE {
  {
    SELECT ?year (COUNT(?o) AS ?orders) WHERE {
      ?o ex:orderPurchaseTimestamp ?t BIND(YEAR(?t) AS ?year)
    } GROUP BY ?year
  } {
    SELECT ?year (SUM(?v) AS ?total) WHERE {
      ?o ex:orderPurchaseTimestamp ?t ;
      ex:hasPayment ?p .
      ?p ex:paymentValue ?v BIND(YEAR(?t) AS ?year)
    } GROUP BY ?year
  }
} ORDER BY ?year
```

</details>

### Q059

**For each purchase year, what percentage (0 to 100) of the orders have the status 'canceled'? Give the year and the percentage, ordered by year.**

Answer:

| year | pct canceled |
| --- | --- |
| 2,016 | 7.90 |
| 2,017 | 0.59 |
| 2,018 | 0.62 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select extract(year
from order_purchase_timestamp)::int as year, 100.0 * count(*) filter (where order_status = 'canceled') / count(*) as pct_canceled
from orders
group by 1
order by 1
```

```sparql
SELECT ?year ((100 * SUM(IF(?status = "canceled", 1, 0)) / COUNT(?o)) AS ?pct_canceled) WHERE {
  ?o ex:orderPurchaseTimestamp ?t ;
  ex:orderStatus ?status BIND(YEAR(?t) AS ?year)
} GROUP BY ?year ORDER BY ?year
```

</details>

### Q060

**Which five product categories (English names) were sold by the largest number of distinct sellers? Give each category and its number of sellers.**

Answer:

| category | sellers |
| --- | --- |
| health_beauty | 492 |
| sports_leisure | 481 |
| housewares | 468 |
| auto | 383 |
| furniture_decor | 370 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select t.product_category_name_english as category, count(distinct i.seller_id) as sellers
from order_items i
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
group by 1
order by sellers desc
limit 5
```

```sparql
SELECT ?category (COUNT(DISTINCT ?s) AS ?sellers) WHERE {
  ?i ex:soldBy ?s ;
  ex:ofProduct/ex:belongsToCategory/ex:englishName ?category
} GROUP BY ?category ORDER BY DESC(?sellers) LIMIT 5
```

</details>

### Q061

**Among product categories (English names) with at least 100 products that have a recorded weight, which has the highest average product weight in grams? Give the category and the average weight.**

Answer:

| category | avg weight |
| --- | --- |
| office_furniture | 12,740.87 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select t.product_category_name_english as category, avg(p.product_weight_g) as avg_weight
from products p
join product_category_name_translation t using (product_category_name)
where p.product_weight_g is not null
group by 1
having count(*) >= 100
order by avg_weight desc
limit 1
```

```sparql
SELECT ?category (AVG(?w) AS ?avg_weight) WHERE {
  ?p ex:productWeightG ?w ;
  ex:belongsToCategory/ex:englishName ?category
} GROUP BY ?category HAVING (COUNT(?p) >= 100) ORDER BY DESC(?avg_weight) LIMIT 1
```

</details>

### Q062

**Among landing pages with at least 100 leads, what is the highest conversion rate (closed deals divided by leads, times 100), and how many leads did that landing page have? Give the rate and the number of leads.**

Answer:

| conversion pct | leads |
| --- | --- |
| 20.30 | 330 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select 100.0 * count(d.mql_id) / count(*) as conversion_pct, count(*) as leads
from marketing_qualified_leads l
left join closed_deals d using (mql_id)
where l.landing_page_id is not null
group by l.landing_page_id
having count(*) >= 100
order by conversion_pct desc
limit 1
```

```sparql
SELECT ((100 * COUNT(?d) / COUNT(?l)) AS ?conversion_pct) (COUNT(?l) AS ?leads) WHERE {
  ?l ex:arrivedVia ?page OPTIONAL {
    ?l ex:convertedTo ?d
  }
} GROUP BY ?page HAVING (COUNT(?l) >= 100) ORDER BY DESC(?conversion_pct) LIMIT 1
```

</details>

### Q063

**For each lead type with at least 10 closed deals that declared a product catalog size, what is the average declared catalog size of those deals? Give the lead type and the average, from the highest average to the lowest.**

Answer:

| lead type | avg catalog |
| --- | --- |
| online_big | 398.40 |
| online_medium | 189.19 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select lead_type, avg(declared_product_catalog_size) as avg_catalog
from closed_deals
where lead_type is not null and declared_product_catalog_size is not null
group by 1
having count(*) >= 10
order by avg_catalog desc
```

```sparql
SELECT ?lead_type (AVG(?size) AS ?avg_catalog) WHERE {
  ?d ex:leadType ?lead_type ;
  ex:declaredProductCatalogSize ?size
} GROUP BY ?lead_type HAVING (COUNT(?d) >= 10) ORDER BY DESC(?avg_catalog)
```

</details>

### Q064

**Which sales rep (sr_id) closed the most deals? Give the sales rep, the number of deals and the percentage (0 to 100) of all closed deals that this represents.**

Answer:

| sr id | deals | pct |
| --- | --- | --- |
| 4ef15afb4b2723d8f3d81e51ec7afefe | 133 | 15.80 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select sr_id, count(*) as deals, 100.0 * count(*) / (select count(*)
from closed_deals) as pct
from closed_deals
group by 1
order by deals desc
limit 1
```

```sparql
SELECT ?sr_id ?deals ((100 * ?deals / ?all) AS ?pct) WHERE {
  {
    SELECT (COUNT(?x) AS ?all) WHERE {
      ?x a ex:Deal
    }
  } {
    SELECT ?sr_id (COUNT(?d) AS ?deals) WHERE {
      ?d ex:srId ?sr_id
    } GROUP BY ?sr_id ORDER BY DESC(?deals) LIMIT 1
  }
}
```

</details>

### Q065

**For each month from January to May 2018, compare the deals won in that month with the leads that first contacted Olist in that month. Which month had the highest ratio of won deals to new leads, times 100? Give the month number and the ratio.**

Answer:

| month | ratio |
| --- | --- |
| 4 | 15.31 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select l.month, 100.0 * d.deals / l.leads as ratio
from (select extract(month from first_contact_date)::int as month, count(*) as leads
from marketing_qualified_leads
where first_contact_date >= '2018-01-01' and first_contact_date < '2018-06-01'
group by 1) l
join (select extract(month from won_date)::int as month, count(*) as deals
from closed_deals
where won_date >= '2018-01-01' and won_date < '2018-06-01'
group by 1) d using (month)
order by ratio desc
limit 1
```

```sparql
SELECT ?month ((100 * ?deals / ?leads) AS ?ratio) WHERE {
  {
    SELECT ?month (COUNT(?l) AS ?leads) WHERE {
      ?l ex:firstContactDate ?f FILTER(YEAR(?f) = 2018 && MONTH(?f) <= 5) BIND(MONTH(?f) AS ?month)
    } GROUP BY ?month
  } {
    SELECT ?month (COUNT(?d) AS ?deals) WHERE {
      ?d ex:wonDate ?w FILTER(YEAR(?w) = 2018 && MONTH(?w) <= 5) BIND(MONTH(?w) AS ?month)
    } GROUP BY ?month
  }
} ORDER BY DESC(?ratio) LIMIT 1
```

</details>

### Q066

**How many order items fall into each price band: under 50, 50 to under 100, 100 to under 500, and 500 or more? Give each band's lower bound (0, 50, 100 or 500) and its number of items, ordered by lower bound.**

Answer:

| band | items |
| --- | --- |
| 0 | 39,024 |
| 50 | 33,141 |
| 100 | 37,246 |
| 500 | 3,239 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select case when price < 50 then 0 when price < 100 then 50 when price < 500 then 100 else 500 end as band, count(*) as items
from order_items
group by 1
order by 1
```

```sparql
SELECT ?band (COUNT(?i) AS ?items) WHERE {
  ?i ex:price ?p BIND(IF(?p < 50, 0, IF(?p < 100, 50, IF(?p < 500, 100, 500))) AS ?band)
} GROUP BY ?band ORDER BY ?band
```

</details>

### Q067

**Which three customer cities (a city together with its state) have the most distinct people (unique customer IDs)? Give the city, the state and the number of people.**

Answer:

| city | state | people |
| --- | --- | --- |
| sao paulo | SP | 14,984 |
| rio de janeiro | RJ | 6,620 |
| belo horizonte | MG | 2,672 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select customer_city as city, customer_state as state, count(distinct customer_unique_id) as people
from customers
group by 1, 2
order by people desc
limit 3
```

```sparql
SELECT ?city ?state (COUNT(DISTINCT ?u) AS ?people) WHERE {
  ?c ex:customerCity ?city ;
  ex:customerState ?state ;
  ex:customerUniqueId ?u
} GROUP BY ?city ?state ORDER BY DESC(?people) LIMIT 3
```

</details>

### Q068

**Comparing each month of 2017 from February to December with the month before it, which month had the largest increase in the number of orders purchased? Give the month number and the increase.**

Answer:

| month | increase |
| --- | --- |
| 11 | 2,913 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select m.month, m.orders - p.orders as increase
from (select extract(month from order_purchase_timestamp)::int as month, count(*) as orders
from orders
where extract(year
from order_purchase_timestamp) = 2017
group by 1) m
join (select extract(month from order_purchase_timestamp)::int as month, count(*) as orders
from orders
where extract(year
from order_purchase_timestamp) = 2017
group by 1) p on p.month = m.month - 1
order by increase desc
limit 1
```

```sparql
SELECT ?month ((?orders - ?previous) AS ?increase) WHERE {
  {
    SELECT ?month (COUNT(?o) AS ?orders) WHERE {
      ?o ex:orderPurchaseTimestamp ?t FILTER(YEAR(?t) = 2017) BIND(MONTH(?t) AS ?month)
    } GROUP BY ?month
  } {
    SELECT ?before (COUNT(?o) AS ?previous) WHERE {
      ?o ex:orderPurchaseTimestamp ?t FILTER(YEAR(?t) = 2017) BIND(MONTH(?t) AS ?before)
    } GROUP BY ?before
  } FILTER(?before = ?month - 1)
} ORDER BY DESC(?increase) LIMIT 1
```

</details>

### Q069

**What percentage (0 to 100) of the total item revenue comes from the ten sellers with the highest item revenue?**

Answer: **13.15**

<details>
<summary>SQL and SPARQL</summary>

```sql
select 100 * (select sum(revenue)
from (select sum(price) as revenue
from order_items
group by seller_id
order by revenue desc
limit 10) x) / sum(price) as pct
from order_items
```

```sparql
SELECT ((100 * ?top / ?all) AS ?pct) WHERE {
  {
    SELECT (SUM(?revenue) AS ?top) WHERE {
      SELECT ?s (SUM(?p) AS ?revenue) WHERE {
        ?i ex:soldBy ?s ;
        ex:price ?p
      } GROUP BY ?s ORDER BY DESC(?revenue) LIMIT 10
    }
  } {
    SELECT (SUM(?p) AS ?all) WHERE {
      ?i ex:price ?p
    }
  }
}
```

</details>

### Q070

**How many products were sold at more than one distinct price?**

Answer: **5,900**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as products
from (select product_id
from order_items
group by 1
having count(distinct price) > 1) x
```

```sparql
SELECT (COUNT(*) AS ?products) WHERE {
  SELECT ?p WHERE {
    ?i ex:ofProduct ?p ;
    ex:price ?price
  } GROUP BY ?p HAVING (COUNT(DISTINCT ?price) > 1)
}
```

</details>

## Combined (30)

### Q071

**For each lead origin, compute the item revenue per closed deal: the total item revenue of the sellers produced by that origin's closed deals, divided by the origin's number of closed deals (deals whose seller sold nothing count too). Which three origins have the highest value? Give each origin and its revenue per deal.**

Answer:

| origin | revenue per deal |
| --- | --- |
| other | 1,722.16 |
| unknown | 1,194.09 |
| paid_search | 796.29 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select l.origin, sum(coalesce(r.revenue, 0)) / count(*) as revenue_per_deal
from marketing_qualified_leads l
join closed_deals d using (mql_id)
left join (select seller_id, sum(price) as revenue
from order_items
group by seller_id) r using (seller_id)
where l.origin is not null
group by 1
order by revenue_per_deal desc
limit 3
```

```sparql
SELECT ?origin ((SUM(COALESCE(?revenue, 0)) / COUNT(?d)) AS ?revenue_per_deal) WHERE {
  ?lead ex:hasOrigin/rdfs:label ?origin ;
  ex:convertedTo ?d .
  ?d ex:producesSeller ?s OPTIONAL {
    SELECT ?s (SUM(?price) AS ?revenue) WHERE {
      ?i ex:soldBy ?s ;
      ex:price ?price
    } GROUP BY ?s
  }
} GROUP BY ?origin ORDER BY DESC(?revenue_per_deal) LIMIT 3
```

</details>

### Q072

**Among business segments whose acquired sellers' orders received at least 100 reviews, which three have the highest average review score? Count each review once per segment, even if the order has several items from the segment's sellers. Give each segment and its average.**

Answer:

| segment | avg score |
| --- | --- |
| sports_leisure | 4.65 |
| bags_backpacks | 4.50 |
| computers | 4.49 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select segment, avg(review_score) as avg_score
from (select distinct d.business_segment as segment, r.review_id, r.order_id, r.review_score
from closed_deals d
join order_items i using (seller_id)
join order_reviews r using (order_id)
where d.business_segment is not null) x
group by 1
having count(*) >= 100
order by avg_score desc
limit 3
```

```sparql
SELECT ?segment (AVG(?score) AS ?avg_score) WHERE {
  SELECT DISTINCT ?segment ?r ?score WHERE {
    ?d ex:hasBusinessSegment/rdfs:label ?segment ;
    ex:producesSeller ?s .
    ?i ex:soldBy ?s .
    ?o ex:containsItem ?i ;
    ex:hasReview ?r .
    ?r ex:reviewScore ?score
  }
} GROUP BY ?segment HAVING (COUNT(?r) >= 100) ORDER BY DESC(?avg_score) LIMIT 3
```

</details>

### Q073

**For closed deals whose lead behaviour profile is exactly one of 'cat', 'eagle', 'wolf' or 'shark', what is the average item revenue per deal for each profile, counting deals whose seller sold nothing as 0? Give the profile and the average, from the highest average to the lowest.**

Answer:

| profile | avg revenue |
| --- | --- |
| shark | 2,063.02 |
| eagle | 737.60 |
| cat | 694.05 |
| wolf | 225.03 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select d.lead_behaviour_profile as profile, avg(coalesce(r.revenue, 0)) as avg_revenue
from closed_deals d
left join (select seller_id, sum(price) as revenue
from order_items
group by seller_id) r using (seller_id)
where d.lead_behaviour_profile in ('cat', 'eagle', 'wolf', 'shark')
group by 1
order by avg_revenue desc
```

```sparql
SELECT ?profile (AVG(COALESCE(?revenue, 0)) AS ?avg_revenue) WHERE {
  ?d ex:leadBehaviourProfile ?profile ;
  ex:producesSeller ?s FILTER(?profile IN ("cat", "eagle", "wolf", "shark")) OPTIONAL {
    SELECT ?s (SUM(?price) AS ?revenue) WHERE {
      ?i ex:soldBy ?s ;
      ex:price ?price
    } GROUP BY ?s
  }
} GROUP BY ?profile ORDER BY DESC(?avg_revenue)
```

</details>

### Q074

**Which sales development rep (sdr_id) qualified the closed deals whose sellers generated the most total item revenue? Give the SDR and the revenue.**

Answer:

| sdr id | revenue |
| --- | --- |
| 56bf83c4bb35763a51c2baab501b4c67 | 182,649.36 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select d.sdr_id, sum(i.price) as revenue
from closed_deals d
join order_items i using (seller_id)
group by 1
order by revenue desc
limit 1
```

```sparql
SELECT ?sdr_id (SUM(?p) AS ?revenue) WHERE {
  ?d ex:sdrId ?sdr_id ;
  ex:producesSeller ?s .
  ?i ex:soldBy ?s ;
  ex:price ?p
} GROUP BY ?sdr_id ORDER BY DESC(?revenue) LIMIT 1
```

</details>

### Q075

**Consider the orders with the status 'delivered' and a customer delivery date that contain items from sellers acquired through closed deals. Among lead origins with at least 300 such orders, which origin has the highest percentage (0 to 100) of those orders reaching the customer after the estimated delivery date? Count each order once per origin. Give the origin and the percentage.**

Answer:

| origin | pct late |
| --- | --- |
| unknown | 9.09 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select origin, 100.0 * count(*) filter (where late) / count(*) as pct_late
from (select distinct l.origin, o.order_id, o.order_delivered_customer_date > o.order_estimated_delivery_date as late
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
join orders o using (order_id)
where l.origin is not null and o.order_status = 'delivered' and o.order_delivered_customer_date is not null) x
group by 1
having count(*) >= 300
order by pct_late desc
limit 1
```

```sparql
SELECT ?origin ((100 * SUM(IF(?d > ?e, 1, 0)) / COUNT(?o)) AS ?pct_late) WHERE {
  SELECT DISTINCT ?origin ?o ?d ?e WHERE {
    ?lead ex:hasOrigin/rdfs:label ?origin ;
    ex:convertedTo/ex:producesSeller ?s .
    ?i ex:soldBy ?s .
    ?o ex:containsItem ?i ;
    ex:orderStatus "delivered" ;
    ex:orderDeliveredCustomerDate ?d ;
    ex:orderEstimatedDeliveryDate ?e
  }
} GROUP BY ?origin HAVING (COUNT(?o) >= 300) ORDER BY DESC(?pct_late) LIMIT 1
```

</details>

### Q076

**How many distinct people (unique customer IDs) bought from sellers whose closed deal declared has_gtin as true, and how many from sellers whose deal declared it as false? Give the has_gtin value and the number of people, from the most people to the fewest.**

Answer:

| has gtin | people |
| --- | --- |
| 1 | 23 |
| 0 | 1 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select d.has_gtin, count(distinct c.customer_unique_id) as people
from closed_deals d
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where d.has_gtin is not null
group by 1
order by people desc
```

```sparql
SELECT ?has_gtin (COUNT(DISTINCT ?u) AS ?people) WHERE {
  ?d ex:hasGtin ?has_gtin ;
  ex:producesSeller ?s .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:customerUniqueId ?u
} GROUP BY ?has_gtin ORDER BY DESC(?people)
```

</details>

### Q077

**Take the landing page whose leads were converted into the most closed deals. How many closed deals did it produce, and what total item revenue did the sellers from those deals generate?**

Answer:

| deals | revenue |
| --- | --- |
| 174 | 168,934.01 |

<details>
<summary>SQL and SPARQL</summary>

```sql
with page as (select l.landing_page_id, count(*) as deals
from marketing_qualified_leads l
join closed_deals d using (mql_id)
where l.landing_page_id is not null
group by 1
order by deals desc
limit 1) select page.deals, sum(i.price) as revenue
from page
join marketing_qualified_leads l using (landing_page_id)
join closed_deals d using (mql_id)
join order_items i using (seller_id)
group by page.deals
```

```sparql
SELECT ?deals (SUM(?p) AS ?revenue) WHERE {
  {
    SELECT ?page (COUNT(?d) AS ?deals) WHERE {
      ?l ex:arrivedVia ?page ;
      ex:convertedTo ?d
    } GROUP BY ?page ORDER BY DESC(?deals) LIMIT 1
  } ?l2 ex:arrivedVia ?page ;
  ex:convertedTo/ex:producesSeller ?s .
  ?i ex:soldBy ?s ;
  ex:price ?p
} GROUP BY ?deals
```

</details>

### Q078

**What total item revenue did sellers acquired through closed deals make in the first 90 days after their deal's won date, counting orders purchased from the won date (inclusive) up to 90 days later (exclusive)?**

Answer: **387,651.66**

<details>
<summary>SQL and SPARQL</summary>

```sql
select sum(i.price) as revenue
from closed_deals d
join order_items i using (seller_id)
join orders o using (order_id)
where o.order_purchase_timestamp >= d.won_date and o.order_purchase_timestamp < d.won_date + interval '90 days'
```

```sparql
SELECT (SUM(?p) AS ?revenue) WHERE {
  ?d ex:wonDate ?w ;
  ex:producesSeller ?s .
  ?i ex:soldBy ?s ;
  ex:price ?p .
  ?o ex:containsItem ?i ;
  ex:orderPurchaseTimestamp ?t FILTER(?t >= ?w && ?t < ?w + "P90D"^^xsd:dayTimeDuration)
}
```

</details>

### Q079

**For sellers acquired through leads with the origin 'paid_search', which product category (English name) generated the most item revenue? Give the category and the revenue.**

Answer:

| category | revenue |
| --- | --- |
| health_beauty | 47,510.84 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select t.product_category_name_english as category, sum(i.price) as revenue
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
where l.origin = 'paid_search'
group by 1
order by revenue desc
limit 1
```

```sparql
SELECT ?category (SUM(?p) AS ?revenue) WHERE {
  ?lead ex:hasOrigin/rdfs:label "paid_search" ;
  ex:convertedTo/ex:producesSeller ?s .
  ?i ex:soldBy ?s ;
  ex:price ?p ;
  ex:ofProduct/ex:belongsToCategory/ex:englishName ?category
} GROUP BY ?category ORDER BY DESC(?revenue) LIMIT 1
```

</details>

### Q080

**Which three customer states bought the most order items from sellers acquired through leads with the origin 'organic_search'? Give each state and its number of items.**

Answer:

| state | items |
| --- | --- |
| SP | 668 |
| RJ | 142 |
| MG | 116 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select c.customer_state as state, count(*) as items
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where l.origin = 'organic_search'
group by 1
order by items desc
limit 3
```

```sparql
SELECT ?state (COUNT(?i) AS ?items) WHERE {
  ?lead ex:hasOrigin/rdfs:label "organic_search" ;
  ex:convertedTo/ex:producesSeller ?s .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:customerState ?state
} GROUP BY ?state ORDER BY DESC(?items) LIMIT 3
```

</details>

### Q081

**How many people (unique customer IDs) who placed more than one order bought at least once from a seller acquired through a closed deal?**

Answer: **172**

<details>
<summary>SQL and SPARQL</summary>

```sql
with repeaters as (select c.customer_unique_id
from customers c
join orders o using (customer_id)
group by 1
having count(*) > 1) select count(*) as people
from repeaters r
where exists (select 1
from customers c
join orders o using (customer_id)
join order_items i using (order_id)
join closed_deals d using (seller_id)
where c.customer_unique_id = r.customer_unique_id)
```

```sparql
SELECT (COUNT(DISTINCT ?u) AS ?people) WHERE {
  {
    SELECT ?u WHERE {
      ?o ex:placedBy/ex:customerUniqueId ?u
    } GROUP BY ?u HAVING (COUNT(?o) > 1)
  } ?o2 ex:placedBy/ex:customerUniqueId ?u ;
  ex:containsItem/ex:soldBy ?s .
  ?d ex:producesSeller ?s
}
```

</details>

### Q082

**For each business type, give the number of closed deals, the number of those deals whose seller sold at least one item, and the total item revenue of those sellers. Order from the most deals to the fewest.**

Answer:

| business type | deals | selling deals | revenue |
| --- | --- | --- | --- |
| reseller | 587 | 287 | 598,213.19 |
| manufacturer | 242 | 90 | 77,437 |
| other | 3 | 0 | 0 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select d.business_type, count(*) as deals, count(r.seller_id) as selling_deals, coalesce(sum(r.revenue), 0) as revenue
from closed_deals d
left join (select seller_id, sum(price) as revenue
from order_items
group by seller_id) r using (seller_id)
where d.business_type is not null
group by 1
order by deals desc
```

```sparql
SELECT ?business_type (COUNT(?d) AS ?deals) (COUNT(?revenue) AS ?selling_deals) (SUM(COALESCE(?revenue, 0)) AS ?total_revenue) WHERE {
  ?d ex:hasBusinessType/rdfs:label ?business_type ;
  ex:producesSeller ?s OPTIONAL {
    SELECT ?s (SUM(?price) AS ?revenue) WHERE {
      ?i ex:soldBy ?s ;
      ex:price ?price
    } GROUP BY ?s
  }
} GROUP BY ?business_type ORDER BY DESC(?deals)
```

</details>

### Q083

**What is the average total payment of the orders that contain at least one item from a seller acquired through a closed deal? An order's total payment is the sum of its payment values; count each order once.**

Answer: **175.74**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(total) as avg_payment
from (select order_id, sum(payment_value) as total
from order_payments
where order_id in (select i.order_id
from closed_deals d
join order_items i using (seller_id))
group by 1) x
```

```sparql
SELECT (AVG(?total) AS ?avg_payment) WHERE {
  SELECT ?o (SUM(?v) AS ?total) WHERE {
    {
      SELECT DISTINCT ?o WHERE {
        ?d ex:producesSeller ?s .
        ?i ex:soldBy ?s .
        ?o ex:containsItem ?i
      }
    } ?o ex:hasPayment ?p .
    ?p ex:paymentValue ?v
  } GROUP BY ?o
}
```

</details>

### Q084

**Among lead origins whose acquired sellers sold at least 1,000 order items, which origin has the highest freight share on those items (total freight value divided by total item price, times 100)? Give the origin and the share.**

Answer:

| origin | freight share |
| --- | --- |
| paid_search | 17.21 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select l.origin, 100 * sum(i.freight_value) / sum(i.price) as freight_share
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
where l.origin is not null
group by 1
having count(*) >= 1000
order by freight_share desc
limit 1
```

```sparql
SELECT ?origin ((100 * SUM(?f) / SUM(?p)) AS ?freight_share) WHERE {
  ?lead ex:hasOrigin/rdfs:label ?origin ;
  ex:convertedTo/ex:producesSeller ?s .
  ?i ex:soldBy ?s ;
  ex:price ?p ;
  ex:freightValue ?f
} GROUP BY ?origin HAVING (COUNT(?i) >= 1000) ORDER BY DESC(?freight_share) LIMIT 1
```

</details>

### Q085

**In which month of 2018 (by purchase date) did sellers acquired through closed deals make the most item revenue? Give the month number and the revenue.**

Answer:

| month | revenue |
| --- | --- |
| 8 | 151,749.35 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select extract(month from o.order_purchase_timestamp)::int as month, sum(i.price) as revenue
from closed_deals d
join order_items i using (seller_id)
join orders o using (order_id)
where o.order_purchase_timestamp >= '2018-01-01' and o.order_purchase_timestamp < '2019-01-01'
group by 1
order by revenue desc
limit 1
```

```sparql
SELECT ?month (SUM(?p) AS ?revenue) WHERE {
  ?d ex:producesSeller ?s .
  ?i ex:soldBy ?s ;
  ex:price ?p .
  ?o ex:containsItem ?i ;
  ex:orderPurchaseTimestamp ?t FILTER(YEAR(?t) = 2018) BIND(MONTH(?t) AS ?month)
} GROUP BY ?month ORDER BY DESC(?revenue) LIMIT 1
```

</details>

### Q086

**For the three sellers acquired through closed deals with the highest total item revenue, give each seller's lead origin, business segment and revenue, from the highest revenue to the lowest.**

Answer:

| origin | business segment | revenue |
| --- | --- | --- |
| unknown | watches | 113,628.97 |
| organic_search | small_appliances | 44,212.50 |
| paid_search | health_beauty | 36,537.37 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select l.origin, d.business_segment, r.revenue
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join (select seller_id, sum(price) as revenue
from order_items
group by seller_id) r using (seller_id)
order by r.revenue desc
limit 3
```

```sparql
SELECT ?origin ?segment ?revenue WHERE {
  ?lead ex:hasOrigin/rdfs:label ?origin ;
  ex:convertedTo ?d .
  ?d ex:hasBusinessSegment/rdfs:label ?segment ;
  ex:producesSeller ?s .
  {
    SELECT ?s (SUM(?price) AS ?revenue) WHERE {
      ?i ex:soldBy ?s ;
      ex:price ?price
    } GROUP BY ?s
  }
} ORDER BY DESC(?revenue) LIMIT 3
```

</details>

### Q087

**What percentage (0 to 100) of the item revenue of sellers acquired through closed deals came from customers located in the seller's own state?**

Answer: **35.39**

<details>
<summary>SQL and SPARQL</summary>

```sql
select 100 * sum(i.price) filter (where c.customer_state = s.seller_state) / sum(i.price) as pct
from closed_deals d
join sellers s using (seller_id)
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
```

```sparql
SELECT ((100 * SUM(IF(?cst = ?sst, ?p, 0)) / SUM(?p)) AS ?pct) WHERE {
  ?d ex:producesSeller ?s .
  ?s ex:sellerState ?sst .
  ?i ex:soldBy ?s ;
  ex:price ?p .
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:customerState ?cst
}
```

</details>

### Q088

**Among business segments with at least 20 closed deals, which segment has the highest percentage (0 to 100) of deals whose seller sold at least one item? Give the segment and the percentage.**

Answer:

| segment | pct selling |
| --- | --- |
| bags_backpacks | 63.64 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select d.business_segment as segment, 100.0 * count(*) filter (where exists (select 1
from order_items i
where i.seller_id = d.seller_id)) / count(*) as pct_selling
from closed_deals d
where d.business_segment is not null
group by 1
having count(*) >= 20
order by pct_selling desc
limit 1
```

```sparql
SELECT ?segment ((100 * SUM(?selling) / COUNT(?d)) AS ?pct_selling) WHERE {
  ?d ex:hasBusinessSegment/rdfs:label ?segment ;
  ex:producesSeller ?s BIND(IF(EXISTS {
    ?i ex:soldBy ?s
  }, 1, 0) AS ?selling)
} GROUP BY ?segment HAVING (COUNT(?d) >= 20) ORDER BY DESC(?pct_selling) LIMIT 1
```

</details>

### Q089

**Among sellers acquired through closed deals that sold at least one item, what is the average number of distinct product categories (English names) each sold? Items whose product has no category add no category.**

Answer: **1.86**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(n) as avg_categories
from (select d.seller_id, count(distinct t.product_category_name_english) as n
from closed_deals d
join order_items i using (seller_id)
join products p using (product_id)
left join product_category_name_translation t using (product_category_name)
group by 1) x
```

```sparql
SELECT (AVG(?n) AS ?avg_categories) WHERE {
  SELECT ?s (COUNT(DISTINCT ?category) AS ?n) WHERE {
    ?d ex:producesSeller ?s .
    ?i ex:soldBy ?s ;
    ex:ofProduct ?p OPTIONAL {
      ?p ex:belongsToCategory/ex:englishName ?category
    }
  } GROUP BY ?s
}
```

</details>

### Q090

**Which sales rep (sr_id) closed deals whose sellers' orders received the most reviews with a score of 1? Count each review once per sales rep. Give the sales rep and the number of reviews.**

Answer:

| sr id | reviews |
| --- | --- |
| 9ae085775a198122c5586fa830ff7f2b | 85 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select sr_id, count(*) as reviews
from (select distinct d.sr_id, r.review_id, r.order_id
from closed_deals d
join order_items i using (seller_id)
join order_reviews r using (order_id)
where r.review_score = 1) x
group by 1
order by reviews desc
limit 1
```

```sparql
SELECT ?sr_id (COUNT(DISTINCT ?r) AS ?reviews) WHERE {
  ?d ex:srId ?sr_id ;
  ex:producesSeller ?s .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:hasReview ?r .
  ?r ex:reviewScore 1
} GROUP BY ?sr_id ORDER BY DESC(?reviews) LIMIT 1
```

</details>

### Q091

**For each lead type whose acquired sellers' orders received at least 100 reviews, what is the average review score? Count each review once per lead type. Give the lead type and the average, from the highest to the lowest.**

Answer:

| lead type | avg score |
| --- | --- |
| online_small | 4.35 |
| online_medium | 4.32 |
| offline | 4.22 |
| industry | 4.22 |
| online_big | 4.17 |
| online_beginner | 4.03 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select lead_type, avg(review_score) as avg_score
from (select distinct d.lead_type, r.review_id, r.order_id, r.review_score
from closed_deals d
join order_items i using (seller_id)
join order_reviews r using (order_id)
where d.lead_type is not null) x
group by 1
having count(*) >= 100
order by avg_score desc
```

```sparql
SELECT ?lead_type (AVG(?score) AS ?avg_score) WHERE {
  SELECT DISTINCT ?lead_type ?r ?score WHERE {
    ?d ex:leadType ?lead_type ;
    ex:producesSeller ?s .
    ?i ex:soldBy ?s .
    ?o ex:containsItem ?i ;
    ex:hasReview ?r .
    ?r ex:reviewScore ?score
  }
} GROUP BY ?lead_type HAVING (COUNT(?r) >= 100) ORDER BY DESC(?avg_score)
```

</details>

### Q092

**How many distinct customer zip code prefixes without any geolocation record belong to customers who bought from sellers acquired through closed deals?**

Answer: **10**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(distinct c.customer_zip_code_prefix) as zip_prefixes
from closed_deals d
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where not exists (select 1
from geolocation g
where g.geolocation_zip_code_prefix = c.customer_zip_code_prefix)
```

```sparql
SELECT (COUNT(DISTINCT ?z) AS ?zip_prefixes) WHERE {
  ?d ex:producesSeller ?s .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:placedBy/ex:locatedIn ?z FILTER NOT EXISTS {
    ?g ex:inZipArea ?z
  }
}
```

</details>

### Q093

**Which lead origin's acquired sellers had the most distinct orders paid at least partly with 'boleto'? Give the origin and the number of orders.**

Answer:

| origin | orders |
| --- | --- |
| paid_search | 209 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select l.origin, count(distinct i.order_id) as orders
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
where l.origin is not null and exists (select 1
from order_payments p
where p.order_id = i.order_id and p.payment_type = 'boleto')
group by 1
order by orders desc
limit 1
```

```sparql
SELECT ?origin (COUNT(DISTINCT ?o) AS ?orders) WHERE {
  ?lead ex:hasOrigin/rdfs:label ?origin ;
  ex:convertedTo/ex:producesSeller ?s .
  ?i ex:soldBy ?s .
  ?o ex:containsItem ?i ;
  ex:hasPayment/ex:paymentType "boleto"
} GROUP BY ?origin ORDER BY DESC(?orders) LIMIT 1
```

</details>

### Q094

**How many sellers acquired through closed deals made their first sale less than 30 days after their deal's won date? A seller's first sale is the earliest purchase timestamp of an order containing one of its items.**

Answer: **130**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as sellers
from closed_deals d
join (select i.seller_id, min(o.order_purchase_timestamp) as first_sale
from order_items i
join orders o using (order_id)
group by 1) f using (seller_id)
where f.first_sale < d.won_date + interval '30 days'
```

```sparql
SELECT (COUNT(?d) AS ?sellers) WHERE {
  ?d ex:wonDate ?w ;
  ex:producesSeller ?s .
  {
    SELECT ?s (MIN(?t) AS ?first) WHERE {
      ?o ex:containsItem ?i ;
      ex:orderPurchaseTimestamp ?t .
      ?i ex:soldBy ?s
    } GROUP BY ?s
  } FILTER(?first < ?w + "P30D"^^xsd:dayTimeDuration)
}
```

</details>

### Q095

**For sellers acquired through closed deals that made at least one sale, what is the average number of full days (complete 24-hour periods) from the deal's won date to the seller's first sale? A seller's first sale is the earliest purchase timestamp of an order containing one of its items.**

Answer: **51.28**

<details>
<summary>SQL and SPARQL</summary>

```sql
select avg(extract(day
from f.first_sale - d.won_date)) as avg_days
from closed_deals d
join (select i.seller_id, min(o.order_purchase_timestamp) as first_sale
from order_items i
join orders o using (order_id)
group by 1) f using (seller_id)
```

```sparql
SELECT (AVG(fn:days-from-duration(?first - ?w)) AS ?avg_days) WHERE {
  ?d ex:wonDate ?w ;
  ex:producesSeller ?s .
  {
    SELECT ?s (MIN(?t) AS ?first) WHERE {
      ?o ex:containsItem ?i ;
      ex:orderPurchaseTimestamp ?t .
      ?i ex:soldBy ?s
    } GROUP BY ?s
  }
}
```

</details>

### Q096

**Among product categories (English names) with at least 1,000 order items, which three have the highest percentage (0 to 100) of their item revenue coming from sellers acquired through closed deals? Give each category and its percentage.**

Answer:

| category | pct funnel |
| --- | --- |
| pet_shop | 16.37 |
| housewares | 10.03 |
| watches_gifts | 8.57 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select t.product_category_name_english as category, 100 * coalesce(sum(i.price) filter (where i.seller_id in (select seller_id
from closed_deals)), 0) / sum(i.price) as pct_funnel
from order_items i
join products p using (product_id)
join product_category_name_translation t using (product_category_name)
group by 1
having count(*) >= 1000
order by pct_funnel desc
limit 3
```

```sparql
SELECT ?category ((100 * SUM(IF(?funnel, ?p, 0)) / SUM(?p)) AS ?pct_funnel) WHERE {
  ?i ex:price ?p ;
  ex:soldBy ?s ;
  ex:ofProduct/ex:belongsToCategory/ex:englishName ?category BIND(EXISTS {
    ?d ex:producesSeller ?s
  } AS ?funnel)
} GROUP BY ?category HAVING (COUNT(?i) >= 1000) ORDER BY DESC(?pct_funnel) LIMIT 3
```

</details>

### Q097

**How many people (unique customer IDs) bought from sellers acquired through leads of at least two different origins?**

Answer: **9**

<details>
<summary>SQL and SPARQL</summary>

```sql
select count(*) as people
from (select c.customer_unique_id
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where l.origin is not null
group by 1
having count(distinct l.origin) >= 2) x
```

```sparql
SELECT (COUNT(*) AS ?people) WHERE {
  SELECT ?u WHERE {
    ?lead ex:hasOrigin/rdfs:label ?origin ;
    ex:convertedTo/ex:producesSeller ?s .
    ?i ex:soldBy ?s .
    ?o ex:containsItem ?i ;
    ex:placedBy/ex:customerUniqueId ?u
  } GROUP BY ?u HAVING (COUNT(DISTINCT ?origin) >= 2)
}
```

</details>

### Q098

**For each lead origin, count the distinct customer cities (a city together with its state) its acquired sellers sold to. Which three origins reached the most cities? Give each origin and its number of cities.**

Answer:

| origin | cities |
| --- | --- |
| unknown | 432 |
| organic_search | 399 |
| paid_search | 398 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select l.origin, count(distinct (c.customer_city, c.customer_state)) as cities
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
join orders o using (order_id)
join customers c using (customer_id)
where l.origin is not null
group by 1
order by cities desc
limit 3
```

```sparql
SELECT ?origin (COUNT(*) AS ?cities) WHERE {
  SELECT DISTINCT ?origin ?city ?state WHERE {
    ?lead ex:hasOrigin/rdfs:label ?origin ;
    ex:convertedTo/ex:producesSeller ?s .
    ?i ex:soldBy ?s .
    ?o ex:containsItem ?i ;
    ex:placedBy ?c .
    ?c ex:customerCity ?city ;
    ex:customerState ?state
  }
} GROUP BY ?origin ORDER BY DESC(?cities) LIMIT 3
```

</details>

### Q099

**Among business segments with at least 200 orders containing items from their acquired sellers, which segment has the highest average order value, where an order's value is the sum of the prices of the items from that segment's sellers in the order? Give the segment and the average.**

Answer:

| segment | avg order value |
| --- | --- |
| watches | 202.20 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select segment, avg(total) as avg_order_value
from (select d.business_segment as segment, i.order_id, sum(i.price) as total
from closed_deals d
join order_items i using (seller_id)
where d.business_segment is not null
group by 1, 2) x
group by 1
having count(*) >= 200
order by avg_order_value desc
limit 1
```

```sparql
SELECT ?segment (AVG(?total) AS ?avg_order_value) WHERE {
  SELECT ?segment ?o (SUM(?p) AS ?total) WHERE {
    ?d ex:hasBusinessSegment/rdfs:label ?segment ;
    ex:producesSeller ?s .
    ?i ex:soldBy ?s ;
    ex:price ?p .
    ?o ex:containsItem ?i
  } GROUP BY ?segment ?o
} GROUP BY ?segment HAVING (COUNT(?o) >= 200) ORDER BY DESC(?avg_order_value) LIMIT 1
```

</details>

### Q100

**For leads that first contacted Olist in 2018 and were converted into closed deals, what item revenue did their sellers generate from orders purchased in 2018, by lead origin? Give the three origins with the most revenue and their revenue.**

Answer:

| origin | revenue |
| --- | --- |
| unknown | 210,270.15 |
| organic_search | 204,274.45 |
| paid_search | 142,815.75 |

<details>
<summary>SQL and SPARQL</summary>

```sql
select l.origin, sum(i.price) as revenue
from marketing_qualified_leads l
join closed_deals d using (mql_id)
join order_items i using (seller_id)
join orders o using (order_id)
where l.first_contact_date >= '2018-01-01' and l.first_contact_date < '2019-01-01' and o.order_purchase_timestamp >= '2018-01-01' and o.order_purchase_timestamp < '2019-01-01' and l.origin is not null
group by 1
order by revenue desc
limit 3
```

```sparql
SELECT ?origin (SUM(?p) AS ?revenue) WHERE {
  ?lead ex:hasOrigin/rdfs:label ?origin ;
  ex:firstContactDate ?f ;
  ex:convertedTo/ex:producesSeller ?s FILTER(YEAR(?f) = 2018) ?i ex:soldBy ?s ;
  ex:price ?p .
  ?o ex:containsItem ?i ;
  ex:orderPurchaseTimestamp ?t FILTER(YEAR(?t) = 2018)
} GROUP BY ?origin ORDER BY DESC(?revenue) LIMIT 3
```

</details>
