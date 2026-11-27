أكيد. قرأت الملفات اللي رفعتيها، والفاينل أسهل مما يبدو أول ما نشوف كمية الملفات. الفكرة الأساسية ليست بناء أفضل موديل ML فقط، بل **التصرف كأنك Data Consultant** وتقدمي Business Proposal مبني على البيانات.  

# المطلوب باختصار

أنتِ موظفة جديدة في شركة استشارات.

عندك شركة اتصالات (Company A) عندها بيانات عملاء واستخدام خدمات الاتصالات.

المطلوب:

1. تعملي EDA (تحليل استكشافي للبيانات)
2. تختاري مشكلة Business حقيقية
3. تبني Model واحد على الأقل
4. تستخدمي نتائج الموديل لإقناع العميل بحل أو مشروع جديد
5. تعرضي كل ده في Presentation لا تزيد عن 15 Slide 

---

# أهم نقطة

معظم الناس هتغلط هنا:

❌ "بنيت Random Forest و Accuracy = 90%"

هذا غير كافٍ.

هم يريدون:

✅ "اكتشفنا أن العملاء المعرضين للـ Churn لديهم خصائص معينة، لذلك نقترح نظام إنذار مبكر للاحتفاظ بالعملاء مما قد يقلل خسارة العملاء بنسبة X"

---

# ما هي البيانات؟

عندك ملفين رئيسيين:

### Client.csv

بيانات العملاء:

* الدخل Income
* الحالة الاجتماعية
* عدد السيارات
* عدد الأطفال
* نوع الجهاز
* مدة الاشتراك
* سعر الهاتف
* إلخ

### Record.csv

بيانات الاستخدام:

* عدد المكالمات
* الدقائق المستخدمة
* الإيرادات
* المكالمات الفاشلة
* خدمة العملاء
* roaming
* وغيرها

وفي البيانات يوجد متغير مهم جدًا:

### churn

هل العميل ترك الشركة أم لا

0 = بقي

1 = غادر

وده غالبًا أسهل وأقوى Target للفاينل. 

---

# أنصحك تعملي إيه؟

اختاري مشروع:

## Customer Churn Prediction

يعني:

"التنبؤ بالعملاء الذين سيتركون شركة الاتصالات"

ده:

* سهل
* واضح
* Business Value عالية
* موجود Target جاهز

---

# خطوات التنفيذ

## الخطوة 1

اقرئي البيانات

```python
client = pd.read_csv("Client.csv")
record = pd.read_csv("Record.csv")
```

---

## الخطوة 2

اعملي Merge

غالبًا على:

```python
Customer_ID
```

---

## الخطوة 3

EDA

اعملي:

### نسبة Churn

```python
df["churn"].value_counts()
```

### توزيع الدخل

```python
sns.histplot(df["income"])
```

### churn حسب الدخل

```python
sns.boxplot(x="churn", y="income")
```

### churn حسب مدة الاشتراك

```python
sns.boxplot(x="churn", y="months")
```

### churn حسب عدد مكالمات خدمة العملاء

```python
sns.boxplot(x="churn", y="custcare_Mean")
```

---

# ابحثي عن إجابات مثل:

هل العملاء الذين يتصلون بخدمة العملاء كثيرًا يتركون الشركة أكثر؟

هل أصحاب الإيرادات المنخفضة يغادرون أكثر؟

هل العملاء الجدد يغادرون أكثر؟

---

# الخطوة 4

تنظيف البيانات

### Missing Values

```python
df.isnull().sum()
```

### Encoding

```python
pd.get_dummies()
```

---

# الخطوة 5

اختاري Features

مثلاً:

```python
X = df.drop("churn", axis=1)
y = df["churn"]
```

---

# الخطوة 6

Train Test Split

```python
train_test_split()
```

---

# الخطوة 7

ابني موديل

ابدئي بـ:

```python
RandomForestClassifier
```

ثم:

```python
XGBoost
```

لو متاح.

---

# الخطوة 8

قيّمي الموديل

استخدمي:

```python
Accuracy
Precision
Recall
F1
ROC AUC
```

وخصوصًا ROC-AUC لأنه مناسب للـ Churn. 

---

# الخطوة 9

Feature Importance

مهم جدًا

مثلاً:

```python
model.feature_importances_
```

اكتشفي:

أكثر 10 عوامل تسبب churn.

---

# الخطوة 10

Business Proposal

هنا الدرجات الكبيرة.

مثال:

### المشكلة

ارتفاع معدل فقدان العملاء.

### اكتشافنا

العملاء الذين:

* اشتراكهم حديث
* اتصالاتهم بخدمة العملاء كثيرة
* استخدامهم منخفض

أكثر عرضة للمغادرة.

### الحل

نظام AI Early Warning.

كل أسبوع:

* يحدد العملاء المعرضين للمغادرة
* يرسل لهم عروض احتفاظ
* خصومات
* باقات مخصصة

### التأثير

إذا احتفظنا بـ 10% من العملاء المعرضين للمغادرة:

* زيادة الإيرادات
* تقليل تكلفة اكتساب عملاء جدد

---

# شكل الـ Slides المقترح

1. Title
2. Business Background
3. Telecom Market
4. Dataset Overview
5. EDA #1
6. EDA #2
7. Problem Definition
8. Feature Engineering
9. Model
10. Results
11. Feature Importance
12. Business Proposal
13. Impact Estimation
14. Next Steps
15. References

وده مطابق تقريبًا للـ Workflow المقترح في الـ README. 

# نصيحتي

لو هدفك النجاح بدرجة كويسة:

**اعملي Churn Prediction + AI Retention System Proposal**

ده أوضح سيناريو في الداتا، وأسهل في الشرح، وغالبًا يعطي عرض قوي ومقنع للـ graders.

ولو حابة، ابعتيلي أول 5 صفوف من `Client.csv` و `Record.csv` أو اسم الأعمدة كامل، وأنا أعمل لكِ خطة تنفيذ دقيقة جدًا + كود الـ EDA والموديل خطوة بخطوة.
----
Raw Data
   ↓
EDA
   ↓
Hypothesis
   ↓
Feature Engineering
   ↓
Model
   ↓
Business Insight
   ↓
Business Proposal
   ↓
Slides