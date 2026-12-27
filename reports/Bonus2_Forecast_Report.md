# Bonus 2 – Four-Week Night Demand Forecast

## 1. Objective

The objective of this analysis is to forecast Night Owl order demand for the next four weeks using historical night-order data.

The forecast can help Zippto plan rider availability, store operations and night-time capacity.

## 2. Historical Data

- Historical period: 28 September 2026 to 22 November 2026.
- Total historical observations: 56 days.
- Night period: 12:00 AM to 4:00 AM.
- Target variable: Daily delivered night orders.

## 3. Forecasting Method

A Holt-Winters time-series forecasting approach with additive trend and weekly seasonality was implemented.

The model uses historical demand patterns to estimate future daily night orders.

A weekly seasonal-naive method was also considered as a baseline for model validation.

## 4. Four-Week Forecast

| Week | Predicted Night Orders |
|---|---:|
| Week 1 | 3,511 |
| Week 2 | 3,494 |
| Week 3 | 3,477 |
| Week 4 | 3,461 |
| **Total** | **13,943** |

Forecast period: 23 November 2026 to 20 December 2026.

## 5. Key Findings

1. The model predicts approximately 13,943 night orders over four weeks.
2. Week 1 has the highest predicted demand.
3. Predicted weekly demand gradually decreases.
4. Week 4 has the lowest predicted demand.
5. The forecast suggests relatively stable demand with a slight downward trend.

## 6. Business Recommendations

- Plan rider availability according to expected daily demand.
- Monitor demand changes across weekdays and weekends.
- Avoid excessive rider allocation during periods of lower expected demand.
- Compare actual demand against forecast values to improve future predictions.
- Consider contribution margin alongside order volume when planning night operations.

## 7. Limitations

- The forecast is based on 56 days of historical observations.
- Unexpected promotions, weather, operational disruptions and customer behaviour changes may affect actual demand.
- Point forecasts do not guarantee actual future order volumes.
- Forecast accuracy should be evaluated using validation metrics and comparison with a baseline model.

## 8. Conclusion

The four-week forecasting analysis estimates 13,943 Night Owl orders between 23 November and 20 December 2026.

The results provide a planning reference for night-time operations. Zippto should combine demand forecasts with unit economics before making staffing or expansion decisions.