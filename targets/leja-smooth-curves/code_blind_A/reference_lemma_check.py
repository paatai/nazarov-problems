"""Check of the reference lemma (Lemma R of the report) in the angular coordinate of a circle and on an interval.
For random and structured sequences y_1..y_{q-1} (relative coordinates, |y_j| >= Delta) and a last point y_q > 0 it
builds the tail and the nested intervals (-A_s,B_s), computes the EXPECTATION of
   sum_j log rho(R_j-y_j)/rho(y_j) + log(|R_0|/y_q)
under the two-point martingale law and compares it with log(2D/Delta); it also checks that every single
non-switching index in a two-sided stage has expectation <= 0, and the bound for the C^2 loss."""
import numpy as np
from math import log, exp, pi, sin
lam = None
lo, hi = 0.0, 1.0
for _ in range(200):
    m = (lo + hi) / 2
    if (pi / 2) * (exp(m) - 1) * exp(exp(m)) < 1: lo = m
    else: hi = m
lam = lo
print("lambda = %.6f" % lam)
def run(y, yq, rho, c2):
    """y: list (index 1..q-1), returns (expectation, number of possible switches, worst nonswitch term, loss)"""
    q = len(y) + 1; R = yq; tot = 0.0; sw = 0; worst = -9e9; loss = 0.0
    lg = lambda a: log(a) if a > 0 else -1e6
    neg = [j for j in range(1, q) if y[j - 1] < 0]; qp = max(neg) if neg else 0
    j = q - 1
    tailrefs = [R]
    while j > qp:
        v = y[j - 1]; tot += lg(rho(R - v)) - lg(rho(v))
        if v < exp(-lam) * R: R = v; sw += 1; tailrefs.append(R)
        j -= 1
    loss += sum(tailrefs)
    if qp == 0: return tot + lg(R / yq), sw, worst, loss
    v = y[qp - 1]; tot += lg(rho(R - v)) - lg(rho(v)); A, B = -v, R; sw += 1; loss += A * B / 2
    j = qp - 1
    while j >= 1:
        v = y[j - 1]; al, be = B / (A + B), A / (A + B)
        e = al * (lg(rho(-A - v)) - lg(rho(v))) + be * (lg(rho(B - v)) - lg(rho(v)))
        tot += e
        if -exp(-lam) * A < v < exp(-lam) * B:
            if v < 0: A = -v
            else: B = v
            sw += 1; loss += A * B / 2
        else: worst = max(worst, e)
        j -= 1
    al, be = B / (A + B), A / (A + B)
    return tot + al * lg(A) + be * lg(B) - lg(yq), sw, worst, loss
rng = np.random.default_rng(3)
for name, D, rho in (("circle", pi, lambda u: 2 * abs(sin(u / 2))), ("interval", 2.0, lambda u: 2 * abs(u))):
    mx = -9; wn = -9e9; ms = 0; ml = 0
    for trial in range(60000):
        Delta = 10 ** rng.uniform(-9, -1); q = int(rng.integers(1, 60)); mode = rng.integers(4)
        if mode == 0: y = rng.uniform(Delta, D, q) * rng.choice([-1, 1], q)
        elif mode == 1: y = np.exp(rng.uniform(log(Delta), log(D), q)) * rng.choice([-1, 1], q)
        elif mode == 2: y = np.sort(np.exp(rng.uniform(log(Delta), log(D), q))) * rng.choice([-1, 1], q)
        else: y = np.sort(np.exp(rng.uniform(log(Delta), log(D), q))) * rng.choice([-1, 1], q, p=[.1, .9])
        yq = D * rng.random() if rng.random() < .5 else D * 10 ** rng.uniform(-10, 0)
        e, sw, w, ls = run(list(y), yq, rho, 1)
        mx = max(mx, e / log(2 * D / Delta)); wn = max(wn, w); ms = max(ms, sw / (log(D / Delta) / lam * 3 + 1)); ml = max(ml, ls / yq)
    print("%-9s max E/log(2D/Delta) = %.3f   worst non-switching term = %.2e (must be <= 0)   switches/bound = %.3f   loss/(N y_q) = %.2f" % (name, mx, wn, ms, ml))
