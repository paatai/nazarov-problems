# Curated by Paata Ivanisvili
"""Rigorous check (ball arithmetic, python-flint) of the numbers omega_n in Theorem 6 of constructor_A4.md.
Condition (E): with tau = omega/(n-1), k_1 in {2,6,10,...}, m = max_{6<=k<=k_1, k=2 mod 4} E_k|lam_k| (0 if k_1 = 2), t = |lam_{k_1+4}|,
   ell = e^tau + (n-1+n(e^{2tau}-1)) e^{3tau/2},   den = 1-(n-1) t e^omega ell > 0,   mu = m/den,
   mu (e^omega-1) e^{2tau} + (n-1)|lam_6| < e^{-omega-tau}.
For n >= 6 one may also take mu = sup_{k>=6} E_k|lam_k| (no energy term); sup = 3 for n = 6, = E_6|lam_6| for n >= 7.
usage: python3 table.py"""
from flint import arb, fmpq, ctx
ctx.prec = 100
def lam(n, k):
    r = fmpq(1)
    for i in range(k//2):
        r *= fmpq(2*i+1, n-1+2*i)
    return r
def ek(n, k):
    return k*(k+n-2)
def holds(n, om, k1=None):
    om = fmpq(*om)
    tau = om/(n-1)
    e = lambda x: arb(x).exp()
    if k1 is None:
        mu = arb(3) if n == 6 else arb(ek(n, 6)*lam(n, 6))
    else:
        m = max(ek(n, k)*lam(n, k) for k in range(6, k1+1, 4))
        ell = e(tau)+(n-1+n*(e(2*tau)-1))*e(3*tau/2)
        den = 1-(n-1)*arb(lam(n, k1+4))*e(om)*ell
        if not den > 0:
            return False
        mu = arb(m)/den
    return bool(mu*(e(om)-1)*e(2*tau)+(n-1)*arb(lam(n, 6)) < e(-om-tau))
def best(n, den):
    """largest j/den for which the condition holds for some k_1 (search)"""
    ks = [None] if n >= 6 else list(range(6, 700, 4))
    j, kb = 0, None
    lo = 0
    step = 1
    while True:
        ok = [k for k in ks if holds(n, (j+step, den), k)]
        if ok:
            j += step; kb = ok[len(ok)//2]
        else:
            break
    return j, kb
if __name__ == "__main__":
    # monotonicity used in the text: E_k|lam_k| decreases in k for n >= 7 (quotient of consecutive values k -> k+4 is < 1), tends to 3 increasingly for n = 6
    for n in range(7, 60):
        v = [ek(n, k)*lam(n, k) for k in range(6, 400, 2)]
        assert all(a > b for a, b in zip(v, v[1:]))
    assert all(ek(6, k)*lam(6, k) < 3 for k in range(6, 2000, 2))
    for n, den in ((3, 100000), (4, 2000), (5, 1000), (6, 1000), (7, 1000), (8, 1000), (9, 1000), (10, 1000), (12, 1000), (15, 1000), (20, 1000), (30, 1000), (50, 1000), (100, 1000), (1000, 1000)):
        j, k = best(n, den)
        r = (arb(fmpq(j, den))/(n-1)).exp()
        print("n = %4d: omega_n = %d/%d = %.5f, k_1 = %s, max rho/min rho <= %s" % (n, j, den, j/den, k, r.str(6, radius=False)))
