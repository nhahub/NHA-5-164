# توقع مغادرة العملاء — تعليمات التشغيل والتوثيق

## نظرة عامة على المشروع

يهدف المشروع إلى بناء نموذج تعلم آلي (Machine Learning) للتنبؤ باحتمالية مغادرة العملاء للشركة (Customer Churn Prediction).


**الموديل النهائي المختار: Random Forest.**

تمت مقارنة سبعة موديلات باستخدام Repeated Stratified Cross-Validation، ثم اقتصر الاختيار النهائي على ثلاثة موديلات حددها صاحب المشروع:

- Logistic Regression
- k-Nearest Neighbors (k-NN)
- Random Forest

تم اختيار Random Forest من بين الموديلات الثلاثة المؤهلة، ثم إعادة تدريبه على بيانات التدريب والتحقق معًا (Train + Validation).

## متطلبات التشغيل

- Python 3.10.12
- نظام Windows أو macOS أو Linux
- اتصال بالإنترنت أثناء تثبيت المكتبات لأول مرة.

## التشغيل على Windows

يجب تنفيذ الأوامر التالية من جذر المشروع `customer-churn-mlops`.

### 1. إنشاء البيئة الافتراضية

```powershell
py -m venv .venv
```

إذا ظهر أن الأمر `py` غير معروف، استخدم البديل:

```powershell
python -m venv .venv
```

### 2. تثبيت المكتبات

```powershell
.venv\Scripts\python.exe -m pip install -r "ML Models/requirements.txt"
```

### 3. تشغيل التنبؤ

```powershell
.venv\Scripts\python.exe "ML Models/predict.py" --input "ML Models/artifacts/example_request.json"
```

### 4. تشغيل الاختبارات

```powershell
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider tests "ML Models/test_models.py"
```

## التشغيل على macOS / Linux

يجب تنفيذ الأوامر التالية من جذر المشروع.

### 1. إنشاء البيئة الافتراضية

```bash
python3 -m venv .venv
```

### 2. تثبيت المكتبات

```bash
.venv/bin/python -m pip install -r "ML Models/requirements.txt"
```

### 3. تشغيل التنبؤ

```bash
.venv/bin/python "ML Models/predict.py" --input "ML Models/artifacts/example_request.json"
```

### 4. تشغيل الاختبارات

```bash
.venv/bin/python -m pytest -q -p no:cacheprovider tests "ML Models/test_models.py"
```

## إعادة التدريب

لإعادة تدريب الموديل وتشغيل مقارنة الموديلات، نفّذ الأمر التالي من جذر المشروع.

على Windows:

```powershell
.venv\Scripts\python.exe "ML Models/train.py"
```

على macOS / Linux:

```bash
.venv/bin/python "ML Models/train.py"
```

تستغرق عملية التدريب عدة دقائق بسبب ضبط إعدادات الموديلات السبعة باستخدام Cross-Validation.

تُحفظ جميع مخرجات التدريب داخل:

```text
ML Models/artifacts/
```

يمكن تحديد مجلد إخراج مختلف باستخدام الوسيط `--output-dir`، كما يمكن تحديد مجلد الموديل المحفوظ عند التنبؤ باستخدام `--artifact-dir`.

## الموديلات المستخدمة

تمت مقارنة الموديلات السبعة التالية:

1. Logistic Regression
2. k-Nearest Neighbors (k-NN)
3. Gaussian Naive Bayes
4. Decision Tree
5. Random Forest
6. Calibrated RBF Support Vector Classifier
7. Gradient Boosting

تم استخدام Repeated Stratified 5-Fold Cross-Validation مع 3 تكرارات، وكان Average Precision هو المقياس الأساسي للمقارنة.

**ملاحظة حول اختيار الموديل:**

حقق Gradient Boosting أعلى نتيجة Average Precision في المقارنة العامة، لكنه لم يكن ضمن الموديلات المؤهلة للاختيار النهائي. اقتصر الاختيار النهائي على Logistic Regression وk-NN وRandom Forest وفقًا لنطاق الاختيار المحدد للمشروع. وبناءً على نتائج المقارنة، تم اختيار Random Forest.

## نتائج تقييم الموديل

تم تقييم الموديل النهائي على مجموعة الاختبار (Test Set) باستخدام Threshold يساوي تقريبًا 0.3291.

| مقياس الأداء | النتيجة |
|---|---:|
| Accuracy | 77.48% |
| Precision | 56.23% |
| Recall | 69.04% |
| F1-score | 61.98% |
| ROC-AUC | 84.07% |
| Average Precision | 67.09% |

### تأثير Threshold على النتائج

تم اختيار Threshold بناءً على تعظيم F1-score للفئة الإيجابية باستخدام احتمالات Out-of-Fold على بيانات التدريب والتحقق.

تختلف مقاييس الأداء عند تغيير Threshold:

| Threshold | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| 0.3291 | 77.48% | 56.23% | 69.04% | 61.98% |
| 0.5 | 79.75% | 68.11% | 44.84% | 54.08% |

اختيار Threshold الأقل يزيد قدرة النموذج على اكتشاف العملاء المتوقع مغادرتهم، لكنه قد يزيد أيضًا من الإنذارات الإيجابية الخاطئة.

لذلك يجب اختيار Threshold وفقًا لأهداف الشركة وتكلفة فقدان العملاء وتكلفة التواصل مع العملاء الذين قد لا يغادرون.

## تقسيم البيانات

تم استخدام البيانات بالشكل التالي:

| مجموعة البيانات | عدد الصفوف |
|---|---:|
| Training | 4,930 |
| Validation | 1,056 |
| Test | 1,057 |

تمت إعادة تدريب الموديل النهائي على بيانات Training + Validation، مع الاحتفاظ بمجموعة Test للتقييم النهائي في التشغيل الحالي.

## الملفات المسلّمة

جميع الإضافات الخاصة بالمشروع موجودة داخل مجلد `ML Models`.

| الملف | الوظيفة |
|---|---|
| `predict.py` | تنفيذ التنبؤ من ملف JSON لعميل واحد أو مجموعة عملاء، مع فحص المدخلات واستخدام Threshold المحفوظ |
| `train.py` | تدريب الموديلات ومقارنتها واختيار الموديل النهائي وحفظ النتائج |
| `test_models.py` | اختبار صحة المدخلات والحفظ والتحميل واتساق نتائج التنبؤ |
| `requirements.txt` | تحديد إصدارات المكتبات المطلوبة |
| `artifacts/churn_pipeline.joblib` | خط المعالجة والموديل النهائي المحفوظ |
| `artifacts/metrics.json` | مقاييس الأداء وThreshold وإعدادات الموديل والقيود العلمية والبصمات |
| `artifacts/input_contract.json` | تعريف الخصائص الـ19 المطلوبة والقيم المسموح بها |
| `artifacts/cv_comparison.csv` | مقارنة الموديلات السبعة باستخدام Repeated Cross-Validation |
| `artifacts/feature_importance.csv` | أهمية الخصائص الـ19 باستخدام Permutation Importance ومقياس Average Precision |
| `artifacts/example_request.json` | مثال اصطناعي لمدخلات التنبؤ |
| `artifacts/example_response.json` | مثال اصطناعي لنتيجة التنبؤ |
| `original_files_sha256.json` | بصمات SHA256 للتحقق من الحفاظ على الملفات الأصلية |

## الخصائص المطلوبة للتنبؤ

يستقبل الموديل 19 خاصية (Features) تمثل بيانات العميل، مثل:

- Gender
- SeniorCitizen
- Partner
- Dependents
- Tenure
- PhoneService
- MultipleLines
- InternetService
- OnlineSecurity
- OnlineBackup
- DeviceProtection
- TechSupport
- StreamingTV
- StreamingMovies
- Contract
- PaperlessBilling
- PaymentMethod
- MonthlyCharges
- TotalCharges

يجب الالتزام بأسماء الخصائص والقيم المسموح بها المحددة في:

```text
ML Models/artifacts/input_contract.json
```

## تفسير نتيجة التنبؤ

تعني قيمة `churn_prediction` ما يلي:

- `0`: النموذج يتوقع استمرار العميل مع الشركة.
- `1`: النموذج يتوقع مغادرة العميل للشركة.

أما `churn_probability` فتمثل الاحتمالية المقدرة لمغادرة العميل.

هذه التوقعات احتمالية وليست ضمانًا لما سيحدث فعليًا.

## ملاحظات وقيود علمية

1. تم استخدام مجموعة الاختبار لتقييم الموديل في التشغيل الحالي، ولم تُستخدم لاختيار الموديل أو ضبط إعداداته في هذا التشغيل.
2. سبق تقييم مجموعة الاختبار في إصدارات سابقة من المشروع، كما تم فحص البيانات كاملة خلال مرحلة الاستكشاف (EDA). لذلك لا ينبغي اعتبار نتائج الاختبار تقييمًا مستقلًا تمامًا على بيانات جديدة لم يسبق الاطلاع عليها.
3. تم اختيار الموديل وإعداداته وThreshold باستخدام Cross-Validation على بيانات التدريب والتحقق، وبالتالي قد تحتوي نتائج التقييم أثناء التطوير على قدر من Selection Bias.
4. لا تمثل النتائج ضمانًا للأداء على بيانات مستقبلية أو في بيئة تشغيل فعلية (Production).
5. لم يتم تحديد تكاليف الأعمال الناتجة عن فقدان العملاء أو الإنذارات الخاطئة، ولذلك لم تتم مواءمة Threshold مع تكلفة تجارية محددة.
6. لم يتم تقديم دراسة مستقلة للعدالة (Fairness) أو دراسة متخصصة لمعايرة الاحتمالات (Probability Calibration).
7. ملف `churn_pipeline.joblib` يستخدم تنسيق Joblib/Pickle، لذلك يجب تحميله فقط من مصدر موثوق، ويفضل استخدام إصدارات المكتبات المتوافقة مع بيئة التدريب.

