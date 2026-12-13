"""
Exp 24 : Data labeling and categorization on the Iris dataset
A small sample of the Iris dataset is embedded (5 flowers per species), so the
program needs no extra libraries. The "unlabeled" data is labeled with simple
rules, compared with the true labels, grouped into categories and saved as CSV.

Run :  python exp24_iris_data_labeling.py
"""
import csv
from collections import Counter, defaultdict

# sepal_length, sepal_width, petal_length, petal_width, true_species
IRIS = [
    (5.1, 3.5, 1.4, 0.2, "setosa"), (4.9, 3.0, 1.4, 0.2, "setosa"),
    (4.7, 3.2, 1.3, 0.2, "setosa"), (4.6, 3.1, 1.5, 0.2, "setosa"),
    (5.0, 3.6, 1.4, 0.2, "setosa"),
    (7.0, 3.2, 4.7, 1.4, "versicolor"), (6.4, 3.2, 4.5, 1.5, "versicolor"),
    (6.9, 3.1, 4.9, 1.5, "versicolor"), (5.5, 2.3, 4.0, 1.3, "versicolor"),
    (6.5, 2.8, 4.6, 1.5, "versicolor"),
    (6.3, 3.3, 6.0, 2.5, "virginica"), (5.8, 2.7, 5.1, 1.9, "virginica"),
    (7.1, 3.0, 5.9, 2.1, "virginica"), (6.3, 2.9, 5.6, 1.8, "virginica"),
    (6.5, 3.0, 5.8, 2.2, "virginica"),
]


# ---------- Step 1: label each flower with simple rules ----------
def label_species(petal_length, petal_width):
    if petal_length < 2.5:
        return "setosa"
    if petal_width < 1.8 and petal_length < 5.0:
        return "versicolor"
    return "virginica"


# ---------- Step 2: categorize by size ----------
def size_category(petal_length):
    if petal_length < 2.0:
        return "small"
    if petal_length < 5.0:
        return "medium"
    return "large"


labeled = []
for sl, sw, pl, pw, true in IRIS:
    labeled.append({
        "sepal_length": sl, "sepal_width": sw, "petal_length": pl, "petal_width": pw,
        "true_label": true,
        "assigned_label": label_species(pl, pw),
        "size_category": size_category(pl),
    })

print(f"{'#':>2} {'SL':>4} {'SW':>4} {'PL':>4} {'PW':>4} | {'True label':<11} {'Assigned':<11} {'Size':<7} OK?")
for i, r in enumerate(labeled, 1):
    ok = "yes" if r["true_label"] == r["assigned_label"] else "NO"
    print(f"{i:>2} {r['sepal_length']:>4} {r['sepal_width']:>4} {r['petal_length']:>4} {r['petal_width']:>4} | "
          f"{r['true_label']:<11} {r['assigned_label']:<11} {r['size_category']:<7} {ok}")

# ---------- Step 3: evaluate the labeling ----------
correct = sum(r["true_label"] == r["assigned_label"] for r in labeled)
print(f"\nLabeling accuracy: {correct}/{len(labeled)} = {correct / len(labeled):.0%}")

print("\nCount per assigned label  :", dict(Counter(r["assigned_label"] for r in labeled)))
print("Count per size category   :", dict(Counter(r["size_category"] for r in labeled)))

print("\nAverage measurements per assigned label")
groups = defaultdict(list)
for r in labeled:
    groups[r["assigned_label"]].append(r)
for lab, rows in groups.items():
    avg = lambda k: sum(x[k] for x in rows) / len(rows)
    print(f"  {lab:<11} petal length = {avg('petal_length'):.2f}  petal width = {avg('petal_width'):.2f}")

# ---------- Step 4: save labeled data ----------
with open("iris_labeled.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(labeled[0].keys()))
    writer.writeheader()
    writer.writerows(labeled)
print("\nSaved labeled dataset to iris_labeled.csv")
