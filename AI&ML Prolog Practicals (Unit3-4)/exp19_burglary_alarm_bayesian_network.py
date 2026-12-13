"""
Exp 19 : Burglary-Alarm Bayesian Network - joint probabilities
Structure:   Burglary --> Alarm <-- Earthquake
                           |
                  +--------+--------+
                  v                 v
              JohnCalls         MaryCalls

Joint probability by the chain rule for Bayesian networks:
P(B,E,A,J,M) = P(B) P(E) P(A|B,E) P(J|A) P(M|A)

Run :  python exp19_burglary_alarm_bayesian_network.py
"""
from itertools import product

# ---------- Conditional probability tables (probability of TRUE) ----------
P_B = 0.001
P_E = 0.002
P_A = {(True, True): 0.95, (True, False): 0.94,
       (False, True): 0.29, (False, False): 0.001}      # P(A=T | B, E)
P_J = {True: 0.90, False: 0.05}                         # P(J=T | A)
P_M = {True: 0.70, False: 0.01}                         # P(M=T | A)


def pr(p_true, value):
    """P(X=value) given P(X=True)."""
    return p_true if value else 1 - p_true


def joint(b, e, a, j, m):
    return (pr(P_B, b) * pr(P_E, e) * pr(P_A[(b, e)], a)
            * pr(P_J[a], j) * pr(P_M[a], m))


def query(target, evidence):
    """P(target | evidence) by summing the joint distribution.
    Both arguments are dicts such as {'B': True} using names B,E,A,J,M."""
    names = ["B", "E", "A", "J", "M"]
    num = den = 0.0
    for values in product([True, False], repeat=5):
        world = dict(zip(names, values))
        if any(world[k] != v for k, v in evidence.items()):
            continue
        p = joint(*values)
        den += p
        if all(world[k] == v for k, v in target.items()):
            num += p
    return num / den


if __name__ == "__main__":
    print("Selected joint probabilities  P(B,E,A,J,M)")
    cases = [
        ("Alarm rings, John & Mary call, no burglary, no earthquake",
         (False, False, True, True, True)),
        ("Burglary, no earthquake, alarm, John & Mary call",
         (True, False, True, True, True)),
        ("Nothing happens at all (all False)",
         (False, False, False, False, False)),
    ]
    for text, vals in cases:
        print(f"  {text}\n    -> {joint(*vals):.8f}")

    total = sum(joint(*v) for v in product([True, False], repeat=5))
    print(f"\nSum of all 32 joint probabilities = {total:.6f}  (must be 1)\n")

    print("Inference by enumeration")
    print(f"  P(Burglary | John calls)               = {query({'B': True}, {'J': True}):.4f}")
    print(f"  P(Burglary | John and Mary call)       = {query({'B': True}, {'J': True, 'M': True}):.4f}")
    print(f"  P(Alarm | John and Mary call)          = {query({'A': True}, {'J': True, 'M': True}):.4f}")
    print(f"  P(Earthquake | John and Mary call)     = {query({'E': True}, {'J': True, 'M': True}):.4f}")
    print(f"  P(Mary calls | Burglary)               = {query({'M': True}, {'B': True}):.4f}")
