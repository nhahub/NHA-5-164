# UI/UX Design and Prototyping

## 1. Interface purpose

The web interface allows a demonstration user to enter supported customer attributes, request a churn prediction, and view the resulting class and model score.

## 2. Main screen structure

The deployed interface should be documented using an actual screenshot captured from the live site. The following is a content-level wireframe, not a pixel-perfect representation of the deployed page:

```text
+-----------------------------------------------------------+
| Customer Churn Prediction                                 |
| Enter customer attributes to request a model prediction.  |
+-----------------------------------------------------------+
| Customer / service attributes                             |
| [Gender]             [Senior Citizen]                     |
| [Partner]            [Dependents]                         |
| [Tenure]             [Phone Service]                      |
| [Multiple Lines]     [Internet Service]                   |
| [Online Security]    [Online Backup]                      |
| [Device Protection]  [Tech Support]                       |
| [Streaming TV]       [Streaming Movies]                   |
| [Contract]           [Paperless Billing]                  |
| [Payment Method]     [Monthly Charges]                    |
| [Total Charges]                                           |
|                                                           |
|                         [Predict Churn]                   |
+-----------------------------------------------------------+
| Result: [Predicted class]                                 |
| Model score: [score]                                      |
| Note: score is not a calibrated probability.              |
+-----------------------------------------------------------+
```

## 3. UI/UX guidelines

- Use clear labels that match the API field semantics.
- Group related service, contract, and billing fields.
- Distinguish input controls from the result panel.
- Show loading feedback while an API request is in progress.
- Display validation errors near the relevant field where supported.
- Keep the result text understandable and avoid implying certainty.
- State that the model score is not calibrated as a real-world probability.
- Maintain readable contrast, keyboard accessibility, and responsive layout.

## 4. Screenshots to attach

Add redacted screenshots under `04_System_Design/UI_UX/` or in this folder once captured:

1. Landing page / input form.
2. Completed form with synthetic example values.
3. Prediction result.
4. Error/validation state, if implemented.
5. Mobile or narrow-screen view, if supported.

Do not place real customer information, credentials, IPs, or AWS account details in screenshots.
