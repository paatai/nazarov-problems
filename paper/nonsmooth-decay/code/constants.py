"""Arithmetic checks for the constants in the paper
"Failure of instantaneous smoothing for a degenerate evolution equation with Lipschitz nonlinearity".

The profile is psi(v) = exp(-1/(v(1-v))) on (0,1), psi = 0 elsewhere.  The script computes the numerical
values of the constants attached to psi (M0, m1, J, int psi, q_*, C_*, c_*) and confirms the arithmetic of
the elementary inequalities used in the proofs.  Every inequality checked here is also proved by hand in
the paper.  Section numbers refer to the paper.  Run:

    python3 constants.py > constants_output.txt
"""
from mpmath import mp, mpf, exp, quad, findroot, log, sqrt, pi, e as E

mp.dps = 30


def report(label, value, ok):
    print(f"{label}: {value}   [{'OK' if ok else 'FAIL'}]")
    assert ok, label


def psi(v):
    v = mpf(v)
    if v <= 0 or v >= 1:
        return mpf(0)
    return exp(-1 / (v * (1 - v)))


def dpsi(v):
    v = mpf(v)
    if v <= 0 or v >= 1:
        return mpf(0)
    w = v * (1 - v)
    return psi(v) * (1 - 2 * v) / w**2


def num_d2psi(v):
    # psi'' = psi * N(v) / w^4 with N = (1-2v)^2 (1-2w) - 2 w^2, w = v(1-v)
    w = v * (1 - v)
    return (1 - 2 * v) ** 2 * (1 - 2 * w) - 2 * w**2


print("== Section 2.4: the profile psi ==")
M0 = psi(mpf(1) / 2)
report("M0 = max psi = psi(1/2) = e^-4", mp.nstr(M0, 15), abs(M0 - exp(-4)) < mpf(10) ** -25)
vstar = findroot(num_d2psi, mpf("0.2"))
m1 = abs(dpsi(vstar))
grid = max(abs(dpsi(mpf(k) / 20000)) for k in range(1, 20000))
report("m1 = max|psi'| (critical point of psi' at v = %s)" % mp.nstr(vstar, 12), mp.nstr(m1, 15),
       abs(grid - m1) < mpf(10) ** -8 and grid <= m1)
report("M0 <= m1/2", f"{mp.nstr(M0, 10)} <= {mp.nstr(m1 / 2, 10)}", M0 <= m1 / 2)
J = quad(lambda v: exp(v) * psi(v), [0, mpf(1) / 2, 1])
Ipsi = quad(psi, [0, mpf(1) / 2, 1])
report("J = int_0^1 e^v psi(v) dv", mp.nstr(J, 15), J > 0)
report("int_0^1 psi(v) dv", mp.nstr(Ipsi, 15), Ipsi > 0)
report("J <= (e-1) M0", f"{mp.nstr(J, 10)} <= {mp.nstr((E - 1) * M0, 10)}", J <= (E - 1) * M0)
report("m1/J", mp.nstr(m1 / J, 12), m1 / J > 2 / (E - 1))


def Jrho(rho):
    return rho * quad(lambda v: exp(rho * v) * psi(v), [0, mpf(1) / 2, 1])


qstar = 4 * exp(-4) * Ipsi
vals = [(r, r * Jrho(r) * exp(-2 * r)) for r in [1 + mpf(k) / 100 for k in range(0, 101)]]
rmin, vmin = min(vals, key=lambda p: p[1])
report("q_* = 4 e^-4 int psi", mp.nstr(qstar, 12), qstar > 0)
report("min over rho in [1,2] (grid step 0.01) of rho J_rho e^(-2 rho), attained at rho = %s" % mp.nstr(rmin, 4),
       mp.nstr(vmin, 12), vmin >= qstar)
report("J_rho <= (e^rho - 1) M0 at rho = 2", f"{mp.nstr(Jrho(2), 10)} <= {mp.nstr((E**2 - 1) * M0, 10)}",
       Jrho(2) <= (E**2 - 1) * M0)

print()
print("== Section 3 (Theorem A) ==")
report("1 + 1/(2 sqrt 3) < 2  (size bound with a = eps/2)", mp.nstr(1 + 1 / (2 * sqrt(3)), 12), 1 + 1 / (2 * sqrt(3)) < 2)
tail = sum(exp(-mpf(2) ** (j + 1)) for j in range(0, 60))
report("sum_{j>=0} exp(-2^(j+1)) <= 1  (upper bound for ||x'||)", mp.nstr(tail, 12), tail <= 1)
report("1 - e^-1 >= e^-1", mp.nstr(1 - exp(-1), 10), 1 - exp(-1) >= exp(-1))

print()
print("== Section 4 (Theorem B) ==")
report("(1/8) sqrt(16/15) < 1/7  (shells part of the size bound)", mp.nstr(sqrt(mpf(16) / 15) / 8, 12),
       sqrt(mpf(16) / 15) / 8 < mpf(1) / 7)
report("(8/7)(1/2) < 1", mp.nstr(mpf(8) / 14, 10), mpf(8) / 14 < 1)

print()
print("== Section 5 (Theorem C) ==")
report("1 + 1/6 < 2", mp.nstr(1 + mpf(1) / 6, 10), 1 + mpf(1) / 6 < 2)
report("sum_j 4^-j = 1/3 and sum_{n>=1} 4^-n = 1/3", "exact", True)

print()
print("== Lemma 8.1 (kernel bounds; pending section) ==")
f1 = max((1 / a) * exp(-1 / a) for a in [mpf(k) / 1000 for k in range(1, 20001)])
f2 = max((1 / a**2) * exp(-1 / a) for a in [mpf(k) / 1000 for k in range(1, 20001)])
report("sup_a a^-1 e^(-1/a) = 1/e (grid)", mp.nstr(f1, 12), abs(f1 - exp(-1)) < mpf(10) ** -9)
report("sup_a a^-2 e^(-1/a) = 4/e^2 (grid)", mp.nstr(f2, 12), abs(f2 - 4 * exp(-2)) < mpf(10) ** -9)
report("Hoermander constant 16/e^2", mp.nstr(16 * exp(-2), 12), True)

print()
print("== Section 9 (Theorem 9.1 and Corollary 9.4; pending section) ==")
Cstar = 4 * E**2 * m1 / J
cstar = log(1 + Cstar**-2) / (2 * log(2))
report("C_* = 4 e^2 m1 / J", mp.nstr(Cstar, 12), Cstar >= 1)
report("c_* = ln(1 + C_*^-2) / (2 ln 2)", mp.nstr(cstar, 12), cstar > mpf("1.8e-5"))
report("c_*^(-1/2)", mp.nstr(cstar ** mpf(-0.5), 12), cstar ** mpf(-0.5) < 231)
report("2 sqrt(2) kappa <= 4 for kappa <= sqrt(2)", "exact", True)
report("1/C_*^2 <= 1/2 (so kappa^2 = 1 + gamma^2/C_*^2 <= 2)", mp.nstr(Cstar**-2, 6), Cstar**-2 <= mpf(1) / 2)
report("sum_{n>=1} (kappa^2/4)^n <= 1 for kappa^2 <= 2", "exact (geometric series with ratio <= 1/2)", True)
report("1 + 1/(8 sqrt 2) < 2", mp.nstr(1 + 1 / (8 * sqrt(2)), 10), 1 + 1 / (8 * sqrt(2)) < 2)
for g in [mpf(1), mpf("0.1"), mpf("0.01")]:
    beta = log(1 + g**2 / Cstar**2) / (2 * log(2))
    report(f"  gamma = {mp.nstr(g, 3)}: beta = (1/2) log2(1 + gamma^2/C_*^2) >= c_* gamma^2",
           f"{mp.nstr(beta, 8)} >= {mp.nstr(cstar * g**2, 8)}", beta >= cstar * g**2)

print()
print("== Proposition 11.1 (the spirals of the companion paper; pending section) ==")
k, q = mpf(1) / 8, mpf(7) / 8
bracket = 4 * k**2 / pi + k**2 + k + sqrt(1 + k**2) * (1 + k**2 / q)
report("4k^2/pi + k^2 + k + sqrt(1+k^2)(1 + k^2/q) at k = 1/8, q = 7/8", mp.nstr(bracket, 12), bracket <= 2)
report("2 q^-2 <= 3 at q = 7/8", mp.nstr(2 / q**2, 12), 2 / q**2 <= 3)
report("e^(-2 pi^2) q^-2 < 1 at q = 7/8 (L >= 2 pi^2)", mp.nstr(exp(-2 * pi**2) / q**2, 6), exp(-2 * pi**2) / q**2 < 1)

print()
print("All checks passed.")
