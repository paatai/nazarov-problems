"""Independent numerical spot checks (paper audit 2).

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 spot_checks.py > spot_checks_output.txt
No result of the paper depends on this script.
"""
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np

mp.mp.dps = 30
rng = np.random.default_rng(20261208)


def kappa(a):
    return mp.log((2 + a) / (1 - a)) / mp.log((4 - a) / (2 + a))


def a_of(tau):
    return 8 * tau / (1 + 2 * tau)


print("== 1. One-scale constant (Proposition 4.3, Remark 4.4) ==")
# Analytic chain of the proof, re-checked in exact rationals / interval arithmetic.
amax = Fr(4, 33)
assert a_of(Fr(1, 64)) == amax
assert 1 / (1 - amax) == Fr(33, 29) and 1 / (4 - amax) == Fr(33, 128)
assert Fr(1, 2) + Fr(33, 29) == Fr(95, 58) and Fr(33, 128) + Fr(1, 2) == Fr(97, 128)
lo = mp.iv.log(2) - mp.iv.mpf(97) / 128 * mp.iv.mpf(4) / 33
print("log2 - (97/128)(4/33) in", lo, ">= 0.6012:", lo.a >= mp.mpf("0.6012"))
c = (Fr(95, 58) + Fr(97, 128)) / Fr(6012, 10000)
print("(95/58+97/128)/0.6012 =", float(c), "< 3.99:", c < Fr(399, 100), "; 8*3.99 =", 8 * 3.99)
# Monotone bracketing: kappa(a(.)) is increasing, so kappa(a(t_{i+1})) <= 1+32 t_i on every
# cell [t_i, t_{i+1}] proves kappa(a(t)) <= 1+32t on [t_0, 1/64].
t = [mp.mpf(1) / 64]
while t[-1] > mp.mpf("1e-7"):
    t.append(t[-1] / mp.mpf("1.002"))
t = t[::-1]
bad = sum(1 for i in range(len(t) - 1) if kappa(a_of(t[i + 1])) > 1 + 32 * t[i])
print("bracketing cells on [%.1e, 1/64]: %d, violations: %d" % (float(t[0]), len(t) - 1, bad))
ratios = [(kappa(a_of(x)) - 1) / x for x in t]
print("ratio (kappa(a(tau))-1)/tau: min %.6f at tau=%.2e, max %.6f at tau=%.6f"
      % (float(min(ratios)), float(t[ratios.index(min(ratios))]),
         float(max(ratios)), float(t[ratios.index(max(ratios))])))
print("increasing in tau on the grid:", all(ratios[i] <= ratios[i + 1] for i in range(len(ratios) - 1)))
print("limit tau->0: 18/log2 = %.6f ; with 16 tau: 36/log2 = %.6f" % (18 / mp.log(2), 36 / mp.log(2)))
grid_a = [mp.mpf(k) / 8000 for k in range(1001)]
print("kappa increasing on [0,1/8]:", all(kappa(grid_a[i]) < kappa(grid_a[i + 1]) for i in range(1000)))
print("32/log2 = %.5f < 47 ; 47*4/3 = %.4f < 63" % (32 / mp.log(2), 47 * 4 / 3.0))


def ift_graph(F, gradF, x0, nu, rho, n_r=60, n_th=120):
    """Lemma 4.6 construction: rotate so that Q e_d = nu, solve F(x0+Q(xi,zeta))=0 for zeta=G(xi)
    on the disc |xi|<rho by bisection, and return max |grad G| over a polar grid (IFT formula),
    a finite-difference Lipschitz estimate, and the fraction of sign mismatches between
    F(x0+Q eta) and zeta-G(xi) for random eta in B(0,rho)."""
    e1 = np.array([nu[2], 0.0, -nu[0]])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(nu, e1)
    Q = np.column_stack([e1, e2, nu])
    assert abs(np.linalg.det(Q) - 1) < 1e-12

    def Ft(xi, zeta):
        eta = np.stack([xi[..., 0], xi[..., 1], zeta], axis=-1)
        return F(x0 + eta @ Q.T)

    def G(xi):
        lo_, hi_ = -rho * np.ones(xi.shape[:-1]), rho * np.ones(xi.shape[:-1])
        assert np.all(Ft(xi, lo_) < 0) and np.all(Ft(xi, hi_) > 0)
        for _ in range(70):
            mid = (lo_ + hi_) / 2
            pos = Ft(xi, mid) > 0
            hi_ = np.where(pos, mid, hi_)
            lo_ = np.where(pos, lo_, mid)
        return (lo_ + hi_) / 2

    r = rho * (np.arange(1, n_r + 1) / n_r) * 0.999
    th = np.linspace(0, 2 * np.pi, n_th, endpoint=False)
    R_, TH = np.meshgrid(r, th, indexing="ij")
    xi = np.stack([R_ * np.cos(TH), R_ * np.sin(TH)], axis=-1)
    g = G(xi)
    y = x0 + np.stack([xi[..., 0], xi[..., 1], g], axis=-1) @ Q.T
    gt = gradF(y) @ Q
    gradG = -gt[..., :2] / gt[..., 2:3]
    lip_ift = np.max(np.linalg.norm(gradG, axis=-1))
    fd = np.abs(np.diff(g, axis=0)) / np.diff(r)[:, None]
    lip_fd = fd.max()
    m = 100000
    eta = rng.normal(size=(m, 3))
    eta *= (rho * rng.random(m) ** (1 / 3) / np.linalg.norm(eta, axis=1))[:, None]
    gs = G(eta[:, :2])
    s1 = F(x0 + eta @ Q.T) > 0
    s2 = eta[:, 2] > gs
    return lip_ift, lip_fd, np.mean(s1 != s2), np.max(np.abs(g))


print("\n== 2. Lemma 4.6 on circular cones {y3 > a|y'|} at x0=(1,0,a) ==")
for a in [-4.0, -1.0, -0.25, 0.5, 3.0]:
    def F(y, a=a):
        return y[..., 2] - a * np.hypot(y[..., 0], y[..., 1])

    def gradF(y, a=a):
        rr = np.hypot(y[..., 0], y[..., 1])
        return np.stack([-a * y[..., 0] / rr, -a * y[..., 1] / rr, np.ones_like(rr)], axis=-1)

    def omega(s, a=a):
        return abs(a) * np.sqrt(2 - 2 * np.sqrt(1 - s * s))

    s_star = np.sqrt(1 - (1 - (0.2 / abs(a)) ** 2 / 2) ** 2)
    tt = s_star / 25
    x0 = np.array([1.0, 0.0, a])
    nu = np.array([-a, 0.0, 1.0]) / np.sqrt(1 + a * a)
    yy = x0 + 25 * tt * rng.random((200000, 1)) ** (1 / 3) * (lambda v: v / np.linalg.norm(v, axis=1)[:, None])(
        rng.normal(size=(200000, 3)))
    w_emp = np.max(np.linalg.norm(gradF(yy) - gradF(x0[None, :])[0], axis=-1))
    lip_ift, lip_fd, mism, gmax = ift_graph(F, gradF, x0, nu, 17 * tt)
    print("a=%5.2f t=%.5f omega(25t)=%.4f (empirical sup %.4f)  Lip(G): IFT %.4f, FD %.4f  <= (4/3)omega=%.4f: %s"
          "  sign mismatches %.1e" % (a, tt, omega(25 * tt), w_emp, lip_ift, lip_fd, 4 / 3 * omega(25 * tt),
                                       max(lip_ift, lip_fd) <= 4 / 3 * omega(25 * tt), mism))

print("\n== 3. Spiral cone of Proposition D: psi = 0.3 + 0.5 cos + 0.2 sin(2.), beta = 1.5 ==")
beta = 1.5


def psi(p):
    return 0.3 + 0.5 * np.cos(p) + 0.2 * np.sin(2 * p)


def dpsi(p):
    return -0.5 * np.sin(p) + 0.4 * np.cos(2 * p)


def g2(yp):
    r = np.hypot(yp[..., 0], yp[..., 1])
    th = np.arctan2(yp[..., 1], yp[..., 0])
    return r * psi(th - beta * np.log(r))


def grad_g2(yp):
    r = np.hypot(yp[..., 0], yp[..., 1])
    th = np.arctan2(yp[..., 1], yp[..., 0])
    ph = th - beta * np.log(r)
    gr, gth = psi(ph) - beta * dpsi(ph), dpsi(ph)
    c_, s_ = np.cos(th), np.sin(th)
    return np.stack([gr * c_ - gth * s_, gr * s_ + gth * c_], axis=-1)


def rot(al, yp):
    c_, s_ = np.cos(al), np.sin(al)
    return np.stack([c_ * yp[..., 0] - s_ * yp[..., 1], s_ * yp[..., 0] + c_ * yp[..., 1]], axis=-1)


yp = rng.normal(size=(10000, 2))
sv = np.exp(rng.uniform(-3, 3, size=10000))
err = np.max(np.abs(g2(sv[:, None] * rot(beta * np.log(sv), yp)) - sv * g2(yp)))
print("max |g(s R_{beta log s} y') - s g(y')| = %.2e" % err)
print("max |g(2y') - 2g(y')| = %.3f (not 1-homogeneous)" % np.max(np.abs(g2(2 * yp) - 2 * g2(yp))))
s_per = np.exp(2 * np.pi / beta)
print("dilation by e^(2pi/beta)=%.3f: max |g(sy')-s g(y')| = %.2e" % (s_per, np.max(np.abs(g2(s_per * yp) - s_per * g2(yp)))))
ph = np.linspace(0, 2 * np.pi, 200001)
L = np.max(np.hypot(psi(ph) - beta * dpsi(ph), dpsi(ph)))
mu = 1 / np.sqrt(1 + L * L)
pts = rng.uniform(-2, 2, size=(400000, 2))
rad = np.hypot(pts[:, 0], pts[:, 1])
pts = pts[(rad >= mu / 2) & (rad <= 2)]
hstep = 1e-5
Hx = (grad_g2(pts + [hstep, 0]) - grad_g2(pts - [hstep, 0])) / (2 * hstep)
Hy = (grad_g2(pts + [0, hstep]) - grad_g2(pts - [0, hstep])) / (2 * hstep)
C2 = 1.1 * np.max(np.sqrt(np.sum(Hx ** 2 + Hy ** 2, axis=-1)))
c1 = 0.99 * min(1 / 32, mu / 50, 3 / (6400 * C2))
C = 100 / 3 * C2
print("L = %.4f, mu = %.4f, C2 (1.1 x max Frobenius) = %.4f, c1 = %.3e, C = %.3f, C*c1 = %.5f < 1/64: %s"
      % (L, mu, C2, c1, C, C * c1, C * c1 < 1 / 64))


def F3(y):
    return y[..., 2] - g2(y[..., :2])


def gradF3(y):
    gg = grad_g2(y[..., :2])
    return np.stack([-gg[..., 0], -gg[..., 1], np.ones(y.shape[:-1])], axis=-1)


for th0 in [0.0, 1.0, 2.5, 4.0]:
    lo_, hi_ = mu, 1.0
    for _ in range(80):
        mid = (lo_ + hi_) / 2
        val = mid * mid * (1 + psi(th0 - beta * np.log(mid)) ** 2) - 1
        lo_, hi_ = (lo_, mid) if val > 0 else (mid, hi_)
    r0 = (lo_ + hi_) / 2
    pp = r0 * np.array([np.cos(th0), np.sin(th0)])
    x0 = np.array([pp[0], pp[1], g2(pp)])
    gp = grad_g2(pp)
    nu = np.array([-gp[0], -gp[1], 1.0]) / np.sqrt(1 + gp @ gp)
    for rho in [c1, c1 / 8]:
        lip_ift, lip_fd, mism, _ = ift_graph(F3, gradF3, x0, nu, 17 * rho, n_r=40, n_th=90)
        print("theta0=%.1f |p|=%.6f rho=%.2e: Lip(G) IFT %.2e FD %.2e <= C rho = %.2e: %s, mismatches %.1e"
              % (th0, np.linalg.norm(x0), rho, lip_ift, lip_fd, C * rho, max(lip_ift, lip_fd) <= C * rho, mism))

print("\n== 4. Theorem C: reflection R(y) = (y1, 2f(y1) - y2) ==")
fp = rng.uniform(-50, 50, size=100000)
worst = 0.0
for f1 in fp[:20000]:
    M = np.array([[1.0, 0.0], [2 * f1, -1.0]])
    sn = np.linalg.svd(M, compute_uv=False)
    worst = max(worst, abs(sn[0] ** 2 - (abs(f1) + np.sqrt(1 + f1 * f1)) ** 2) / sn[0] ** 2,
                abs(abs(np.linalg.det(M)) - 1))
print("max rel. error of ||DR||^2 = (|f'|+sqrt(1+f'^2))^2 and | |det DR| - 1 |: %.1e" % worst)
lam = rng.uniform(0.1, 10, size=2000)
ang = rng.uniform(0, 2 * np.pi, size=2000)
ok = True
for l_, a_, f1 in zip(lam, ang, fp[:2000]):
    DF = l_ * np.array([[np.cos(a_), -np.sin(a_)], [np.sin(a_), np.cos(a_)]])
    Dc = np.diag([1.0, -1.0])
    DR = np.array([[1.0, 0.0], [2 * f1, -1.0]])
    Dt = DR @ DF @ Dc
    Lf = abs(f1)
    ok &= np.linalg.norm(Dt, 2) ** 2 <= (Lf + np.sqrt(1 + Lf * Lf)) ** 2 * abs(np.linalg.det(Dt)) * (1 + 1e-9)
print("|D(R o F o c)|^2 <= K_L J for conformal F (2000 samples):", bool(ok))

print("\n== 5. Corollary 4.8 integrals (rho0 = 1) ==")
for r in [mp.mpf("1e-3"), mp.mpf("1e-8")]:
    c_, gam, t0 = mp.mpf("0.01"), mp.mpf("0.4"), mp.mpf("0.012")
    i1 = mp.quad(lambda x: t0 / x, [r, 1])
    i2 = mp.quad(lambda x: c_ / mp.log(mp.e / x) / x, [r, 1])
    i3 = mp.quad(lambda x: c_ * mp.log(mp.e / x) ** (-gam) / x, [r, 1])
    print("r=%s: (i) %.10f vs %.10f, (ii) %.10f vs %.10f, (iii) %.10f vs %.10f" % (
        mp.nstr(r, 3), i1, t0 * mp.log(1 / r), i2, c_ * mp.log(mp.log(mp.e / r)),
        i3, c_ / (1 - gam) * (mp.log(mp.e / r) ** (1 - gam) - 1)))

print("\n== 6. Ball inclusions and numerical side conditions ==")
print("Lemma 4.6: 17*sqrt2 = %.4f < 25; R/4 + 25*(3R/100) = R" % (17 * np.sqrt(2)))
print("Prop 5.1 (B2b): 1 + 17*c1/2 <= 1 + 17/64 = %.4f < 2" % (1 + 17 / 64))
print("Theorem A (ii): 1/4 + 1/8 + 17/512 = %.5f < 1" % (1 / 4 + 1 / 8 + 17 / 512))
print("Prop 4.3: |x1|+sigma < a rho + 4 rho < 5 rho; |x1 - z_n| + sigma < rho/8 + 4 rho < 8 rho;"
      " 8 - 2/64 = %.4f > 48/64 = %.4f" % (8 - 2 / 64, 48 / 64))
print("Lemma 8.1(c): 25*c1 <= mu/2 and 1 + 25/32 = %.4f < 2; 25*C2*c1 < 75/6400 = %.4f <= 1/4" % (1 + 25 / 32, 75 / 6400))
