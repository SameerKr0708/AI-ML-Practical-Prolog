"""
Exp 17 (title) : Calculate prior, conditional and posterior probabilities
Example: does an e-mail containing the word "offer" belong to spam?

Run :  python exp17_prior_conditional_posterior.py
"""

# Each record is (is_spam, contains_offer). 100 sample e-mails.
records = (
    [(True, True)] * 24 + [(True, False)] * 6 +      # 30 spam
    [(False, True)] * 7 + [(False, False)] * 63      # 70 not spam
)

total = len(records)
spam = sum(1 for s, _ in records if s)
ham = total - spam
offer = sum(1 for _, o in records if o)
spam_and_offer = sum(1 for s, o in records if s and o)
ham_and_offer = sum(1 for s, o in records if (not s) and o)

# ---------- Prior probabilities ----------
p_spam = spam / total
p_ham = ham / total
p_offer = offer / total

# ---------- Conditional probabilities (likelihoods) ----------
p_offer_given_spam = spam_and_offer / spam
p_offer_given_ham = ham_and_offer / ham

# ---------- Posterior using Bayes' theorem ----------
p_spam_given_offer = (p_offer_given_spam * p_spam) / p_offer
p_ham_given_offer = (p_offer_given_ham * p_ham) / p_offer

print(f"Total e-mails                 : {total}")
print(f"Spam / Not spam               : {spam} / {ham}\n")

print("PRIOR probabilities")
print(f"  P(spam)                     = {p_spam:.4f}")
print(f"  P(not spam)                 = {p_ham:.4f}")
print(f"  P(offer)                    = {p_offer:.4f}\n")

print("CONDITIONAL probabilities (likelihood)")
print(f"  P(offer | spam)             = {p_offer_given_spam:.4f}")
print(f"  P(offer | not spam)         = {p_offer_given_ham:.4f}\n")

print("POSTERIOR probabilities (Bayes' theorem)")
print(f"  P(spam | offer)             = {p_spam_given_offer:.4f}")
print(f"  P(not spam | offer)         = {p_ham_given_offer:.4f}")
print(f"  Check: sum of posteriors    = {p_spam_given_offer + p_ham_given_offer:.4f}\n")

verdict = "SPAM" if p_spam_given_offer > 0.5 else "NOT SPAM"
print(f"An e-mail containing 'offer' is classified as: {verdict}")
