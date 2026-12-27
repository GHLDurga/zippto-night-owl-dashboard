# M3 – Twelve Business Questions and Answers

**Project:** Zippto Night Owl  
**Analysis period:** 28 September 2026 onwards  
**Dataset:** Cleaned delivered orders  
**Analysis tool:** Python – Pandas

## 1. Answers and Queries

| Q.No. | Business Question | Final Answer | Python Query |
|---|---|---|---|
| 1 | How many delivered orders are there after cleaning across all 16 weeks? | 316,981 orders | `delivered['order_id'].nunique()` |
| 2 | What is the net GMV by city since launch, ranked? | Bengaluru: ₹32,123,771.74; Mumbai: ₹29,164,027.49; Gurugram: ₹17,017,372.66; Hyderabad: ₹16,815,852.52 | `q2 = pd.DataFrame({'delivered_gmv': city_gmv, 'refund_gmv': city_refunds}).fillna(0)` followed by `q2['net_gmv'] = q2['delivered_gmv'] + q2['refund_gmv']` and `q2.sort_values('net_gmv', ascending=False)` |
| 3 | What percentage of orders since launch are night orders? | 16.89% | `night_order_share = (night_orders / total_orders) * 100` |
| 4 | What is the average order value of night and day orders? | Night: ₹475.08; Day: ₹575.30 | `q4 = delivered_post.groupby('time_period').agg(total_gmv=('gmv','sum'), total_orders=('order_id','nunique'))` followed by `q4['AOV'] = q4['total_gmv'] / q4['total_orders']` |
| 5 | What is the on-time delivery percentage for night and day? | Night: 80.31%; Day: 66.58% | `q5 = delivered_post.groupby('time_period').agg(total_orders=('order_id','nunique'), on_time_orders=('on_time','sum'))` followed by `q5['on_time_percentage'] = q5['on_time_orders'] / q5['total_orders'] * 100` |
| 6 | What is the contribution margin per order for night and day? | Night: -₹22.78; Day: ₹97.17 | `overall_cm` – calculated using net revenue minus rider, packaging and allocated night store costs, including zero-order store-nights. |
| 7 | Which city has the most negative contribution margin per night order? | Hyderabad: -₹53.96 per order | `night_city_cm.sort_values('cm_per_order', ascending=True)` |
| 8 | What percentage of night customers placed two or more night orders? | 85.72% | `repeat_rate = (repeat_customers / customers_with_night_orders) * 100` |
| 9 | What is the refund rate for night and day orders? | Night: 2.72%; Day: 1.83% | `q9['refund_rate_percentage'] = (q9['refunded_gmv'] / q9['delivered_gmv']) * 100` |
| 10 | How many duplicate order rows were removed? | 1,133 rows | `orders_raw.duplicated().sum()` |
| 11 | How many raw rows have UTC timestamps? | 102,224 rows | `len(orders_raw[orders_raw['source_system'] == 'legacy_pos'])` |
| 12 | What are the night orders per assigned user in the free-delivery and control groups, and the percentage lift? | Free delivery: 0.7467; Control: 0.6501; Lift: 14.85% | `q12 = experiment_data.groupby('experiment_group').agg(assigned_users=('customer_id','nunique'), total_night_orders=('night_orders','sum'), avg_night_orders_per_user=('night_orders','mean'))` |

## 2. Business Interpretation

### Revenue
Bengaluru generated the highest net GMV, followed by Mumbai, Gurugram and Hyderabad.

### Night Demand
Night orders accounted for 16.89% of delivered orders since launch.

### Customer Spending
Daytime AOV was higher than night-time AOV, indicating that night orders had a lower average basket value.

### Delivery Performance
Night deliveries achieved a higher on-time rate than daytime deliveries.

### Profitability
Night operations generated a negative contribution margin of ₹22.78 per order, while daytime operations generated a positive contribution margin of ₹97.17 per order.

Hyderabad had the most negative night contribution margin per order.

### Customer Retention
85.72% of customers who placed at least one night order placed two or more night orders.

### Refund Performance
Night refund rate was higher than daytime refund rate.

### Experiment
Customers assigned to free delivery generated 14.85% more night orders per assigned user than the control group.

## 3. Overall Conclusion

The analysis indicates that Night Owl has attracted repeat customers and increased night-time ordering activity. However, higher night demand does not automatically translate into profitability.

Zippto should focus on improving night-time unit economics, investigating city-level cost differences and evaluating whether free delivery generates sustainable incremental contribution margin before expanding the service.