"""Hostile audit B: mu_0(l, 1/4) (arc value of an l-term progression) in 50 digits, against constructor_B.md B7.2."""
from mpmath import mp, mpf, sin, pi, matrix, eigsy

mp.dps = 50
m = mpf(1) / 4
claimed = {2: "0.024920920960723", 3: "1.47115094242153e-3", 4: "7.26274635859397e-5", 5: "3.34777848186382e-6",
           6: "1.48911147700e-7", 7: "6.47887533943e-9", 8: "2.77664272999e-10", 9: "1.17701207838e-11"}
for l in range(2, 10):
    A = matrix(l, l)
    for i in range(l):
        for j in range(l):
            A[i, j] = m if i == j else sin(pi * (i - j) * m) / (pi * (i - j))
    ev = eigsy(A, eigvals_only=True)
    lo = min(ev[i] for i in range(l))
    c = mpf(claimed[l])
    print("l=%d  mu0=%s  claimed=%s  rel.diff=%.1e" % (l, mp.nstr(lo, 16), claimed[l], float(abs(lo - c) / lo)))
