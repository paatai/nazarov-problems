# Curated by Paata Ivanisvili
"""EVIDENCE ONLY.  Theorem 2: Chebyshev interpolation of R on [a,b] (even integers inside, not among the nodes).
Printed: Chebyshev coefficients (geometric decay = analyticity; the rate shows the distance to the nearest singularity: with p = 0 as the
nearest one the ratio per degree is rho = X + sqrt(X^2-1), X = (a+b)/(b-a)), and interpolant minus directly computed R at even integers and other points.
Usage: python3 test_T2.py N a b n"""
import sys
from flint import arb
from bessel_remez import Approx

N, a, b, n = int(sys.argv[1]), arb(sys.argv[2]).mid(), arb(sys.argv[3]).mid(), int(sys.argv[4])
pi = arb.pi()
th = [(pi * (2 * k + 1) / (2 * n)) for k in range(n)]
val = []
for t in th:
    p = ((a + b) / 2 + (b - a) / 2 * t.cos()).mid()
    A = Approx(p, N)
    val.append(A.run())
c = []
for j in range(n):
    s = sum((val[k] * (j * th[k]).cos() for k in range(n)), arb(0)) * 2 / n
    c.append((s / 2 if j == 0 else s).mid())
X = float((a + b) / (b - a))
print("coefficients:", " ".join(f"{float(v):.2e}" for v in c))
print("ratio c_j/c_{j+1}:", " ".join(f"{float(c[j]/c[j+1]):.3f}" for j in range(n - 1)), f"   predicted from a singularity at p=0: {-(X+(X*X-1)**0.5):.4f}")
def interp(p):
    x = (2 * p - a - b) / (b - a)
    t0, t1, s = arb(1), x, c[0]
    for j in range(1, n):
        s += c[j] * t1
        t0, t1 = t1, 2 * x * t1 - t0
    return s
pts = [arb(2 * k) for k in range(1, 20) if float(a) < 2 * k < float(b)] + [(a + (b - a) * arb(f) / 100).mid() for f in (13, 41, 77)]
for p in pts:
    A = Approx(p, N)
    r = A.run()
    print(f"p={float(p):.6f}: R={r.str(28, radius=False)}  interpolant - R = {float(interp(p) - r):.2e}", flush=True)
