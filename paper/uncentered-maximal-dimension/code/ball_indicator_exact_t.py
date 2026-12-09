"""Ball indicator, ball basis: R_t at exactly t = 1/2 and t = 1/10 (fix m9 of the hostile audit).

{M 1_B > t} = B(0, R_t), R_t = sup{a + r : |B(a e1, r) ∩ B(0,1)| > t |B(a e1, r)|}.
Uses R_of_t from ball_indicator.py (bisection in a, grid plus bounded search in r), so the values are lower bounds
up to the search tolerance.  Output: ball_indicator_exact_t.txt.
Usage: python3 ball_indicator_exact_t.py
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ball_indicator import R_of_t

if __name__ == "__main__":
    for n in [1, 2, 5, 20, 80, 320]:
        row = {"n": n}
        for t in (0.5, 0.1):
            R, r = R_of_t(n, t)
            row["R_t(t=%g)" % t] = round(R, 6)
        row["sqrt2"] = round(math.sqrt(2), 6)
        print(json.dumps(row), flush=True)
