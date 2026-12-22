"""Audit 1 of version 3: independent numerical checks of Section 2 of the paper.
Nothing here uses the programs of the paper.  Floating point, evidence only (the proofs were checked by hand).
A second formula for the solution is used.  For a polynomial Phi(z) = sum_{n>=1} a_n z^n put
   T_m = sum_{b>=1} (2b+m) a_{b+m} conj(a_b),  A = sum n |a_n|^2 = |D|/pi,
   v = -|Phi|^2/2 + Re sum_{m>=1} T_m z^m/m + 2 A log|z - s0| .
Then Delta v = -2|Phi'|^2, and d_r v = -Re(z Phi' conj(Phi)) + Re sum T_m z^m + A = 0 on |z| = 1, z != s0."""
import numpy as np
rng = np.random.default_rng(20261222)

def data(a):
    a = np.asarray(a, complex); d = len(a); n = np.arange(1, d+1)
    A = float(np.sum(n*abs(a)**2))
    T = np.array([sum((2*b+m)*a[b+m-1]*np.conj(a[b-1]) for b in range(1, d-m+1)) for m in range(1, d)])
    return a, A, T
def dv(z, a, A, T, s0):
    """2 d_zeta v = v_x - i v_y"""
    d = len(a); n = np.arange(1, d+1)
    P = np.sum(a*z**n); dP = np.sum(n*a*z**(n-1))
    m = np.arange(1, d)
    return -dP*np.conj(P) + np.sum(T*z**(m-1)) + 2*A/(z-s0)

# 1. boundary condition and identity (2.5), at the centre and, by an automorphism, at other points
worst = worst2 = 0; mingap = 9e9; minratio = 9e9
for trial in range(400):
    d = int(rng.integers(1, 9)); a = (rng.standard_normal(d)+1j*rng.standard_normal(d))/np.arange(1, d+1)**rng.uniform(0, 2)
    a, A, T = data(a); s0 = np.exp(2j*np.pi*rng.random()); n = np.arange(1, d+1)
    for th in 2*np.pi*rng.random(5):
        z = np.exp(1j*th)
        if abs(z-s0) > .05: worst = max(worst, abs((dv(z, a, A, T, s0)*z).real)/A)
    b = np.concatenate([[0], a*s0**n, [0]])
    rhs = sum((m-.5)*abs(b[m]-b[m-1])**2 for m in range(1, d+2))
    worst2 = max(worst2, abs(-(dv(0, a, A, T, s0)*s0).real-rhs)/A)
    for _ in range(20):                              # Theorem 1.5(b) at a random point z0 of the disk
        z0 = np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
        # tangent at z0 of the geodesic to s0: T(w) = (w+z0)/(1+conj(z0)w), s1 = T^{-1}(s0), direction T'(0)s1
        s1 = (s0-z0)/(1-np.conj(z0)*s0); g = dv(z0, a, A, T, s0); dP = np.sum(n*a*z0**(n-1))
        slope = -(g*s1).real*(1-abs(z0)**2)          # = -d/dt v(T(t s1)) at t = 0
        mingap = min(mingap, slope-.5*abs(dP)**2*(1-abs(z0)**2)**2)
        minratio = min(minratio, abs(g)/(.5*abs(dP)**2*(1-abs(z0)**2)))
print("1. normal derivative on the circle: max %.1e (relative)   identity (2.5): max error %.1e" % (worst, worst2))
print("   8000 random points: min[slope - |Phi'|^2|T'(0)|^2/2] = %.2e (>= 0),  min |grad v|/(rho|Phi'|/2) = %.4f (>= 1)" % (mingap, minratio))

# 2. densities: formula (2.6) by quadrature, (1/pi) int (1/w + conj w - 2 conj s0) p dA
R, WR = np.polynomial.legendre.leggauss(200); R = (R+1)/2; WR = WR/2
M = 512; TH = 2*np.pi*np.arange(M)/M; W = R[:, None]*np.exp(1j*TH)
def grad0(p, s0): return np.sum((1/W+np.conj(W)-2*np.conj(s0))*p*R[:, None]*WR[:, None])*2*np.pi/M/np.pi
def series_sum(Fs, s0):
    tot = 0
    for a in Fs:
        n = np.arange(1, len(a)+1); b = np.concatenate([[0], np.asarray(a)*s0**n, [0]])
        tot += sum((m-.5)*abs(b[m]-b[m-1])**2 for m in range(1, len(b)))
    return tot
# (i) hyperbolic metric, psi(z) = 0.55 z + 0.2 z^2 (injective, |psi| < 1)
c1, c2 = .55, .2; psi = c1*W+c2*W**2; dpsi = c1+2*c2*W; s0 = np.exp(.7j)
p = 4*abs(dpsi)**2/(1-abs(psi)**2)**2
Fs = []; q = np.array([0, c1, c2], complex); pw = np.array([1], complex)
for k in range(120):
    pw = np.convolve(pw, q); Fs.append(2*pw[1:]/np.sqrt(k+1))
lhs = -(grad0(p, s0)*s0).real
print("2. (i) hyperbolic metric: quadrature %.10f, sum of the series %.10f, p(0)/2 = %.6f" % (lhs, series_sum(Fs, s0), p[0, 0]*0+2*c1**2))
# (ii) minimal disk (Enneper): F = (z - z^3/3, i(z + z^3/3), z^2), metric (1+|z|^2)^2 = (1/2) sum |F_k'|^2
F = [np.array([1, 0, -1/3]), 1j*np.array([1, 0, 1/3]), np.array([0, 1, 0])]
X = lambda x, y: np.array([np.polyval(np.concatenate([f[::-1], [0]]), x+1j*y).real for f in F])
h = 1e-5; x, y = .3, -.4; Xx = (X(x+h, y)-X(x-h, y))/2/h; Xy = (X(x, y+h)-X(x, y-h))/2/h
print("   (ii) Enneper: |X_x|^2-|X_y|^2 = %.1e, X_x.X_y = %.1e, |X_x|^2 - (1/2) sum|F'|^2 = %.1e" % (
    Xx@Xx-Xy@Xy, Xx@Xy, Xx@Xx-(1+x*x+y*y)**2))
lhs = -(grad0((1+abs(W)**2)**2, s0)*s0).real
print("        quadrature %.10f, sum of the series %.10f" % (lhs, series_sum([f/np.sqrt(2) for f in F], s0)))

# 3. Proposition 2.5(b): v = u + (2m/pi) log|z-1|, critical point -2/(kappa-1); the solution is also computed from (2.6) at 0
for kap in (3.5, 5, 20):
    m = np.pi/(1+kap); g = lambda t: -t/(1+kap*t*t)+2/((1+kap)*(1+t)); t0 = 2/(kap-1)
    lhs = -(grad0(1/(1+kap*abs(W)**2)**2, 1.0)).real
    print("3. kappa = %-4s d/dt v(-t) at t0 = 2/(kappa-1): %.1e;  slope at 0: formula %.8f, (2.6) %.8f" % (kap, g(t0), g(0), lhs))
print("   area of the cap > 3 pi iff kappa > 3: 4 kappa/(1+kappa) at kappa = 3 is", 4*3/(1+3))

# 4. Remark 2.6: ratio |grad V(0)|/rho_D(0) for h(rw), h = w/(1-w)^beta, eps = 1-beta, r = 1-dl; first eps -> 0, then r -> 1.
#    Terms m <= M0 are summed; for m > M0 the sum is replaced by the integral with c_m = m^(-eps)/Gamma(1-eps).
from math import gamma, log, log1p
M0 = 10**6; m = np.arange(2, M0+1.0)
for eps in (.1, .03, .01, .003):
    lc = np.concatenate([[0], np.cumsum(np.log1p(-eps/(m-1)))]); k = np.arange(1, M0+1.0)
    assert np.all(lc <= -eps*np.log(k)+1e-12)                             # 0 < c_m <= m^(-eps)
    row = []
    for dl in (1e-6, 1e-20, 1e-60, 1e-200):
        lr = log1p(-dl); b = np.concatenate([[0], np.exp(lc+k*lr)]); s1 = np.sum((k-.5)*np.diff(b)**2)
        x = np.linspace(log(M0), max(log(M0)+1, log(60/dl)), 400001); mm = np.exp(x)
        f = mm*np.exp(-2*eps*x-2*dl*mm)/gamma(1-eps)**2*(eps/mm+dl)**2*mm
        row.append((s1+np.sum((f[1:]+f[:-1])/2)*(x[1]-x[0]))/np.exp(2*lr))
    print("4. eps = %.3f: ratio at 1-r = 1e-6, 1e-20, 1e-60, 1e-200: %s;  bound for r -> 1: %.4f" % (
        eps, "  ".join("%.4f" % v for v in row), .5+3*eps**2*(1+1/(2*eps))))
