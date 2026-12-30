# Curated by Paata Ivanisvili
# Small tests for the third report of constructor H (N055): algebraic identities of Lemma 6.1 (Steps 1 and 4), formula (5.1),
# exponents of Schur's test in the bootstrap for kappa in [-kappa_R, kappa_e], and the arithmetic of Lemma 8.1.
import numpy as np
rng = np.random.default_rng(3)
err = 0
for _ in range(2000):
    a, b = rng.normal(size=(2, 5)); p, q, g, h = rng.normal(size=4)
    err = max(err, abs((a-b) @ (p*p*a-q*q*b)-((p*a-q*b) @ (p*a-q*b)-(p-q)**2*(a @ b))),
              abs((a @ a-b @ b)*(g-h)-(2*(a-b) @ (g*a-h*b)-(a-b) @ (a-b)*(g+h))))
print("identities of Steps 1 and 4: largest error %.1e" % err)
# (5.1): int_P (|h|^2+|y|^2)^{-(s+1)/2} dy * h = c_s h^{-gamma}, c_s = pi^{m/2} Gamma((s+1-m)/2)/Gamma((s+1)/2)
from scipy.integrate import quad
from scipy.special import gamma as G
for m, s in [(3, 3.4), (4, 4.7), (5, 5.1)]:
    cs = np.pi**(m/2)*G((s+1-m)/2)/G((s+1)/2)
    for h in (0.2, 1.0, 3.0):
        v = h*2*np.pi**(m/2)/G(m/2)*quad(lambda r: r**(m-1)*(h*h+r*r)**(-(s+1)/2), 0, np.inf)[0]
        assert abs(v-cs*h**(-(s-m))) < 1e-6*v
print("(5.1) confirmed for (m,s) = (3,3.4), (4,4.7), (5,5.1)")
def schur(kappa, eta1, L=60.0, n=6001):
    al = kappa+eta1; X = np.linspace(0, L, n); d = X[1]-X[0]
    best = 0
    for x in np.concatenate([np.linspace(0, 5, 26), np.linspace(6, L, 28)]):
        k1 = np.where(X <= x, np.exp(-(1-al/2)*x-(kappa-al/2)*X), np.exp((al/2)*x-(1+kappa-al/2)*X))     # integral in Y
        k2 = np.where(X >= x, np.exp(-(1-al/2)*X-(kappa-al/2)*x), np.exp((al/2)*X-(1+kappa-al/2)*x))     # integral in X
        best = max(best, k1.sum()*d, k2.sum()*d)
    return best
e = 0.1; kR = 2-2*e
for ke in (0.4, 1.6):
    eta1 = min(e/2, (2-ke)/2)
    print("e = 0.1, kappa_e = %.1f: Schur constants for kappa = -kappa_R, -1, 0, kappa_e:" % ke, [round(schur(k, eta1), 2) for k in (-kR, -1.0, 0.0, ke)])
worst = 0
for gam in np.linspace(0.01, 0.99, 99):
    a1, a2, a4 = gam/4, gam/2, gam/8
    assert (1+gam-a4)/a2 > 2 and 2*a1 < 1+gam and 2**(1+a2)+1 < 8 and a2 < 1+gam and -1-gam+a4+a2 < 0 and -1-a2 < -1-a1
    assert a4/16+a4/4 <= a4/2
print("inequalities between alpha_1, alpha_2, alpha_4, c_5 hold for all gamma in (0,1)")
