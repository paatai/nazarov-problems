"""Exact check (polynomials in q) of the finite-volume inequalities behind S14'(a).

From enum_exact output (counts of configurations of Lambda_n by #open sites k,
T = min closed count over SAW_n, D = min closed count over paths 0 -> S_n):
  P(T >= m)  (= P(M_n <= n+1-m) for Theta = {0,1}),
  P(D >= m), and 1 - theta_n = P(D >= 1) = P(0 not <-> S_n) >= 1 - theta_d(q).
Checks, for all m = 1..n+1 and all q in [0,1] (exact Sturm/real-root isolation):
  (B)  P(D >= m) <= (1 - theta_n)^m          [BK step]
  (C') P(T >= m) <= (1 - theta_n)^m          [stronger than the claim]
  (C)  P(T >= m) <= (1 - theta_n)^(m-1)      [claim with theta_n >= theta]
"""
import sys
from collections import defaultdict
import sympy as sp

q = sp.symbols('q')


def load(fn):
    rows = []
    with open(fn) as f:
        header = f.readline().strip()
        for line in f:
            k, T, D, c = map(int, line.split())
            rows.append((k, T, D, c))
    V = int(header.split('V=')[1].split()[0])
    n = int(header.split('n=')[1].split()[0])
    return header, V, n, rows


def nonneg_on_unit_interval(f):
    """Exact test that polynomial f >= 0 on [0,1]; returns (ok, min_sampled)."""
    P = sp.Poly(sp.expand(f), q)
    if P.is_zero:
        return True, 0
    pts = [sp.Integer(0), sp.Integer(1)]
    for (a, b), _mult in P.intervals():
        if b >= 0 and a <= 1:
            pts += [sp.Rational(a), sp.Rational(b)]
    pts = sorted(set(p for p in pts if 0 <= p <= 1))
    tests = list(pts)
    for a, b in zip(pts, pts[1:]):
        tests.append((a + b) / 2)
    vals = [P.eval(t) for t in tests]
    return min(vals) >= 0, min(vals)


def main(fn):
    header, V, n, rows = load(fn)
    PT = defaultdict(lambda: sp.Integer(0))
    PD = defaultdict(lambda: sp.Integer(0))
    for k, T, D, c in rows:
        w = c * q**k * (1 - q)**(V - k)
        for m in range(1, n + 2):
            if T >= m:
                PT[m] += w
            if D >= m:
                PD[m] += w
    one_minus_theta_n = sp.expand(PD[1])
    print(header)
    print("  1-theta_n(q) =", sp.factor(one_minus_theta_n))
    for m in range(1, n + 2):
        okB, minB = nonneg_on_unit_interval(one_minus_theta_n**m - PD[m])
        okC1, minC1 = nonneg_on_unit_interval(one_minus_theta_n**m - PT[m])
        okC, minC = nonneg_on_unit_interval(one_minus_theta_n**(m - 1) - PT[m])
        ratios = []
        for j in range(1, 100):
            qq = sp.Rational(j, 100)
            den = one_minus_theta_n.subs(q, qq) ** m
            ratios.append(float(PD[m].subs(q, qq) / den) if den != 0 else 0.0)
        print(f"  m={m}: (B) P(D>=m)<=(1-th_n)^m: {okB};  (C') P(T>=m)<=(1-th_n)^m: {okC1};"
              f"  (C) P(T>=m)<=(1-th_n)^(m-1): {okC};  max_q P(D>=m)/(1-th_n)^m on grid = {max(ratios):.4f}")


if __name__ == '__main__':
    for fn in sys.argv[1:]:
        main(fn)
