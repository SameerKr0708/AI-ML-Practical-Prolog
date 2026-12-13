"""
Exp 18 : Bayesian reasoning for diagnostic decision-making
Bayes' theorem:   P(D | +) = P(+ | D) * P(D) / P(+)

Scenario: a disease affects 1% of people. A test has
  sensitivity  P(+ | D)  = 0.90   (true positive rate)
  specificity  P(- | ~D) = 0.95   (true negative rate)

Run :  python exp18_bayes_diagnostic.py
"""


def posterior(prior, sensitivity, specificity, positive=True):
    """Probability of disease after a test result."""
    if positive:
        like_d = sensitivity                 # P(+ | D)
        like_nd = 1 - specificity            # P(+ | ~D)  (false positive rate)
    else:
        like_d = 1 - sensitivity             # P(- | D)   (false negative rate)
        like_nd = specificity                # P(- | ~D)
    evidence = like_d * prior + like_nd * (1 - prior)      # total probability
    return like_d * prior / evidence


prior = 0.01
sens, spec = 0.90, 0.95

print("Given: prevalence = 1%, sensitivity = 90%, specificity = 95%\n")

p_pos = sens * prior + (1 - spec) * (1 - prior)
print(f"P(test positive)                 = {p_pos:.4f}")
print(f"P(disease | positive test)       = {posterior(prior, sens, spec, True):.4f}")
print(f"P(disease | negative test)       = {posterior(prior, sens, spec, False):.4f}")
print("-> Even after a positive test the chance of disease is only about "
      f"{posterior(prior, sens, spec, True)*100:.1f}% because the disease is rare.\n")

# ---------- Sequential updating: two positive tests in a row ----------
p1 = posterior(prior, sens, spec, True)
p2 = posterior(p1, sens, spec, True)
print("Sequential updating (independent repeat tests)")
print(f"  After 1st positive test : {p1:.4f}")
print(f"  After 2nd positive test : {p2:.4f}\n")

# ---------- Effect of prior (prevalence) on the posterior ----------
print("Effect of prevalence on P(disease | positive)")
print(f"  {'Prevalence':>12} | {'Posterior':>10}")
for pr in (0.001, 0.01, 0.05, 0.10, 0.30):
    print(f"  {pr:>12.3f} | {posterior(pr, sens, spec, True):>10.4f}")

# ---------- Decision rule ----------
THRESHOLD = 0.50
print("\nDecision rule: treat if posterior > 0.50")
for label, p in (("after 1 positive test", p1), ("after 2 positive tests", p2)):
    action = "START TREATMENT / further tests" if p > THRESHOLD else "MONITOR, repeat the test"
    print(f"  {label:<24}: {p:.4f} -> {action}")
