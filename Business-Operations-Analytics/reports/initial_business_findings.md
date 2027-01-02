
# Business Operations & Strategic Performance Analysis

## 1. Project Overview

This project analyses a fictional global retail dataset covering 2012–2015. The objective is to evaluate financial performance, customer economics, discount effectiveness and operational efficiency to identify potential business improvement opportunities.

**Dataset:** Global Superstore 2016  
**Tools:** Python, SQL, Excel and Power BI  
**Dataset size:** 51,290 transaction rows, 25,728 unique orders and 17,415 unique customers.

All monetary figures are reported in the dataset's original units because the workbook does not explicitly establish a currency.

---

## 2. Overall Financial Performance

| Metric | Result |
|---|---:|
| Transaction rows | 51,290 |
| Unique orders | 25,728 |
| Revenue | 12,642,501.91 |
| Profit | 1,467,457.29 |
| Overall profit margin | 11.61% |

### Yearly Performance

| Year | Revenue | Profit | Profit Margin |
|---|---:|---:|---:|
| 2012 | 2,259,450.90 | 248,940.81 | 11.02% |
| 2013 | 2,677,438.69 | 307,415.28 | 11.48% |
| 2014 | 3,405,746.45 | 406,935.23 | 11.95% |
| 2015 | 4,299,865.87 | 504,165.97 | 11.73% |

Revenue and profit increased throughout the four-year period. However, in 2015, profit growth of 23.89% was lower than revenue growth of 26.25%. The profit margin also declined slightly from 11.95% to 11.73%.

**Opportunity:** Investigate the factors behind the slower profit growth in 2015, particularly discounting and product mix.

---

## 3. Market Performance

| Market | Revenue | Profit | Margin |
|---|---:|---:|---:|
| Asia Pacific | 4,042,658.27 | 403,176.04 | 9.97% |
| Europe | 3,287,336.23 | 449,551.72 | 13.68% |
| USCA | 2,364,129.03 | 304,214.41 | 12.87% |
| LATAM | 2,164,605.17 | 221,643.49 | 10.24% |
| Africa | 783,773.21 | 88,871.63 | 11.34% |

Europe achieved the highest profit margin, while Asia Pacific generated the most revenue but had a comparatively lower margin.

**Opportunity:** Examine pricing, discounting and product mix in Asia Pacific to identify potential profitability improvements.

---

## 4. Product Profitability

Tables was the only loss-making product subcategory.

| Subcategory | Revenue | Profit | Margin |
|---|---:|---:|---:|
| Tables | 757,041.92 | -64,083.39 | -8.46% |
| Copiers | 1,509,436.27 | 258,567.55 | 17.13% |
| Phones | 1,706,824.14 | 216,717.01 | 12.70% |
| Accessories | 749,237.02 | 129,626.31 | 17.30% |
| Bookcases | 1,466,572.24 | 161,924.42 | 11.04% |

**Opportunity:** Investigate the pricing, discounting and cost structure of Tables before considering any product-level changes.

---

## 5. Discount Profitability Analysis

| Discount Band | Revenue | Profit | Margin | Loss-Making Rows |
|---|---:|---:|---:|---:|
| 0% | 6,992,410.95 | 1,770,695.27 | 25.32% | 0% |
| 1–10% | 1,962,618.85 | 338,189.26 | 17.23% | 19.26% |
| 11–20% | 1,757,261.34 | 173,254.84 | 9.86% | 23.32% |
| 21–30% | 382,554.69 | -21,155.61 | -5.53% | 62.15% |
| 31–50% | 1,176,031.43 | -380,944.82 | -32.39% | 87.36% |
| Above 50% | 371,624.66 | -412,581.66 | -111.02% | 100% |

Profitability deteriorated substantially across the higher discount bands.

This is an observed relationship and does not independently establish that discounts caused the losses.

**Opportunity:** Review high-discount transactions, especially in loss-making products and markets. Evaluate whether discount limits or approval rules could improve profitability.

---

## 6. Customer Economics

### Customer Segment Performance

| Segment | Customers | Revenue | Profit Margin |
|---|---:|---:|---:|
| Consumer | 8,987 | 6,507,949.42 | 11.51% |
| Corporate | 5,221 | 3,824,697.52 | 11.54% |
| Home Office | 3,207 | 2,309,854.97 | 11.99% |

Consumer customers generated the largest revenue and profit contribution. Home Office had the highest profit margin.

### Purchase Frequency

| Customer Group | Customers | Average Revenue per Customer | Margin |
|---|---:|---:|---:|
| One-Time | 11,979 | 469.16 | 10.43% |
| Repeat | 5,235 | 1,236.51 | 12.34% |
| Frequent | 201 | 2,732.76 | 15.05% |

Customers with more frequent purchases had higher average revenue and profitability.

**Opportunity:** Explore retention initiatives and repeat-purchase strategies while evaluating their cost and effectiveness.

### Customer Profitability

| Customer Group | Customers | Revenue | Profit |
|---|---:|---:|---:|
| Profitable | 12,909 | 10,376,019.93 | 2,240,659.01 |
| Loss-Making | 4,427 | 2,251,428.24 | -773,201.72 |
| Break-Even | 79 | 15,053.74 | 0.00 |

A substantial group of customers generated negative aggregate profit. Customer-level profitability deserves further investigation rather than relying on revenue alone.

---

## 7. Operational Efficiency

### Shipping Mode

| Shipping Mode | Orders | Average Delivery Days | Profit Margin | Return Rate |
|---|---:|---:|---:|---:|
| Same Day | 1,349 | 0.04 | 11.42% | 4.00% |
| First Class | 3,845 | 2.18 | 11.37% | 4.14% |
| Second Class | 5,146 | 3.23 | 11.40% | 4.08% |
| Standard Class | 15,405 | 5.00 | 11.75% | 4.27% |

Profit margins were relatively similar across shipping modes. Standard Class had the highest margin, while Same Day had the shortest recorded delivery duration.

### Order Priority

| Priority | Orders | Average Delivery Days | Profit Margin |
|---|---:|---:|---:|
| Medium | 14,729 | 4.52 | 11.87% |
| High | 7,828 | 3.09 | 11.04% |
| Critical | 1,973 | 1.81 | 12.60% |
| Low | 1,215 | 6.48 | 10.33% |

Critical orders had the highest margin and shortest average delivery duration. Low-priority orders had the lowest margin and longest duration.

These are descriptive comparisons and do not establish causation.

### Regional Profitability

Some substantial regional differences were identified.

| Region | Revenue | Profit | Margin |
|---|---:|---:|---:|
| Eastern Europe | 310,033.44 | 77,084.88 | 24.86% |
| North Africa | 233,216.61 | 57,836.25 | 24.80% |
| Central Africa | 143,630.01 | 35,383.71 | 24.64% |
| Central Asia | 19,311.46 | -7,282.01 | -37.71% |
| Western Africa | 173,878.81 | -50,407.79 | -28.99% |
| Western Asia | 317,106.96 | -53,921.67 | -17.00% |

Central Asia, Western Africa and Western Asia were loss-making regions.

**Opportunity:** Investigate their discounting, product mix and cost structure. Smaller regional order volumes should be considered when interpreting margins.

### Product Returns

| Subcategory | Returned Orders | Return Rate |
|---|---:|---:|
| Labels | 127 | 5.16% |
| Tables | 38 | 4.55% |
| Accessories | 129 | 4.46% |
| Copiers | 94 | 4.43% |
| Appliances | 59 | 3.52% |

Labels had the highest subcategory return rate, while Appliances had the lowest.

**Opportunity:** Investigate return reasons and product quality or fulfilment issues in higher-return categories.

---

## 8. Initial Strategic Opportunities

1. **Discount governance:** Investigate high-discount transactions and assess whether discount controls could improve margins.
2. **Regional profitability:** Review loss-making regions to identify pricing, product mix or cost-related issues.
3. **Product portfolio:** Investigate the negative profitability of Tables.
4. **Customer retention:** Explore opportunities to increase repeat purchasing and customer lifetime value.
5. **Customer profitability:** Identify patterns among loss-making customers and assess whether service or fulfilment costs contribute.
6. **Returns management:** Investigate subcategories with higher return rates.
7. **Growth quality:** Understand why profit growth lagged revenue growth in 2015.

---

## 9. Data Limitations

- The dataset is fictional and should not be interpreted as actual company performance.
- The currency is not explicitly established in the workbook.
- The dataset does not provide unit costs, marketing expenses or detailed fulfilment costs.
- Returns are recorded at order level, while the Orders table contains multiple product rows per order.
- The dataset does not contain promised delivery dates, so late-delivery performance cannot be directly evaluated.
- Relationships between discounting, delivery and profitability are observational and should not be treated as causal.
- Some regional and product-level findings have relatively small sample sizes.

## 10. Next Steps

- Advanced strategic analysis using SQL and Python.
- Customer and product concentration analysis.
- Financial and operational visualisations.
- Excel-based analysis and reporting.
- Interactive Power BI executive dashboard.
- Final business recommendations supported by the analysis.
