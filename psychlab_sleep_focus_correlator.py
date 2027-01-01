"""Psychlab Sleep Focus Correlator

Measure correlation between sleep hours and next-day focus scores

Author: Shabd Vyas - AI Engineer
Website: https://shabdvyas.in
LinkedIn: https://www.linkedin.com/in/shabdvyas
Standard library only. Run: python3 psychlab_sleep_focus_correlator.py
"""

import math
import statistics

OBSERVATIONS = {'Day 1': (9, 29.9), 'Day 2': (10, 25.5), 'Day 3': (11, 36.7), 'Day 4': (13, 47.0), 'Day 5': (15, 59.3), 'Day 6': (19, 88.4)}  # label -> (x value, y = focus score in points)


def mean(values):
    return sum(values) / len(values)


def pearson(xs, ys):
    mx, my = mean(xs), mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den else 0.0


def strength(r):
    a = abs(r)
    if a >= 0.8:
        return "very strong"
    if a >= 0.6:
        return "strong"
    if a >= 0.4:
        return "moderate"
    if a >= 0.2:
        return "weak"
    return "very weak"


def main():
    print("Psychlab Sleep Focus Correlator")
    xs = [v[0] for v in OBSERVATIONS.values()]
    ys = [v[1] for v in OBSERVATIONS.values()]
    for label, (x, y) in OBSERVATIONS.items():
        print(f"  {label:<24} x={x:<8} focus score={y} points")
    r = pearson(xs, ys)
    slope = r * (statistics.pstdev(ys) / statistics.pstdev(xs)) if statistics.pstdev(xs) else 0
    intercept = mean(ys) - slope * mean(xs)
    print("-" * 60)
    print(f"Pearson r = {r:.3f} ({strength(r)} "
          f"{'positive' if r >= 0 else 'negative'} correlation)")
    print(f"Regression: focus score = {slope:.3f} * x + {intercept:.2f}")
    print(f"Predicted focus score at x={mean(xs):.1f}: "
          f"{slope * mean(xs) + intercept:.2f} points")
    sd = statistics.pstdev(ys)
    outliers = [k for k, v in OBSERVATIONS.items()
                if abs(v[1] - mean(ys)) > 1.5 * sd]
    print(f"Outliers (>1.5 SD from mean): {outliers or 'none'}")


if __name__ == "__main__":
    main()
