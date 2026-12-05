# Key Performance Indicators (KPIs)

This document separates **measured project results** from **proposed operational targets**. A target is not an achieved result unless measurement evidence is attached.

## 1. Model-quality indicators (recorded test results)

| KPI | Recorded value | Interpretation |
|---|---:|---|
| Accuracy | 77.483% | Overall fraction of correct classifications |
| Precision | 56.232% | Among predicted churners, fraction that were actual churners |
| Recall | 69.039% | Among actual churners, fraction detected by the model |
| F1-score | 61.981% | Harmonic mean of precision and recall |
| ROC-AUC | 84.069% | Ranking discrimination across thresholds |
| Average Precision | 67.087% | Precision-recall summary; useful with class imbalance |
| Decision threshold | 0.3290680662655575 | Recorded threshold used for the final decision rule |

Recorded confusion matrix: `[[625, 151], [87, 194]]` with rows = actual No Churn/Churn and columns = predicted No Churn/Churn.

These values are from the project's recorded evaluation artifacts. The project notes also indicate that the test data had been inspected in earlier iterations and EDA was performed before the split. Therefore, these numbers should be presented as project-reported results, not as a pristine independent external validation. The output score is not established as a calibrated probability.

## 2. Proposed service KPIs — targets, not measured claims

| KPI | Proposed target | Measurement method | Current evidence/status |
|---|---|---|---|
| API availability during demo | At least 99% during the agreed demo window | Successful health checks / total scheduled checks | No formal uptime series or SLA recorded |
| API response latency | p95 below 2 seconds for normal demo payloads | Timestamped request measurements under a defined load | Not measured/documented yet |
| HTTP 5xx rate | Below 1% of requests in a reporting window | CloudWatch `ServerErrors` divided by request count | Metrics/alarm configured; baseline ratio not reported |
| Prediction success rate | At least 99% of valid requests return a valid response | Application request/success counts | Needs a dedicated success metric and test evidence |
| Monitoring visibility | CPU, request count, server errors, and network traffic visible | CloudWatch dashboard review | Dashboard configured |
| Alert detection | CPU >80% for two consecutive 5-minute periods; server errors >0 in a 60-second period | CloudWatch alarm state history | Alarm thresholds configured; notification delivery not configured |
| Log retention | 7 days | CloudWatch Log Group retention configuration | Configured for `/customer-churn/api` |

## 3. Business KPIs (not available in this academic demo)

The project does not currently measure retention campaign conversion, customers saved, revenue retained, campaign cost, customer lifetime value, or profit uplift. These require real business outcomes and a controlled evaluation. They must not be claimed as project results.
