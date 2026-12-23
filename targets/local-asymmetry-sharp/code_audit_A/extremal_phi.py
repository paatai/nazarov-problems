# Curated by Paata Ivanisvili
"""Hostile audit A: independent test of section 3 and of Theorem 1 of constructor_A.md in the EXTREMAL case of hypothesis (H)
(evidence only, not part of any proof).

phi = exp(x/2), so |grad log phi| = 1/2 everywhere.  phi*u = w with Laplace(w) = w/4.
Basis: w_m = I_m(r/2) e^{i m theta}, m in Z.  From the generating function exp((zeta z + conj(z)/zeta)/4) = sum_m zeta^m w_m one finds the
phi^2-conjugate of w_m/phi with value 0 at 0:
   V_m = -i ( T_m + 2 sum_{j>=1} (-1)^j T_{m+j} ),   T_m = e^{x/2} w_m - delta_{m0}.
Real solutions: w = Re sum_{m>=1} a_m w_m, v = Re sum a_m V_m, g = w + i e^{-x/2} v.
Checked: (1) dbar g = (1/4) conj(g); (2) |s| <= 1/2 for s = Cauchy transform of (1/4) conj(g)/g on the disc; (3) G = e^{-s} g holomorphic;
(4) {|arg G| < pi/3} inside {w > 0}; (5) the constant of Lemma 3; (6) area{|z|<1/4, u>0} * log(3+beta) of Theorem 1.
"""
import numpy as np
from scipy.special import ive, gammaln
from scipy.signal import fftconvolve
from math import pi

J = 24


def basis(z, M):
    r = np.abs(z)/2
    e = np.exp(1j*np.angle(z))
    out = []
    for m in range(0, M+J+1):
        # normalised: m! 4^m I_m(r/2) ~ |z|^m
        out.append(np.exp(gammaln(m+1)+m*np.log(4)) * ive(m, r)*np.exp(r) * e**m)
    return out


def fields(z, a):
    M = len(a)-1
    W = basis(z, M)
    ex = np.exp(z.real/2)
    w = np.zeros(z.shape)
    v = np.zeros(z.shape)
    nrm = [np.exp(gammaln(m+1)+m*np.log(4)) for m in range(M+J+1)]
    T = [ex*W[m]/nrm[m] - (1 if m == 0 else 0) for m in range(M+J+1)]
    for m in range(1, M+1):
        if a[m] == 0:
            continue
        w += (a[m]*W[m]).real
        V = T[m].copy()
        for j in range(1, J+1):
            V += 2*(-1)**j*T[m+j]
        v += (a[m]*nrm[m]*(-1j)*V).real
    return w, v, w+1j*v/ex


def run(name, a, n=600):
    h = 2.0/n
    x = -1+h*(np.arange(n)+.5)
    X, Y = np.meshgrid(x, x)
    Z = X+1j*Y
    ins = np.abs(Z) < 1
    w, v, g = fields(Z, a)
    rng = np.random.default_rng(5)
    p = .9*np.sqrt(rng.random(300))*np.exp(2j*pi*rng.random(300))
    d = 1e-5
    gx = (fields(p+d, a)[2]-fields(p-d, a)[2])/(2*d)
    gy = (fields(p+1j*d, a)[2]-fields(p-1j*d, a)[2])/(2*d)
    g0 = fields(p, a)[2]
    res = np.max(np.abs((gx+1j*gy)/2-.25*np.conj(g0))/(np.abs(gx)+np.abs(gy)))
    b1 = np.where(ins, .25*np.conj(g)/np.where(g == 0, 1, g), 0)
    k = np.arange(-n+1, n)*h
    KX, KY = np.meshgrid(k, k)
    K = KX+1j*KY
    ker = np.where(K == 0, 0, 1/(pi*np.where(K == 0, 1, K)))*h*h
    s = fftconvolve(b1, ker)[n-1:2*n-1, n-1:2*n-1]
    G = np.exp(-s)*g
    # holomorphy of G: discrete Cauchy integral over |z| = .8 (spline interpolation), relative to max of |G| on |z| <= .6
    from scipy.interpolate import RectBivariateSpline
    def itp(H):
        A, B = RectBivariateSpline(x, x, H.real), RectBivariateSpline(x, x, H.imag)
        return lambda q: A(q.imag, q.real, grid=False)+1j*B(q.imag, q.real, grid=False)
    c = .8*np.exp(2j*pi*np.arange(4000)/4000)
    q = .6*np.sqrt(rng.random(200))*np.exp(2j*pi*rng.random(200))
    err = []
    for H in (g, G):
        I = itp(H)
        val = I(c)
        rec = np.array([np.mean(val*c/(c-t)) for t in q])
        err.append(np.max(np.abs(rec-I(q)))/np.max(np.abs(I(q))))
    sec = (np.abs(np.angle(G)) < pi/3) & ins
    bad = int(np.sum(sec & (w <= 0)))
    Mx = lambda H, r: np.max(np.abs(H[np.abs(Z) <= r]))
    u = w*np.exp(-X/2)
    C1 = Mx(g, .5)/Mx(u, .75)
    beta = np.log(Mx(u, .75)/Mx(u, .125))
    area = np.sum((np.abs(Z) < .25) & (w > 0))*h*h
    print(f"{name:26s} residual {res:.0e}  sup|s| {np.max(np.abs(s[ins])):.3f}  Cauchy err g {err[0]:.0e} G {err[1]:.0e}  "
          f"violations of (3.2): {bad}  Lemma3 const {C1:.2f}  beta {beta:.2f}  area*log(3+beta) {area*np.log(3+beta):.4f}")


def expexp(R, N):
    from math import factorial
    a = [R**j/factorial(j) for j in range(N+1)]
    c = np.zeros(N+1)
    c[0] = np.e
    for m in range(1, N+1):
        c[m] = sum(j*a[j]*c[m-j] for j in range(1, m+1))/m
    c[0] = 0
    return c


if __name__ == '__main__':
    for R in (1., 2., 3.):
        for rot in (0, 1.0, pi/2, pi):
            a = expexp(R, 70).astype(complex)*np.exp(1j*rot*np.arange(71))
            run(f"expexp R={R:.0f} rot={rot:.2f}", a)
            run(f"-expexp R={R:.0f} rot={rot:.2f}", -a)
    rng = np.random.default_rng(1)
    for N in (1, 3, 10, 30):
        a = np.zeros(N+1, complex)
        a[1:] = rng.normal(size=N)+1j*rng.normal(size=N)
        run(f"random degree {N}", a)
    a = np.zeros(31, complex); a[30] = 1
    run("monomial 30", a)
