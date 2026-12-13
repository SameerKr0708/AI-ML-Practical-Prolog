"""
Exp 21 : Simple Naive Bayes classifier for a small dataset (from scratch)

P(class | features)  is proportional to  P(class) * product of P(feature_i | class)
Laplace (add-one) smoothing avoids zero probabilities.

Dataset : classic "Play Tennis" (14 days)
Run     : python exp21_naive_bayes_classifier.py
"""
from collections import Counter, defaultdict

FEATURES = ["Outlook", "Temperature", "Humidity", "Wind"]

DATA = [
    # Outlook,   Temp,   Humidity, Wind,    Play
    ("Sunny",    "Hot",  "High",   "Weak",   "No"),
    ("Sunny",    "Hot",  "High",   "Strong", "No"),
    ("Overcast", "Hot",  "High",   "Weak",   "Yes"),
    ("Rain",     "Mild", "High",   "Weak",   "Yes"),
    ("Rain",     "Cool", "Normal", "Weak",   "Yes"),
    ("Rain",     "Cool", "Normal", "Strong", "No"),
    ("Overcast", "Cool", "Normal", "Strong", "Yes"),
    ("Sunny",    "Mild", "High",   "Weak",   "No"),
    ("Sunny",    "Cool", "Normal", "Weak",   "Yes"),
    ("Rain",     "Mild", "Normal", "Weak",   "Yes"),
    ("Sunny",    "Mild", "Normal", "Strong", "Yes"),
    ("Overcast", "Mild", "High",   "Strong", "Yes"),
    ("Overcast", "Hot",  "Normal", "Weak",   "Yes"),
    ("Rain",     "Mild", "High",   "Strong", "No"),
]


class NaiveBayes:
    def fit(self, rows):
        self.class_counts = Counter(r[-1] for r in rows)
        self.total = len(rows)
        self.counts = defaultdict(Counter)          # (feature_index, class) -> value counts
        self.values = defaultdict(set)              # feature_index -> possible values
        for r in rows:
            for i, v in enumerate(r[:-1]):
                self.counts[(i, r[-1])][v] += 1
                self.values[i].add(v)
        return self

    def likelihood(self, i, value, cls):
        c = self.counts[(i, cls)]
        return (c[value] + 1) / (sum(c.values()) + len(self.values[i]))   # Laplace

    def predict_proba(self, sample):
        scores = {}
        for cls, n in self.class_counts.items():
            p = n / self.total                       # prior
            for i, v in enumerate(sample):
                p *= self.likelihood(i, v, cls)
            scores[cls] = p
        norm = sum(scores.values())
        return {c: s / norm for c, s in scores.items()}

    def predict(self, sample):
        proba = self.predict_proba(sample)
        return max(proba, key=proba.get), proba


model = NaiveBayes().fit(DATA)

print("Priors:")
for cls, n in model.class_counts.items():
    print(f"  P(Play={cls}) = {n}/{model.total} = {n / model.total:.3f}")

tests = [
    ("Sunny", "Cool", "High", "Strong"),
    ("Overcast", "Mild", "Normal", "Weak"),
    ("Rain", "Hot", "High", "Strong"),
]
print("\nPredictions:")
for t in tests:
    label, proba = model.predict(t)
    desc = ", ".join(f"{f}={v}" for f, v in zip(FEATURES, t))
    print(f"  {desc}")
    print(f"     P(Yes) = {proba['Yes']:.3f}   P(No) = {proba['No']:.3f}   ->  Play = {label}")

correct = sum(model.predict(r[:-1])[0] == r[-1] for r in DATA)
print(f"\nAccuracy on the training data: {correct}/{len(DATA)} = {correct / len(DATA):.2%}")
