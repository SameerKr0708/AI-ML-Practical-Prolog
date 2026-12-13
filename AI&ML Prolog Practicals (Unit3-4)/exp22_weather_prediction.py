"""
Exp 22 : Predict weather conditions using probabilistic reasoning
Observations: humidity and temperature  ->  weather (Sunny / Cloudy / Rainy)

Uses Bayes' theorem with the naive independence assumption and Laplace smoothing.
Run :  python exp22_weather_prediction.py
"""
from collections import Counter

# (humidity, temperature, weather) - past observations
HISTORY = [
    ("Low",    "Hot",  "Sunny"), ("Low",    "Hot",  "Sunny"), ("Low",    "Warm", "Sunny"),
    ("Low",    "Warm", "Sunny"), ("Medium", "Hot",  "Sunny"), ("Low",    "Cool", "Sunny"),
    ("Medium", "Warm", "Cloudy"), ("Medium", "Cool", "Cloudy"), ("Medium", "Warm", "Cloudy"),
    ("High",   "Warm", "Cloudy"), ("Medium", "Cool", "Cloudy"),
    ("High",   "Cool", "Rainy"), ("High",   "Warm", "Rainy"), ("High",   "Cool", "Rainy"),
    ("High",   "Cool", "Rainy"), ("Medium", "Cool", "Rainy"), ("High",   "Hot",  "Rainy"),
]

HUMIDITY = ["Low", "Medium", "High"]
TEMPERATURE = ["Hot", "Warm", "Cool"]

classes = Counter(w for _, _, w in HISTORY)
n = len(HISTORY)
hum_counts = {c: Counter(h for h, _, w in HISTORY if w == c) for c in classes}
tmp_counts = {c: Counter(t for _, t, w in HISTORY if w == c) for c in classes}


def p_hum(h, c):
    return (hum_counts[c][h] + 1) / (classes[c] + len(HUMIDITY))


def p_tmp(t, c):
    return (tmp_counts[c][t] + 1) / (classes[c] + len(TEMPERATURE))


def predict(humidity, temperature):
    scores = {c: (classes[c] / n) * p_hum(humidity, c) * p_tmp(temperature, c) for c in classes}
    total = sum(scores.values())
    return {c: s / total for c, s in scores.items()}


print("Prior probabilities from history:")
for c, k in classes.items():
    print(f"  P({c}) = {k}/{n} = {k / n:.3f}")

print("\nPredictions from observations:")
print(f"  {'Humidity':<9} {'Temp':<6} | " + " ".join(f"{c:>8}" for c in classes) + " | Forecast")
for hum, tmp in [("Low", "Hot"), ("Medium", "Warm"), ("High", "Cool"),
                 ("High", "Hot"), ("Low", "Cool"), ("Medium", "Cool")]:
    post = predict(hum, tmp)
    best = max(post, key=post.get)
    print(f"  {hum:<9} {tmp:<6} | " + " ".join(f"{post[c]:>8.3f}" for c in classes) + f" | {best}")

# Interactive use
try:
    import sys
    if sys.stdin.isatty():
        h = input("\nEnter humidity (Low/Medium/High): ").strip().capitalize()
        t = input("Enter temperature (Hot/Warm/Cool): ").strip().capitalize()
        if h in HUMIDITY and t in TEMPERATURE:
            post = predict(h, t)
            print("Forecast:", max(post, key=post.get), {k: round(v, 3) for k, v in post.items()})
        else:
            print("Invalid input.")
except EOFError:
    pass
