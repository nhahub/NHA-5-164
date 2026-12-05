# دليل العرض العملي للمناقشة

## روابط العرض العامة

- الموقع: https://customer-churn-demo.duckdns.org
- Health Check: https://customer-churn-demo.duckdns.org/api/health
- Prediction API: `POST https://customer-churn-demo.duckdns.org/api/predict`

## خطوات العرض

1. افتح رابط الموقع وتأكد أن الاتصال HTTPS.
2. جرّب إدخال بيانات اصطناعية من نموذج الواجهة.
3. اعرض نتيجة التنبؤ، ووضح الفرق بين `churn_prediction` و`churn_probability`.
4. افتح Health Check واعرض `status`, `selected_model`, و`threshold`.
5. افتح AWS CloudWatch → Logs → Log groups → `/customer-churn/api` لعرض سجلات الطلبات الحديثة.
6. افتح CloudWatch → Dashboards → `Customer-Churn-Monitoring`.
7. اعرض حالتي التنبيه `Customer-Churn-High-CPU` و`Customer-Churn-API-ServerErrors`.
8. تجنب عرض AWS credentials أو الحسابات الخاصة أو أي بيانات عملاء حقيقية.

## تفسير التنبؤ

- `churn_prediction = 0`: الدرجة أقل من threshold، والنموذج لم يصنف السجل كحالة churn.
- `churn_prediction = 1`: الدرجة تساوي أو تتجاوز threshold، والنموذج صنف السجل كحالة churn.
- `churn_probability` هو model score للفئة `Churn=1`؛ لم يتم إثبات أنه calibrated probability.

## ملاحظات تشغيلية

- الموقع يعمل على EC2 داخل AWS، لذلك إغلاق جهاز العرض لا يوقف الموقع طالما EC2 والـ container يعملان.
- CloudWatch Logs retention محدد بـ 7 أيام؛ هذه المدة تخص السجلات فقط.
- قبل العرض، تحقق من Security Group وأن TCP/8000 غير متاح للعامة، وأن منافذ الويب المطلوبة فقط متاحة.
- استخدم بيانات اصطناعية فقط؛ واجهة العرض لا تحتوي على تسجيل دخول أو rate limiting.
