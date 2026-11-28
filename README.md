# 📉 Telecommunications Customer Churn Prediction & Business Proposal

An end-to-end data science consultancy project analyzing customer attrition for a telecommunications provider ("Company A"). The project moves beyond raw machine learning metrics to deliver actionable business insights, financial impact analyses, and customer retention strategies.

---

## 🎯 Executive Summary & Problem Statement

Customer churn represents a major recurring revenue loss in telecommunications. Acquiring a new subscriber is substantially more expensive than retaining an existing one. This project acts as a strategic business consultancy case study:
1. Conduct extensive Exploratory Data Analysis (EDA) on customer usage, service tenure, bill amounts, and customer service contacts.
2. Train, evaluate, and interpret predictive classification models (Logistic Regression & Random Forest).
3. Identify top drivers of attrition (e.g., changes in Minutes of Use (MOU), unexpected overage charges, and recurring support complaints).
4. Formulate executive-level recommendations and retention interventions supported by analytical findings.

---

## 🏗️ Methodology & Analytical Flow

```mermaid
flowchart TD
    A["Raw Customer Records & Usage Logs<br/>(Client.csv / Record.csv)"] --> B["Data Cleaning & Preprocessing<br/>(Null Imputation, Encoding)"]
    B --> C["Exploratory Data Analysis<br/>(MOU Change, Overages, Tenure)"]
    C --> D["Feature Engineering & Scaling<br/>(StandardScaler)"]
    D --> E["Model Training & Cross-Validation<br/>(Logistic Regression vs. Random Forest)"]
    E --> F["Evaluation & Diagnostic Metrics<br/>(ROC-AUC, Precision, Recall, F1)"]
    F --> G["Consultancy Business Proposal<br/>(Customer Churn Prediction Analysis.pptx)"]
```

---

## 📊 Empirical Modeling Results

Models were evaluated on a dedicated held-out test split (20% test size).

| Model | Accuracy | Precision | Recall | F1 Score | Evaluation Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Baseline Logistic Regression** | 55.96% | 0.5598 | 0.5110 | 0.5340 | Modest performance indicates non-linear relationship between usage patterns and attrition. |
| **Random Forest Classifier** | **58.69%** | **0.5843** | **0.5691** | **0.5766** | Outperformed baseline across all dimensions with superior capture of interaction effects. |

### Top Churn Indicators Identified
- **Usage Drop (Change in MOU)**: A marked drop in monthly calling minutes is the single strongest precursor to churn.
- **Overage Surcharges ("Bill Shock")**: Churning subscribers paid higher average monthly overage charges (\$14.29 vs \$12.84), indicating customer dissatisfaction with plan limits.
- **Support Escalations**: Subscribers calling customer care $\ge 3$ times in a 90-day window exhibited doubled attrition probability.

---

## 💼 Strategic Business Recommendations

Based on empirical data, the following interventions were presented in the executive briefing deck:
1. **Automated Usage Drop Triggers**: Implement automated notifications offering plan upgrades or data roll-over whenever a user's MOU drops by $\ge 25\%$ over 60 days.
2. **Transparent Overages & Cap Protections**: Introduce bill safety alerts to mitigate unexpected fees.
3. **High-Touch Support Resolution**: Escalate tickets from accounts showing multiple recent support inquiries directly to dedicated tier-2 retention specialists.

---

## 🛠️ Tech Stack

| Domain | Technology | Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.10+ | Data processing and machine learning |
| **Data Manipulation** | Pandas, NumPy | Data wrangling, aggregation, cleaning |
| **Machine Learning** | Scikit-Learn | LogisticRegression, RandomForestClassifier, StandardScaler, Metrics |
| **Data Visualization** | Matplotlib, Seaborn | Exploratory visualizations and metric plots |
| **Executive Presentation** | PowerPoint (.pptx), PDF | 15-slide business consultancy proposal |
| **CI & Validation** | GitHub Actions | Notebook JSON verification and script syntax checks |

---

## 📁 Repository Structure

```text
Telecom_Customer_Churn_Analysis/
├── .github/
│   └── workflows/ci.yml                     # Continuous integration workflow
├── notebooks/
│   ├── final_submission.ipynb               # Full end-to-end EDA, preprocessing, and modeling
│   ├── final_submission_base.ipynb          # Baseline exploratory notebook
│   └── final_submission copy.ipynb          # Development snapshot
├── docs/                                    # Dataset overview, dictionaries, and tutorials
├── scripts/                                 # Data preprocessing and notebook restructuring tools
├── Customer Churn Prediction Analysis.pptx  # Executive business proposal presentation (15 slides)
├── Customer Churn Prediction Analysis.pdf   # Exported executive slide deck
├── change_mou.png                           # Visualization: Usage change vs churn
├── Median Usage Change by Churn Status.png  # Usage metric distributions
├── requirements.txt                         # Python dependencies
├── .gitignore                               # Clean exclusions for venvs & large CSVs
├── LICENSE                                  # MIT License
└── README.md                                # Project documentation
```

---

## 🚀 Getting Started

### 1. Installation
```bash
# Clone the repository and navigate to the directory
cd Telecom_Customer_Churn_Analysis

# Create and activate a virtual environment
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux / macOS:
source venv/bin/activate

# Install required dependencies
pip install -r requirements.txt
```

### 2. Running the Analysis Notebook
Launch Jupyter Lab or Notebook:
```bash
jupyter lab notebooks/final_submission.ipynb
```

---

## 🧪 Testing & Quality Assurance

Run the automated validation check:
```bash
# Syntax check on helper scripts
python -m compileall scripts/

# Verify notebook integrity
python -c "import json; json.load(open('notebooks/final_submission.ipynb', encoding='utf-8')); print('Notebook is valid JSON.')"
```

---

## ⚠️ Limitations & Known Issues

- **Data Imbalance & Feature Scope**: The dataset exhibits noisy usage logs with missing demographic signals; non-linear models achieve modest accuracy (~58.7%), indicating that external market factors (competitor promotions) drive attrition alongside usage patterns.
- **Proprietary Course Dataset**: Raw input CSVs (`Client.csv`, `Record.csv`) are excluded from Git to comply with institutional academic policies.

---

## 🔮 Future Improvements

- [ ] Evaluate gradient-boosted decision trees (XGBoost, LightGBM, CatBoost) with hyperparameter tuning.
- [ ] Apply SMOTE (Synthetic Minority Over-sampling Technique) to address class imbalance.
- [ ] Compute SHAP (SHapley Additive exPlanations) values to provide granular individual churn risk explanations.

---

## 📄 Intellectual Property & Coursework Notice

This repository contains educational coursework developed as part of an applied data consulting curriculum:
- **Analysis, Notebooks & Presentation**: © 2026 Ziad Amr. All rights reserved.
- **Assignment Context & Datasets**: Problem statements, assignment guidelines, and original company data records are proprietary to the educational institution and "Company A".
- **No Open-Source License Granted**: Materials are presented solely for portfolio review and personal demonstration.
