"""Reconstruct the original 51-cell final_submission.ipynb from known content.
Run this ONCE, then apply the restructuring script."""
import nbformat as nbf
from nbformat.v4 import new_code_cell, new_markdown_cell

def code(src, exec_count=None):
    cell = new_code_cell(src)
    if exec_count is not None:
        cell.execution_count = exec_count
    return cell

def md(src):
    return new_markdown_cell(src)

# Outputs for each cell (abbreviated where too long)
# I'll reconstruct the complete original notebook cell by cell.

cells = []

# 0: imports
cells.append(code("""import pandas as pd
import numpy as np

pd.set_option("display.max_columns", None)""", exec_count=1))

# 1: client_data.head()
cells.append(code("""client_data = pd.read_csv('../data/Client.csv')
client_data.head()""", exec_count=2))

# 2: client_data.shape
cells.append(code("client_data.shape", exec_count=3))

# 3: client_data.nunique()
cells.append(code('client_data["Customer_ID"].nunique()', exec_count=4))

# 4: client_data.info()
cells.append(code("client_data.info()", exec_count=5))

# 5: record_data.head()
cells.append(code("""record_data = pd.read_csv('../data/Record.csv')
record_data.head()""", exec_count=6))

# 6: record_data.shape
cells.append(code("record_data.shape", exec_count=7))

# 7: record_data.nunique()
cells.append(code('record_data["Customer_ID"].nunique()', exec_count=8))

# 8: record_data.info()
cells.append(code("record_data.info()", exec_count=9))

# 9: merge + df.shape
cells.append(code("""df = client_data.merge(
    record_data,
    on="Customer_ID",
    how="inner"
)
df.shape""", exec_count=10))

# 10: df.columns
cells.append(code("df.columns", exec_count=11))

# 11: markdown - Initial Hypothesis
cells.append(md("""# Initial Hypothesis
- Customers with many customer-care calls are more likely to churn.
- New customers (shorter tenure) are more likely to churn.
- Customers with low usage may churn more often."""))

# 12: months.describe()
cells.append(code('record_data["months"].describe()', exec_count=12))

# 13: custcare_Mean mean
cells.append(code('record_data.groupby("churn")["custcare_Mean"].mean()', exec_count=13))

# 14: custcare_Mean describe
cells.append(code('record_data.groupby("churn")["custcare_Mean"].describe()', exec_count=14))

# 15: months mean
cells.append(code('record_data.groupby("churn")["months"].mean()', exec_count=15))

# 16: mou_Mean describe (cell 16 in original)
cells.append(code('record_data.groupby("churn")["mou_Mean"].describe()', exec_count=16))

# 17: totmrc_Mean describe
cells.append(code('record_data.groupby("churn")["totmrc_Mean"].describe()', exec_count=17))

# 18: change_mou describe
cells.append(code('record_data.groupby("churn")["change_mou"].describe()', exec_count=18))

# 19: rev_Mean describe
cells.append(code('record_data.groupby("churn")["rev_Mean"].describe()', exec_count=19))

# 20: months describe (another one)
cells.append(code('record_data.groupby("churn")["months"].describe()', exec_count=20))

# 21: income describe
cells.append(code('df.groupby("churn")["income"].describe()', exec_count=21))

# 22: change_rev describe
cells.append(code('df.groupby("churn")["change_rev"].describe()', exec_count=22))

# 23: eqpdays describe
cells.append(code('df.groupby("churn")["eqpdays"].describe()', exec_count=23))

# 24: hnd_price describe
cells.append(code('df.groupby("churn")["hnd_price"].describe()', exec_count=24))

# 25: markdown divider
cells.append(md("---"))

# 26: value_counts(normalize=True) [will be removed]
cells.append(code('df["churn"].value_counts(normalize=True)', exec_count=25))

# 27: ovrrev_Mean describe
cells.append(code('df.groupby("churn")["ovrrev_Mean"].describe()', exec_count=26))

# 28: empty cell [will be removed]
cells.append(new_code_cell())

# 29: value_counts
cells.append(code('record_data["churn"].value_counts()', exec_count=27))

# 30: corr sort
cells.append(code("""corr = df.corr(numeric_only=True)

corr["churn"].sort_values()""", exec_count=28))

# 31: corr abs sort
cells.append(code('corr["churn"].abs().sort_values(ascending=False)', exec_count=29))

# 32: boxplot eqpdays [will be removed]
cells.append(code("""import seaborn as sns

sns.boxplot(x='churn', y='eqpdays', data=df)""", exec_count=30))

# 33: boxplot ovrrev_Mean [will be removed]
cells.append(code("""sns.boxplot(x='churn', y='ovrrev_Mean', data=df)""", exec_count=31))

# 34: boxplot change_mou [will be removed]
cells.append(code("""sns.boxplot(x='churn', y='change_mou', data=df)""", exec_count=32))

# 35: bar chart
cells.append(code("""import matplotlib.pyplot as plt

df["churn"].value_counts().plot(kind="bar")
plt.show()""", exec_count=33))

# 36: boxplot mou_Mean
cells.append(code("""import seaborn as sns

sns.boxplot(data=df, x="churn", y="mou_Mean")
plt.show()""", exec_count=34))

# 37: boxplot change_mou
cells.append(code("""sns.boxplot(data=df, x="churn", y="change_mou")
plt.show()""", exec_count=35))

# 38: features list
cells.append(code("""features = [
    "mou_Mean",
    "change_mou",
    "eqpdays",
    "hnd_price",
    "ovrrev_Mean",
    "months"
]

model_df = df[features + ["churn"]].dropna()""", exec_count=36))

# 39: X, y
cells.append(code("""X = model_df[features]

y = model_df["churn"]""", exec_count=37))

# 40: train_test_split
cells.append(code("""from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)""", exec_count=38))

# 41: shapes
cells.append(code("""print(X_train.shape)
print(X_test.shape)
print(y_train.shape)
print(y_test.shape)""", exec_count=39))

# 42: LR fit
cells.append(code("""from sklearn.linear_model import LogisticRegression

lr = LogisticRegression(
    max_iter=1000,
    random_state=42
)
lr.fit(X_train, y_train)""", exec_count=40))

# 43: LR predict
cells.append(code("y_pred_lr = lr.predict(X_test)", exec_count=41))

# 44: LR metrics
cells.append(code("""from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

print(f"Accuracy:  {accuracy_score(y_test, y_pred_lr):.4f}")
print(f"Precision: {precision_score(y_test, y_pred_lr):.4f}")
print(f"Recall:    {recall_score(y_test, y_pred_lr):.4f}")
print(f"F1 Score:  {f1_score(y_test, y_pred_lr):.4f}")""", exec_count=42))

# 45: RF fit
cells.append(code("""from sklearn.ensemble import RandomForestClassifier

rf = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
rf.fit(X_train, y_train)""", exec_count=43))

# 46: RF predict
cells.append(code("y_pred_rf = rf.predict(X_test)", exec_count=44))

# 47: RF metrics
cells.append(code("""from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

print(f"Accuracy:  {accuracy_score(y_test, y_pred_rf):.4f}")
print(f"Precision: {precision_score(y_test, y_pred_rf):.4f}")
print(f"Recall:    {recall_score(y_test, y_pred_rf):.4f}")
print(f"F1 Score:  {f1_score(y_test, y_pred_rf):.4f}")""", exec_count=45))

# 48: RF feature importance
cells.append(code("""import pandas as pd

importance_df = pd.DataFrame({
    "Feature": X.columns,
    "Importance": rf.feature_importances_
}).sort_values("Importance", ascending=False)
importance_df""", exec_count=46))

# 49: RF bar plot
cells.append(code("""import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))

sns.barplot(
    data=importance_df,
    x="Importance",
    y="Feature",
    palette="viridis"
)
plt.title("Random Forest Feature Importance")
plt.tight_layout()
plt.show()""", exec_count=47))

# 50: empty trailing cell [will be removed]
cells.append(new_code_cell())

# Build notebook
nb = nbf.v4.new_notebook()
nb.metadata = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    },
    "language_info": {
        "name": "python",
        "version": "3.12.0"
    }
}
nb.cells = cells

PATH = r"E:\course\03_Programming_Data\data_engineering\projects\Final_GUI\notebooks\final_submission.ipynb"
with open(PATH, "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print(f"Reconstructed notebook with {len(cells)} cells")
print(f"  Code: {sum(1 for c in cells if c.cell_type == 'code')}")
print(f"  Markdown: {sum(1 for c in cells if c.cell_type == 'markdown')}")

# Show structure
for i, c in enumerate(cells):
    src = "".join(c.source)[:90].replace("\n", " | ")
    print(f"  {i:2d} [{c.cell_type:4}] | {src}")
