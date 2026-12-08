"""Auditor 2: evaluate the exact polynomials produced by exact_thmB.c and check
P(T_n >= m) <= P(D_n >= m) <= (1 - theta_n)^m, and T_n <= D_n pointwise, on a fine grid of q."""
import subprocess
from fractions import Fraction

ok = True
for n in (1, 2, 3):
    out = subprocess.run(["./exact_thmB", str(n)], capture_output=True, text=True, check=True).stdout.split("\n")
    n_, NS = map(int, out[0].split())
    rows = [tuple(map(int, l.split())) for l in out[1:] if l.strip()]
    pointwise = all(T <= D for (k, T, D, c) in rows)
    worst = None
    for i in range(1, 200):
        q = Fraction(i, 200)
        P = lambda pred: sum(c * q**k * (1 - q)**(NS - k) for (k, T, D, c) in rows if pred(T, D))
        theta = P(lambda T, D: D == 0)
        for m in range(1, n + 2):
            pT = P(lambda T, D: T >= m)
            pD = P(lambda T, D: D >= m)
            b = (1 - theta) ** m
            if not (pT <= pD <= b):
                ok = False
                print("FAIL", n, float(q), m, float(pT), float(pD), float(b))
            r = float(pD / b) if b > 0 else 0
            if worst is None or r > worst[0]:
                worst = (r, float(q), m)
    print(f"n={n}: sites={NS}, T_n<=D_n pointwise: {pointwise}; max over q-grid, m of P(D_n>=m)/(1-theta_n)^m = "
          f"{worst[0]:.6f} at q={worst[1]}, m={worst[2]}")
    ok = ok and pointwise
print("ALL OK" if ok else "FAIL")
