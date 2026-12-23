"""Curated by Paata Ivanisvili
Tests for Statement 2.1 on bodies of revolution in R^n (evidence only).
rho(psi) = exp(a(psi)), psi = angle from the axis.  D(K) = -log<rho^n> - log<h^{-n}>, <.> = mean over the sphere.
Section function: A(phi) = c * int F(sin^2(phi) cos^2 t) sin^{n-3} t dt, F(x^2) = rho^{n-1} at cos(psi) = x.
Part 1: smooth bodies, a = eps*P(cos psi) with a Gegenbauer polynomial of degree l; ratio D(IK)/D(K) against mu_l^2,
        mu_l = 3*5*...*(l-1)/((n+1)(n+3)...(n+l-3)).  Support integrals by the substitution of the normal angle (exact).
Part 2: bodies with conical or cylindrical pieces (meridian = polygon), sup by a fine grid."""
import numpy as np
from numpy.polynomial import legendre
from scipy.special import eval_gegenbauer, eval_legendre, gegenbauer, roots_legendre
X, WX = roots_legendre(400)
def mean_weights(n):
    ph = (X+1)*np.pi/2; w = WX*np.sin(ph)**(n-2); return ph, w/w.sum()
def tq(n, m=400):
    t = (X+1)*np.pi/2; w = WX*np.sin(t)**(n-3); return t, w/w.sum()
def D_smooth(lr, dlr, d2lr, n):
    """lr, dlr, d2lr: log rho and its two derivatives as functions of the angle."""
    ph, w = mean_weights(n)
    a, da, d2a = lr(ph), dlr(ph), d2lr(ph)
    first = np.log(np.sum(w*np.exp(n*a)))
    # normal angle: phi = psi - arctan(a'),  h(phi) = rho(psi) cos(phi-psi);  d(phi) = (1 - a''/(1+a'^2)) d(psi)
    nu = ph-np.arctan(da); h = np.exp(a)/np.sqrt(1+da**2); jac = 1-d2a/(1+da**2)
    assert jac.min() > 0, "not convex"
    ww = WX*np.sin(nu)**(n-2)*jac; norm = np.sum(WX*np.sin(ph)**(n-2))
    second = np.log(np.sum(ww*h**(-n))/norm)
    return -first-second
def smooth_test(n, coeffs):
    """a = sum_l coeffs[l]*G_l(x)/G_l(1), x = cos psi."""
    p = np.poly1d([0.0])
    for l, e in coeffs.items():
        g = gegenbauer(l, (n-2)/2); p = p+np.poly1d((e/g(1.0))*g.coeffs)
    p1, p2 = p.deriv(), p.deriv(2)
    lr = lambda s: p(np.cos(s)); dlr = lambda s: -np.sin(s)*p1(np.cos(s))
    d2lr = lambda s: np.sin(s)**2*p2(np.cos(s))-np.cos(s)*p1(np.cos(s))
    DK = D_smooth(lr, dlr, d2lr, n)
    t, wt = tq(n); C = np.cos(t)
    def A_derivs(s):
        x = np.sin(s)[:, None]*C[None, :]; q = n-1; F = np.exp(q*p(x)); F1 = q*p1(x)*F; F2 = (q*p2(x)+(q*p1(x))**2)*F
        cs, sn = np.cos(s)[:, None], np.sin(s)[:, None]
        A0 = F@wt; A1 = (F1*C*cs)@wt; A2 = (F2*(C*cs)**2-F1*C*sn)@wt
        return A0, A1, A2
    def make(k):
        def f(s):
            A0, A1, A2 = A_derivs(s)
            return [np.log(A0), A1/A0, A2/A0-(A1/A0)**2][k]
        return f
    DI = D_smooth(make(0), make(1), make(2), n)
    return DK, DI
if __name__ == "__main__":
    for n in (3, 4, 5, 8):
        for l in (2, 4, 6, 8):
            mu = np.prod([i for i in range(3, l, 2)])/np.prod([n+i for i in range(1, l-2, 2)]) if l > 2 else 1.0
            out = []
            for e in (1e-2, -1e-2, 1e-3, -1e-3):
                DK, DI = smooth_test(n, {l: e*4/l**2}); out.append(DI/DK if l > 2 else DK)
            print(f"n={n} l={l}: mu_l^2 = {mu**2:.6f};", ("D(IK)/D(K) =" if l > 2 else "D(K) ="), " ".join(f"{o:.6g}" for o in out))
