# Literature Review: Customer Churn Prediction

## 1. Introduction

Customer churn prediction is a supervised classification problem in which historical customer attributes are used to estimate whether a customer is likely to discontinue a service. In telecommunications and subscription services, the practical goal is usually to prioritize retention attention rather than to make an automatic final decision about an individual customer.

The project uses a public IBM Telco Customer Churn sample dataset and compares machine-learning approaches before serving a selected model. The reviewed literature motivates three project design choices: compare more than one classifier, evaluate beyond accuracy because the target is imbalanced, and distinguish statistical model quality from actual business profit.

## 2. Prior research

### 2.1 Coussement and Van den Poel (2008)

Coussement and Van den Poel examine support vector machines for churn prediction in a subscription-service setting and compare parameter-selection approaches. Their work also benchmarks the SVM approach against logistic regression and random forests. The study illustrates that model selection and parameter tuning matter, and that a more complex algorithm should be compared with established baselines rather than assumed to be superior.

**Relevance to this project:** the project evaluates candidate classifiers and uses a final model-selection process rather than assuming one algorithm is best for every dataset.

### 2.2 Burez and Van den Poel (2009)

Burez and Van den Poel focus on class imbalance in customer churn prediction. They discuss evaluation using measures such as AUC and lift, and investigate sampling approaches and modeling techniques including gradient boosting and weighted random forests. This work supports evaluating the positive churn class explicitly instead of relying only on overall accuracy.

**Relevance to this project:** the dataset has a minority churn class (approximately 26.5% in the recorded raw label counts). Precision, recall, F1, ROC-AUC, average precision, and the confusion matrix are therefore reported alongside accuracy.

### 2.3 Verbeke et al. (2012)

Verbeke and co-authors argue that churn models should be assessed with business-oriented measures as well as statistical measures. Their profit-driven approach considers the expected value of targeting a selected fraction of customers in retention campaigns. They also report that different classifiers can perform comparably and that model selection should reflect the intended business objective.

**Relevance to this project:** the current system is an academic prediction demonstration. It reports classification metrics but does not estimate retention campaign profit, intervention cost, or customers saved. Such measures are recommended for a future business validation phase.

## 3. Dataset context

The IBM Telco Customer Churn sample contains 7,043 rows and 21 columns in the raw CSV. The target is `Churn`; `customerID` is an identifier and is excluded from the model input. The model table therefore contains 19 predictors plus the target. The source dataset description is available on the Kaggle dataset page and the IBM public sample repository.

## 4. Implications for the project

1. **Model comparison:** Compare candidate models using a consistent split and feature-processing pipeline.
2. **Imbalanced classification:** Do not use accuracy as the only decision criterion. Review recall and precision together because false negatives and false positives have different consequences.
3. **Threshold selection:** The recorded threshold is approximately 0.3291. This is a classification operating point, not evidence that the output is a calibrated probability.
4. **Business validation:** To move beyond an academic prototype, the team would need retention costs, intervention success rates, customer value, and a controlled pilot.
5. **Generalization:** Results on one public sample dataset do not establish performance on a live telecom provider's current customers.

## 5. Project-specific model result

The selected deployed model is a Random Forest pipeline. Recorded test results are accuracy 77.483%, precision 56.232%, recall 69.039%, F1 61.981%, ROC-AUC 84.069%, and average precision 67.087%. Recorded confusion matrix: `[[625, 151], [87, 194]]` (actual classes by rows; predicted classes by columns).

Project notes indicate that Gradient Boosting had a higher Average Precision value among the candidates considered but was not eligible under the final model-selection process. The final report should link the exact candidate comparison table and eligibility rule from the model artifacts/notebook so this choice is transparent.

## 6. Limitations of this review

This is a focused review of selected research relevant to churn classification, class imbalance, and business evaluation; it is not an exhaustive systematic review. The project uses an educational sample dataset and does not reproduce the exact data, sampling, or business context of the cited studies.

## 7. References

1. Coussement, K., & Van den Poel, D. (2008). *Churn prediction in subscription services: An application of support vector machines while comparing two parameter-selection techniques*. Expert Systems with Applications, 34(1), 313–327. https://doi.org/10.1016/j.eswa.2006.09.038
2. Burez, J., & Van den Poel, D. (2009). *Handling class imbalance in customer churn prediction*. Expert Systems with Applications, 36(3), 4626–4636. https://doi.org/10.1016/j.eswa.2008.05.027
3. Verbeke, W., Dejaeger, K., Martens, D., Hur, J., & Baesens, B. (2012). *New insights into churn prediction in the telecommunication sector: A profit driven data mining approach*. European Journal of Operational Research, 218(1), 211–229. https://doi.org/10.1016/j.ejor.2011.09.031
4. Kaggle dataset listing: *Telco Customer Churn* (blastchar). https://www.kaggle.com/datasets/blastchar/telco-customer-churn
5. IBM public sample repository: https://github.com/IBM/telco-customer-churn-on-icp4d
