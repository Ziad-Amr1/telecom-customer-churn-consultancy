"""Restructure notebook using a sequential builder - walk through original 
cells in order, inserting new cells before the appropriate anchor."""
import nbformat as nbf

NB_PATH = r"E:\course\03_Programming_Data\data_engineering\projects\Final_GUI\notebooks\final_submission.ipynb"

with open(NB_PATH, "r", encoding="utf-8") as f:
    nb = nbf.read(f, as_version=4)

cells = nb.cells
assert len(cells) == 51, f"Expected 51 cells, got {len(cells)}"

def md(src):
    return nbf.v4.new_markdown_cell(src)
def code(src):
    return nbf.v4.new_code_cell(src)

# Cells to remove by original index
# 11 = old Initial Hypothesis markdown (replaced)
# 15 = duplicate months.mean() (new version inserted at after(14))
# 25 = old "---" divider markdown (no longer needed)
# 26 = df["churn"].value_counts(normalize=True) duplicate
# 28 = empty
# 32 = boxplot eqpdays (redundant)
# 33 = boxplot ovrrev_Mean (redundant)
# 34 = boxplot change_mou (redundant)
# 50 = trailing empty
remove = {11, 15, 25, 26, 28, 32, 33, 34, 50}

# Build: anchor_orig_index → [cells to insert BEFORE that anchor]
BEFORE = {}

def ins(anchor, *cell_list):
    """Insert cells right before the original cell at `anchor`."""
    BEFORE.setdefault(anchor, []).extend(cell_list)

def after(anchor, *cell_list):
    """Insert cells right after the original cell at `anchor`."""
    ins(anchor + 1, *cell_list)

def end(*cell_list):
    """Insert cells at the very end."""
    ins(999, *cell_list)

# ============== INSERTION PLAN ==============

# Title + Imports at very start
ins(0,
    md("# Customer Churn Prediction\n\n### A Machine Learning Approach to Identifying At-Risk Customers\n\nThis notebook explores customer churn in a telecommunications context, performing exploratory data analysis, feature selection, and predictive modeling to identify factors that drive customer attrition."),
    md("## Imports"))

# Dataset Description + Client.csv Preview
ins(1,
    md("## Dataset Description\n\nTwo datasets are provided:\n\n- **Client.csv** (50 columns, 100,000 rows): Customer profile and demographic information\n- **Record.csv** (51 columns, 100,000 rows): Usage, revenue, and behavioral metrics\n\nThe target variable is `churn` (0 = stayed, 1 = left). `Customer_ID` is the shared key for merging."),
    md("### Client.csv Preview"))

# Data Understanding + Dataset Shapes
ins(2, md("## Data Understanding"), md("### Dataset Shapes"))

# Data Quality Assessment
ins(4, md("## Data Quality Assessment\n\n### Column Types and Missing Values"))

# Record.csv Preview
ins(5, md("### Record.csv Preview"))

# Missing Data + Initial Hypotheses (after .info())
after(8,
    md("#### Missing Data Observations\n\n- **Client.csv** has substantial missing data in demographic columns: `numbcars` (49%), `dwllsize` (38%), `ownrent` (34%), `income` (25%)\n- **Record.csv** has minimal missing data: 357\u2013891 missing values out of 100,000 rows\n- After merging and dropping rows with any missing values, ~98,269 rows remain \u2014 a loss of ~1,731 rows (1.7%), which is acceptable."),
    md("### Initial Hypotheses\n\nBefore proceeding with detailed analysis, three initial hypotheses were formulated based on domain knowledge:\n\n1. Customers with many customer-care calls are more likely to churn.\n2. New customers (shorter tenure) are more likely to churn.\n3. Customers with low usage may churn more often.\n\nThese hypotheses will be tested in the Exploratory Data Analysis section."))

# Uniqueness interpretation + Target title (after df.columns)
after(10,
    md("> **Interpretation:** Both datasets contain exactly 100,000 unique customers. A clean 1:1 join is expected without duplicates."),
    md("### Target Variable Distribution"))

# EDA Section header
ins(12,
    md("## Exploratory Data Analysis\n\n### Churn Analysis by Feature\n\nComparing key metrics between customers who stayed (churn = 0) and those who left (churn = 1)."))

# Tenure Distribution title
ins(12, md("#### Tenure Distribution (months)"))

# Interpretation after months.describe
after(12,
    md("> **Interpretation:** Customers have between 6 and 61 months of tenure with a median of 16 months and a mean of 18.8 months."),
    md("#### Customer Service Calls"))

# Custcare interpretation + Tenure by Churn + code (after custcare_Mean describe, idx 14)
after(14,
    md("> **Interpretation:** Contrary to the initial hypothesis, non-churners actually make *more* customer service calls on average (1.98 vs 1.60). This suggests that engaged customers who seek support are more likely to be retained. The higher max value (675) among churners indicates some extreme cases."),
    md("#### Tenure by Churn"),
    code("record_data.groupby(\"churn\")[\"months\"].mean()"))

# After months mean (idx 15): interpretation + mou_Mean title
after(15,
    md("> **Interpretation:** Average tenure is nearly identical between churners (19.0 months) and non-churners (18.6 months). Tenure alone is not a strong churn differentiator, contradicting the initial hypothesis."),
    md("#### Average Minutes of Use (mou_Mean)"))

# After mou_Mean describe (idx 16): interpretation + change_mou title
after(16,
    md("> **Interpretation:** Customers with lower usage churn more (mean 483 vs 543 minutes). The lower median (330 vs 381) confirms this pattern. Low engagement is a clear churn indicator."),
    md("#### Usage Trend (change_mou)"))

# After change_mou describe (idx 18): interpretation + rev_Mean title
after(18,
    md("> **Interpretation:** Churners show a steeper decline in usage (-22.8 vs -5.3 mean change). This is a leading indicator \u2014 customers who are about to churn reduce their usage first."),
    md("#### Revenue (rev_Mean)"))

# After rev_Mean describe (idx 19): interpretation + Income title
after(19,
    md("> **Interpretation:** Revenue differences between churners and non-churners are minimal (means of $58.21 vs $59.22). Revenue alone is not a reliable churn predictor."),
    md("#### Income Level"))

# After income describe (idx 21): interpretation + change_rev title
after(21,
    md("> **Interpretation:** Income levels are nearly identical between the two groups (means of 5.77 vs 5.79). Income alone does not differentiate churn behavior."),
    md("#### Change in Revenue (change_rev)"))

# After change_rev describe (idx 22): interpretation only
after(22,
    md("> **Interpretation:** Revenue changes are also similar between groups. This is consistent with the finding that usage decline, not revenue decline, is the primary leading indicator."))

# After ovrrev_Mean describe (idx 27): interpretation only
after(27,
    md("> **Interpretation:** Churners pay slightly higher overage charges ($14.29 vs $12.84). While the difference is modest, \u201cbill shock\u201d from unexpected overage fees may contribute to churn decisions."))

# Key Findings before eqpdays (idx 23)
ins(23,
    md("## Key Findings\n\n### Equipment Age (eqpdays)\n\nChurners have significantly older equipment on average."))
after(23,
    md("> **Interpretation:** Churners have equipment that is ~58 days older on average (421 vs 363 days median). Equipment age is the single strongest predictor of churn, suggesting upgrade cycles play a key role in retention."))

# Handset Price title + hnd_price interpretation + Merged title
# Must come AFTER eqpdays-related insertions at same anchor 24
ins(24, md("#### Handset Price (hnd_price)"))
after(24,
    md("> **Interpretation:** Churners use cheaper handsets on average ($95.54 vs $108.13). The median difference ($99.99 vs $129.99) confirms this. Handset price serves as a proxy for customer value and engagement."),
    md("#### Merged Dataset"))

# Visual Analysis before bar chart (idx 35)
ins(35, md("### Visual Analysis\n\n#### Target Class Balance"))
after(35, md("#### Usage Distribution by Churn (mou_Mean)"))
after(36, md("#### Usage Change Distribution by Churn (change_mou)"))
after(37,
    md("**Visual Summary:** The boxplots confirm the groupby analysis:\n- Churners (1) have lower median usage and a wider distribution\n- Churners show a more negative usage change, reinforcing the leading indicator finding"))

# Correlation before corr sort (idx 30)
ins(30,
    md("### Feature Correlation with Churn\n\nPearson correlation coefficients between all numeric features and the churn target. Positive values indicate higher churn risk as the feature increases."))
after(30,
    md("> **Correlation Interpretation**\n\n- `eqpdays` (0.113) and `hnd_price` (|0.103|) are the two strongest individual correlates of churn.\n- Older equipment moderately increases churn risk; cheaper handsets also correlate with higher churn.\n- Most features exhibit very weak correlations (|r| < 0.07), suggesting churn is driven by complex interactions rather than single variables.\n- `months` (tenure) has nearly zero correlation (0.021), refuting the initial hypothesis that newer customers churn more."))

# Feature Selection before features list (idx 38)
ins(38,
    md("## Feature Selection\n\nSix features are selected based on the EDA findings:\n\n| Feature | Rationale |\n|---------|----------|\n| `mou_Mean` | Lower usage correlates with churn |\n| `change_mou` | Usage decline is a leading indicator |\n| `eqpdays` | Older equipment \u2192 higher churn risk |\n| `hnd_price` | Cheaper handsets \u2192 higher churn risk |\n| `ovrrev_Mean` | Overage charges may signal bill shock |\n| `months` | Tenure may affect churn behavior |\n\nMissing values are handled via listwise deletion (`.dropna()`), which retains 98,269 of the original 100,000 rows."))

# Model Building before train_test_split (idx 40)
ins(40,
    md("## Model Building\n\n### Train-Test Split\n\nA stratified 80/20 split preserves the class balance in both training and test sets. This ensures evaluation metrics are not biased by disproportionate class representation."))

# LR before LR fit (idx 42)
ins(42,
    md("### Model 1: Logistic Regression\n\nLogistic Regression serves as a simple, interpretable baseline. It models the log-odds of churn as a linear combination of the six features."))

# LR Evaluation header before LR predict (idx 43)
ins(43, md("### Logistic Regression Evaluation"))

# After LR metrics (idx 44): interpretation + ROC-AUC + code
after(44,
    md("#### Logistic Regression Interpretation\n\nThe baseline Logistic Regression achieves 55.96% accuracy with an F1 score of 0.534. The modest performance indicates that the relationship between the selected features and churn is not strictly linear. The model struggles particularly with recall (0.511), meaning it fails to identify nearly half of actual churners."),
    md("### ROC-AUC Score"),
    code("# ROC-AUC for both models\nfrom sklearn.metrics import roc_auc_score\n\nlr_auc = roc_auc_score(y_test, lr.predict_proba(X_test)[:, 1])\nrf_auc = roc_auc_score(y_test, rf.predict_proba(X_test)[:, 1])\n\nprint(f\"Logistic Regression ROC-AUC: {lr_auc:.4f}\")\nprint(f\"Random Forest ROC-AUC:      {rf_auc:.4f}\")"))

# RF before RF fit (idx 45)
ins(45,
    md("### Model 2: Random Forest\n\nRandom Forest is an ensemble method that captures non-linear relationships and feature interactions. It typically outperforms logistic regression on complex tabular data."))

# RF Evaluation header before RF metrics (idx 47)
ins(47, md("### Random Forest Evaluation"))

# After RF bar plot (idx 49): Feature importance + Model Comparison + Conclusion
after(49,
    md("#### Feature Importance Interpretation\n\nThe Random Forest feature importance reveals three tiers of predictive power:\n\n- **Tier 1 (Strong):** `mou_Mean` (0.235), `change_mou` (0.230), and `eqpdays` (0.225) together account for ~69% of the model\u2019s predictive power. This aligns with the EDA finding that low usage, declining usage trends, and older equipment are the three dominant churn signals.\n- **Tier 2 (Moderate):** `ovrrev_Mean` (0.136) and `months` (0.115) provide secondary signal \u2014 overage charges and tenure length contribute meaningfully but to a lesser degree.\n- **Tier 3 (Weak):** `hnd_price` (0.060) contributes the least in the Random Forest, despite showing moderate correlation in univariate analysis. This suggests its effect is partially captured by other features (e.g., `eqpdays`)."),
    md("### Model Comparison"),
    code("# Model Comparison Table\nimport pandas as pd\n\ncomparison = pd.DataFrame({\n    \"Metric\": [\"Accuracy\", \"Precision\", \"Recall\", \"F1 Score\", \"ROC-AUC\"],\n    \"Logistic Regression\": [\n        0.5596, 0.5598, 0.5110, 0.5343,\n        roc_auc_score(y_test, lr.predict_proba(X_test)[:, 1])\n    ],\n    \"Random Forest\": [\n        0.5867, 0.5829, 0.5762, 0.5795,\n        roc_auc_score(y_test, rf.predict_proba(X_test)[:, 1])\n    ]\n})\n\ncomparison[\"Improvement\"] = comparison[\"Random Forest\"] - comparison[\"Logistic Regression\"]\ncomparison"),
    md("#### Model Comparison Interpretation\n\nThe Random Forest classifier outperforms Logistic Regression across all metrics:\n\n- **Accuracy improves by ~2.7 percentage points** (56.0% \u2192 58.7%)\n- **Recall sees the largest gain** (+6.5 pp), indicating the Random Forest is substantially better at identifying actual churners\n- **F1 Score improves by ~4.5 pp**, confirming better overall balance between precision and recall\n- The improvement is modest overall, suggesting that even with non-linear modeling, the available features provide limited separation between churners and non-churners\n\nBoth models achieve ROC-AUC scores in the 0.58\u20130.60 range, confirming that additional feature engineering or data sources would be needed for production-grade performance."),
    md("## Conclusion\n\n### Summary of Findings\n\n1. **Equipment age (eqpdays) is the strongest churn indicator.** Churners have significantly older devices (421 vs 363 days on average). This feature also has the highest correlation with churn (0.113).\n2. **Lower handset prices correlate with higher churn.** Customers with cheaper phones (avg $95.54 vs $108.13) are more likely to leave.\n3. **Declining usage is a leading indicator.** Churners show a steep drop in monthly minutes of use (mean change of -22.76 vs -5.34 for stayers).\n4. **Lower engagement signals risk.** Customers with lower average minutes of use (483 vs 543) and lower total revenue churn more frequently.\n5. **Overage charges contribute to churn.** Churners pay slightly higher overage fees ($14.29 vs $12.84), suggesting bill shock as a potential driver.\n\n### Business Recommendations\n\n1. **Proactive equipment upgrade offers:** Target customers whose equipment age exceeds 2 years (730 days) with discounted upgrade promotions.\n2. **Usage decline monitoring:** Set up automated alerts when a customer\u2019s `change_mou` drops below -50 and trigger a retention outreach.\n3. **Plan optimization for overage:** Reach out to customers with monthly overage charges above $15 to right-size their plans.\n4. **Low-engagement re-engagement:** Design targeted campaigns for customers in the bottom quartile of usage to increase stickiness.\n5. **High-value handset subsidies:** Consider subsidizing higher-end handsets for high-value customers at risk.\n\n### Limitations\n\n- Only 6 features were used; many demographic features were excluded due to significant missing data.\n- Hyperparameter tuning was not performed on the Random Forest model.\n- The near-50% churn rate is unusually high for telecom and may reflect an artificial sample rather than real-world conditions.\n- The modest ROC-AUC scores suggest raw features alone have limited predictive power; feature engineering (e.g., ratio features, behavioral aggregates) could improve performance."))

# ============== BUILD FINAL LIST ==============
result = []
for i in range(len(cells)):
    # Insert cells anchored before this index (even if the anchor itself is removed)
    if i in BEFORE:
        result.extend(BEFORE[i])
    if i in remove:
        continue  # skip removed cells
    result.append(cells[i])

# Handle end sentinel
if 999 in BEFORE:
    result.extend(BEFORE[999])

nb.cells = result

with open(NB_PATH, "w", encoding="utf-8") as f:
    nbf.write(nb, f)

total = len(result)
code_c = sum(1 for c in result if c.cell_type == 'code')
md_c = sum(1 for c in result if c.cell_type == 'markdown')
print(f"Final: {total} cells ({code_c} code, {md_c} markdown)")

for i, c in enumerate(result):
    src = "".join(c.source)[:90].replace("\n", " | ")
    print(f"{i:3d} [{c.cell_type:4}] | {src}")
