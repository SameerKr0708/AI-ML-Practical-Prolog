"""
Exp 23 : Bayesian reasoning program for Student Exam Performance Prediction
Evidence : attendance (%) and internal assessment marks (out of 50)
Outcome  : Pass / Fail   (Naive Bayes with Laplace smoothing)

Run :  python exp23_exam_performance_prediction.py
"""
from collections import Counter


def attendance_level(a):
    return "High" if a >= 75 else ("Medium" if a >= 60 else "Low")


def internal_level(m):
    return "Good" if m >= 35 else ("Average" if m >= 25 else "Poor")


# (attendance %, internal marks /50, result)
STUDENTS = [
    (92, 44, "Pass"), (85, 40, "Pass"), (78, 36, "Pass"), (88, 31, "Pass"), (95, 38, "Pass"),
    (81, 27, "Pass"), (70, 38, "Pass"), (76, 29, "Pass"), (90, 46, "Pass"), (65, 33, "Pass"),
    (55, 18, "Fail"), (62, 22, "Fail"), (48, 20, "Fail"), (72, 19, "Fail"), (58, 28, "Fail"),
    (40, 15, "Fail"), (66, 21, "Fail"), (80, 23, "Fail"), (52, 30, "Fail"), (74, 26, "Pass"),
]

rows = [(attendance_level(a), internal_level(m), r) for a, m, r in STUDENTS]
classes = Counter(r for _, _, r in rows)
n = len(rows)
ATT = ["High", "Medium", "Low"]
INT = ["Good", "Average", "Poor"]


def likelihood(index, value, cls, domain):
    count = sum(1 for r in rows if r[2] == cls and r[index] == value)
    return (count + 1) / (classes[cls] + len(domain))


def predict(attendance, internal_marks):
    att, internal = attendance_level(attendance), internal_level(internal_marks)
    scores = {c: classes[c] / n * likelihood(0, att, c, ATT) * likelihood(1, internal, c, INT)
              for c in classes}
    total = sum(scores.values())
    return att, internal, {c: s / total for c, s in scores.items()}


print(f"Training students : {n}   (Pass = {classes['Pass']}, Fail = {classes['Fail']})")
print(f"Prior  P(Pass) = {classes['Pass'] / n:.3f}   P(Fail) = {classes['Fail'] / n:.3f}\n")

print("Likelihood tables")
for c in classes:
    print(f"  Class = {c}")
    for lvl in ATT:
        print(f"    P(Attendance={lvl:<7}| {c}) = {likelihood(0, lvl, c, ATT):.3f}")
    for lvl in INT:
        print(f"    P(Internal={lvl:<8}| {c}) = {likelihood(1, lvl, c, INT):.3f}")

print("\nPredictions for new students")
print(f"  {'Attend%':>7} {'Internal':>8} | {'Att.level':<9} {'Int.level':<9} | {'P(Pass)':>7} {'P(Fail)':>7} | Prediction")
for att, mk in [(90, 42), (78, 30), (60, 24), (50, 18), (85, 20), (55, 40)]:
    a, i, p = predict(att, mk)
    print(f"  {att:>7} {mk:>8} | {a:<9} {i:<9} | {p['Pass']:>7.3f} {p['Fail']:>7.3f} | {max(p, key=p.get)}")

correct = sum(max(predict(a, m)[2], key=predict(a, m)[2].get) == r for a, m, r in STUDENTS)
print(f"\nAccuracy on the training data: {correct}/{n} = {correct / n:.0%}")
