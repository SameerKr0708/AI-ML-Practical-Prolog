"""
Exp 20 : Uncertain reasoning with confidence values (MYCIN-style certainty factors)

Certainty factor (CF) ranges from -1 (certainly false) to +1 (certainly true).
 * CF of a conclusion  = CF(rule) * max(0, CF(premises))
   (AND of premises -> take the minimum CF, OR -> maximum)
 * Two rules supporting the same conclusion are combined:
       CF1, CF2 > 0 :  CF = CF1 + CF2 * (1 - CF1)
       CF1, CF2 < 0 :  CF = CF1 + CF2 * (1 + CF1)
       mixed signs  :  CF = (CF1 + CF2) / (1 - min(|CF1|, |CF2|))

Run :  python exp20_confidence_factors.py
"""

# ---------- Evidence with confidence values ----------
evidence = {
    "fever": 0.9,
    "cough": 0.7,
    "body_ache": 0.6,
    "sore_throat": 0.4,
    "rash": -0.8,            # negative: rash is probably NOT present
}

# ---------- Rules: (name, [premises], conclusion, CF of rule) ----------
rules = [
    ("R1", ["fever", "cough"],        "flu",          0.8),
    ("R2", ["body_ache"],             "flu",          0.5),
    ("R3", ["sore_throat", "cough"],  "common_cold",  0.6),
    ("R4", ["fever", "rash"],         "measles",      0.7),
]


def combine(cf1, cf2):
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    if cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))


def infer(evidence, rules):
    beliefs = {}
    for name, premises, conclusion, rule_cf in rules:
        premise_cf = min(evidence.get(p, 0.0) for p in premises)      # AND = min
        cf = rule_cf * max(0.0, premise_cf)
        print(f"  {name}: IF {' AND '.join(premises)} THEN {conclusion}"
              f"   premise CF = {premise_cf:+.2f}, rule CF = {rule_cf:.2f}  ->  {cf:+.3f}")
        if conclusion in beliefs:
            old = beliefs[conclusion]
            beliefs[conclusion] = combine(old, cf)
            print(f"      combine with earlier {old:.3f} -> {beliefs[conclusion]:.3f}")
        else:
            beliefs[conclusion] = cf
    return beliefs


def describe(cf):
    if cf >= 0.8:
        return "very likely"
    if cf >= 0.5:
        return "likely"
    if cf >= 0.2:
        return "possible"
    return "unlikely"


print("Evidence (confidence values):")
for k, v in evidence.items():
    print(f"  {k:<12}: {v:+.2f}")
print("\nApplying rules:")
result = infer(evidence, rules)

print("\nConclusions ranked by confidence:")
for disease, cf in sorted(result.items(), key=lambda x: -x[1]):
    print(f"  {disease:<12}: CF = {cf:.3f}  ({describe(cf)})")
