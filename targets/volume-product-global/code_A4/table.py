# Curated by Paata Ivanisvili
"""Rigorous check (ball arithmetic, python-flint) of the numbers in Theorem 6 of constructor_A4.md.
R bounds max rho/min rho, so e^tau = R, e^omega = R^(n-1).  Conditions of Proposition 8:
  ell = 1+R^(1/2)(n R^2-1),  eta = 1-(n-1) t R^(n-1) ell > 0,
  (E1) (n-1)|lam_6| R^n < 1,
  (E2) R [ (n-1)|lam_k| + (R^(n-1)-1) R E_k (|lam_k|-t)_+/eta ] < 1   for k = 6, 10, 14, ... .
Lemma 9 with e^tau0 = 1+eps:  (P) 1-((1+eps)/R)^2 > (2(n+2)/(pi(n-1))) ((1+eps)^(n-1)-1).
For t > 0 only the finitely many k with |lam_k| > t have to be checked in (E2) (for the others (E2) follows from (E1));
for t = 0 and n >= 6 only k = 6 (Section 4 of the text).
The last lines list the left sides of (E2) for n = 4 and of (4.1) for some n (information only).
usage: python3 table.py   (a few seconds)"""
from flint import arb, fmpq, ctx
ctx.prec = 120
def lam(n, k):
    r = fmpq(1)
    for i in range(k//2):
        r *= fmpq(2*i+1, n-1+2*i)
    return r
def cond(n, R, Rn1, t):
    """R, Rn1 = R^(n-1) as balls; t rational"""
    if not (n-1)*arb(lam(n, 6))*Rn1*R < 1:
        return False
    eta = 1-(n-1)*arb(t)*Rn1*(1+R.sqrt()*(n*R*R-1))
    if not eta > 0:
        return False
    if t == 0:
        assert n >= 6
        ks = [6]
        if n == 6:
            assert (Rn1-1)*R < arb(fmpq(5, 3))
    else:
        ks, k = [], 6
        while lam(n, k) > t:
            ks.append(k); k += 4
    for k in ks:
        l = lam(n, k)
        if not R*((n-1)*arb(l)+(Rn1-1)*R*(k*(k+n-2)*(l-t))/eta) < 1:
            return False
    return True
def pos(n, R, eps):
    e = arb(1+eps)
    return bool(1-(e/R)**2 > arb(fmpq(2*(n+2), n-1))/arb.pi()*(e**(n-1)-1))
if __name__ == "__main__":
    small = {3: ("1.0036", "0.1154", "0.0013"), 4: ("1.0185", "0.0317", "0.0062"), 5: ("1.0335", "0.0041", "0.0099"), 6: ("1.044", "0", "0.0116")}
    q = lambda s: fmpq(int(s.replace(".", "")), 10**len(s.split(".")[1])) if "." in s else fmpq(int(s))
    for n, (R, t, eps) in small.items():
        a = cond(n, arb(q(R)), arb(q(R))**(n-1), q(t))
        b = pos(n, arb(q(R)), q(eps))
        c = q(eps) >= fmpq(1, 90*n*n)
        ks = [k for k in range(6, 200, 4) if lam(n, k) > q(t)] if q(t) > 0 else [6]
        print("n = %d: R = %s, t = %s, degrees checked up to %d: %s;  eps = %s: %s;  eps >= 1/(90 n^2): %s" % (n, R, t, ks[-1], a, eps, b, c))
        assert a and b and c
    for n in range(7, 301):
        Y = 1+fmpq(n*n, 140)
        R = (arb(Y).log()/(n-1)).exp()
        assert cond(n, R, arb(Y), fmpq(0)), n
        assert pos(n, R, fmpq(3, 5*n*n)), n
    print("7 <= n <= 300: R^(n-1) = 1+n^2/140 and eps = 3/(5n^2): True")
    for n in (7, 10, 20, 50, 100):
        print("   n = %3d: R = %s" % (n, (arb(1+fmpq(n*n, 140)).log()/(n-1)).exp().str(5, radius=False)))
    n, R, tt = 4, arb(fmpq(10185, 10000)), fmpq(317, 10000)
    eta = 1-(n-1)*arb(tt)*R**(n-1)*(1+R.sqrt()*(n*R*R-1))
    print("n = 4: eta = %s, (E1): %s, (E2):" % (eta.str(5, radius=False), ((n-1)*arb(lam(n, 6))*R**n).str(4, radius=False)),
          ", ".join("k=%d: %s" % (k, (R*((n-1)*arb(lam(n, k))+(R**(n-1)-1)*R*(k*(k+n-2)*(lam(n, k)-tt))/eta)).str(4, radius=False)) for k in range(6, 31, 4)))
    v = []
    for n in range(7, 301):
        X = fmpq(n*n, 140); R = (arb(1+X).log()/(n-1)).exp()
        v.append(R*(arb(fmpq(15, (n+1)*(n+3)))+arb(X*fmpq(90*(n+4), (n-1)*(n+1)*(n+3)))*R))
    assert all(v[i] > v[i+1] for i in range(len(v)-1))
    print("left side of (4.1): n = 7: %s, n = 8: %s, n = 300: %s; decreasing in n" % tuple(v[i].str(4, radius=False) for i in (0, 1, -1)))
