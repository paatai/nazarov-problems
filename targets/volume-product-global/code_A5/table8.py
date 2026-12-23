# Curated by Paata Ivanisvili
"""Rigorous check (ball arithmetic, python-flint) of the numbers in Theorem 10 of constructor_A5.md, for 3 <= n <= 45, with xi = 2.
tau = log R, W = R^(n-1), p = (n+1)/(n-1), g = (2n)^(-1/2), g1 = (4(n+2))^(-1/2), dd = (tau xi)^(1/2), Y = W(g+dd),
Z = 3 g1 Y + (9n/(2(n+1))) W^(n-1) R Y^2,  L = n R xi/(1-R tau) + Z,
(C1) R^(3/2) [ R + tau L + 3 R^2 dd Y + (n-1) dd g ] < xi,
(C2) (1-1/R) L + 3 g1 Y + (1-1/R) 9/((n-1)(n+1)) W^(2-p) Y^2 < (n+1)/(2n);
position (Lemma 9 of constructor_A4.md): 1-((1+eps)/R)^2 > (2(n+2)/(pi(n-1))) ((1+eps)^(n-1)-1).
usage: python3 table8.py"""
from flint import arb, fmpq, ctx
ctx.prec = 120
def crit(n, R, xi):
    R = arb(R); xi = arb(xi)
    tau = R.log(); W = R**(n-1)
    g = (arb(1)/(2*n)).sqrt(); g1 = (arb(1)/(4*(n+2))).sqrt()
    dd = (tau*xi).sqrt(); Y = W*(g+dd)
    Z = 3*g1*Y+arb(fmpq(9*n, 2*(n+1)))*W**(n-1)*R*Y*Y
    assert R*tau < 1
    L = n*R*xi/(1-R*tau)+Z
    C1 = R*R.sqrt()*(R+tau*L+3*R*R*dd*Y+(n-1)*dd*g)          # W^(p-1) = R^2
    e = 1-1/R
    C2 = e*L+3*g1*Y+e*arb(fmpq(9, (n-1)*(n+1)))*(W*W/(W*R*R))*Y*Y     # W^(2-p) = W/R^2
    return C1, C2
def pos(n, R, eps):
    e = arb(1+eps)
    return bool(1-(e/arb(R))**2 > arb(fmpq(2*(n+2), n-1))/arb.pi()*(e**(n-1)-1))
if __name__ == "__main__":
    for n in range(3, 46):
        R = fmpq(41, 40) if n == 3 else 1+min(fmpq(1, 11*n), fmpq(4, n*n))
        eps = fmpq(9, 1000) if n == 3 else min(fmpq(1, 4*n*(n+6)), fmpq(10, n**3))
        C1, C2 = crit(n, R, 2)
        ok = bool(C1 < 2) and bool(C2 < arb(fmpq(n+1, 2*n))) and pos(n, R, eps)
        assert ok, n
        if n <= 12 or n % 10 == 0 or n == 45:
            print("n = %2d: R = %s, eps = %s: (C1) %s < 2, (C2) %s < %s: %s" % (n, R, eps, C1.str(5, radius=False), C2.str(5, radius=False), arb(fmpq(n+1, 2*n)).str(5, radius=False), ok))
    print("all n from 3 to 45: True")
