# Telecommunications Customer Churn Prediction & Business Proposal

An end-to-end data science consultancy project analyzing customer attrition for a telecommunications provider ("Company A"). The project moves beyond raw machine learning metrics to deliver actionable business insights, financial impact analyses, and customer retention strategies.

---

## 🎯 Executive Summary & Problem Statement

Customer churn represents a major recurring revenue loss in telecommunications. Acquiring a new subscriber is substantially more expensive than retaining an existing one. This project acts as a strategic business consultancy case study:
1. Conduct extensive Exploratory Data Analysis (EDA) on customer usage, service tenure, bill amounts, and customer service contacts.
2. Train, evaluate, and interpret predictive classification models (Logistic Regression & Random Forest).
3. Identify top drivers of attrition (e.g., changes in Minutes of Use (MOU), unexpected overage charges, and recurring support complaints).
4. Present strategic recommendations and retention interventions to executive stakeholders.

---

## 📊 Key Findings & Insights

- **Usage Decline as a Leading Indicator**: Customers whose Minutes of Use (MOU) dropped sharply over the preceding 3 months exhibited significantly higher churn rates.
- **Bill Shock**: Customers incurring unexpected overage charges demonstrated heightened sensitivity to attrition.
- **Customer Support Friction**: Repeated calls to customer care strongly correlate with near-term cancellation risk.

---

## 🛠️ Tech Stack & Methodology

- **Language**: Python 3.10+
- **Data Manipulation**: `pandas`, `numpy`
- **Visualization**: `matplotlib`, `seaborn`
- **Machine Learning**: `scikit-learn` (`LogisticRegression`, `RandomForestClassifier`, `StandardScaler`, `roc_auc_score`)
- **Documentation & Presentation**: Executive Slide Deck (`Customer Churn Prediction Analysis.pptx`), Technical Briefing (`Customer Churn Prediction Analysis.pdf`).

---

## 📁 Repository Structure

```text
Telecom_Customer_Churn_Analysis/
├── notebooks/
│   └── final_submission.ipynb               # Full end-to-end EDA, preprocessing, and modeling
├── docs/                                    # Dataset overview, dictionaries, and tutorials
├── scripts/                                 # Data preprocessing and notebook restructuring tools
├── Customer Churn Prediction Analysis.pptx  # Executive business proposal presentation (15 slides)
├── Customer Churn Prediction Analysis.pdf   # Exported executive slide deck
├── change_mou.png                           # Visualization: Usage change vs churn
├── Median Usage Change by Churn Status.png  # Usage metric distributions
├── requirements.txt                         # Python dependencies
├── .gitignore                               # Clean exclusions for venvs & large CSVs
└── README.md                                # Project documentation
```

---

## 🚀 Getting Started

### 1. Installation
```bash
# Clone the repository and navigate to the folder
cd Telecom_Customer_Churn_Analysis

# Create a virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### 2. Running the Analysis
Launch Jupyter Lab or Notebook:
```bash
jupyter lab notebooks/final_submission.ipynb
```

---

## 📄 License
MIT License.
