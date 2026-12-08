"""Independent numerical spot checks for paper audit 2 (evidence only; no proof depends on them).

Run: OMP_NUM_THREADS=1 nice -n 10 python3 audit2_checks.py   (writes audit2_checks.txt next to this file)
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import time
import numpy as np
import mpmath as mp
from scipy import special, integrate

T0 = time.time()
OUT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit2_checks.txt"), "w")


def say(s=""):
    print(s, flush=True)
    OUT.write(s + "\n")
    OUT.flush()


def arc_params(delta):
    a = mp.cos(3 * delta / 4)
    rho = mp.sin(3 * delta / 4)
    c = mp.cos(delta / 4)
    return a, rho, c


def moments(delta, K, nodes=600):
    """m_k = int e^{ik theta} d mu_a, k = 0..K, via theta = pi + psi, sin(psi/2) = rho sin(phi) (trapezoid, full period)."""
    a, rho, c = arc_params(delta)
    m = [mp.mpc(0)] * (K + 1)
    for j in range(nodes):
        phi = 2 * mp.pi * j / nodes
        sp = mp.sin(phi)
        s2 = 1 - rho**2 * sp**2
        dens = rho**2 * mp.cos(phi)**2 / ((1 - a) * mp.pi * s2)   # d mu / d phi on [-pi/2, pi/2]
        psi = 2 * mp.asin(rho * sp)
        e = mp.expj(mp.pi + psi)
        ek = mp.mpf(1)
        for k in range(K + 1):
            m[k] += ek * dens
            ek *= e
    # trapezoid on [0, 2 pi) covers [-pi/2, pi/2] twice: factor (2 pi / nodes) / 2
    return [x * (mp.pi / nodes) for x in m]


def verblunsky_from_moments(m, nmax):
    """Szego recursion from moments: <z^j, z^k> = m_{j-k} (m_{-k} = conj m_k)."""
    def mom(k):
        return m[k] if k >= 0 else mp.conj(m[-k])
    Phi = [mp.mpc(1)]
    alphas = []
    for n in range(nmax):
        zphi_1 = mp.fsum(Phi[j] * mom(j + 1) for j in range(len(Phi)))        # <z Phi_n, 1>
        nrm2 = mp.fsum(Phi[j] * mp.conj(Phi[k]) * mom(j - k) for j in range(len(Phi)) for k in range(len(Phi)))
        abar = zphi_1 / nrm2
        alphas.append(mp.conj(abar))
        star = [mp.conj(x) for x in Phi[::-1]]                                # coefficients of Phi_n^*
        new = [mp.mpc(0)] + Phi                                                # z Phi_n
        for j in range(len(star)):
            new[j] -= abar * star[j]
        Phi = new
    return alphas


def phi_formula(n, theta, a, rho):
    s = mp.sin(theta / 2)
    kap = mp.acos(mp.cos(theta / 2) / rho)
    val = mp.cos(n * kap) + mp.sin(n * kap) / mp.sin(kap) * (a * mp.cos(kap) + 1j * (1 - a) * s / rho)
    return mp.expj(n * theta / 2) * val


say("audit2_checks.py -- independent spot checks (paper audit 2)")
say("=" * 100)

# ---------------------------------------------------------------------------------------------------------------
say("(1) Lemma 4.1: mass of mu_a, Verblunsky coefficients from moments (mpmath 50 digits), GNV display mass")
for delta, dps, nal, nodes in [("0.05", 160, 12, 400), ("0.7", 50, 20, 500), ("1.9", 60, 20, 900)]:
    mp.mp.dps = dps
    delta = mp.mpf(delta)
    a, rho, c = arc_params(delta)
    m = moments(delta, 2 * nal + 1, nodes=nodes)
    al = verblunsky_from_moments(m, nal)
    err = max(abs(x + a) for x in al)
    # GNV display: sqrt(sin((th+al)/2) sin((th-al)/2)) / (2 pi sin(th/2)) on [al, 2pi-al], al = 2 arcsin a
    alg = 2 * mp.asin(a)
    f = lambda th: mp.sqrt(mp.sin((th + alg) / 2) * mp.sin((th - alg) / 2)) / (2 * mp.pi * mp.sin(th / 2))
    gnv = mp.quad(f, [alg, mp.pi, 2 * mp.pi - alg])
    say(f"  delta = {mp.nstr(delta, 4):>5} ({dps} digits): a = {mp.nstr(a, 8)}, |mass - 1| = {mp.nstr(abs(m[0] - 1), 3)}, "
        f"max_n<{nal} |alpha_n + a| = {mp.nstr(err, 3)}, |Im m_1| = {mp.nstr(abs(mp.im(m[1])), 3)}, "
        f"GNV-display mass = {mp.nstr(mp.re(gnv), 12)} vs 1 - a = {mp.nstr(1 - a, 12)}")

# ---------------------------------------------------------------------------------------------------------------
say()
say("(2) Lemma 4.5 / 4.8: formula (4.7) vs orthonormal polynomials built from the moments (Gram-Cholesky, 60 digits)")
mp.mp.dps = 60
rng = np.random.default_rng(2)
for delta in [mp.mpf("0.3"), mp.mpf("1.2"), mp.mpf("2.0")]:
    a, rho, c = arc_params(delta)
    n_max = 16
    m = moments(delta, n_max + 1, nodes=600)
    G = mp.matrix(n_max + 1, n_max + 1)
    for j in range(n_max + 1):
        for k in range(n_max + 1):
            d = j - k
            G[j, k] = m[d] if d >= 0 else mp.conj(m[-d])   # <z^j, z^k> = int z^j conj(z^k) d mu = m_{j-k}
    L = mp.cholesky(G.T)          # Hermitian; rows of inverse give orthonormal polys
    Linv = mp.inverse(L)
    maxdev = mp.mpf(0)
    for t in range(6):
        psi = (rng.uniform(-0.95, 0.95)) * float(3 * delta / 2)
        theta = mp.pi + psi
        z = mp.expj(theta)
        for n in range(n_max + 1):
            val = mp.fsum(mp.conj(Linv[n, j]) * z**j for j in range(n + 1))
            # fix phase by positivity of leading coefficient
            lead = mp.conj(Linv[n, n])
            val = val * abs(lead) / lead
            maxdev = max(maxdev, abs(abs(val) - abs(phi_formula(n, theta, a, rho))),
                         abs(val - phi_formula(n, theta, a, rho)))
    say(f"  delta = {mp.nstr(delta, 3)}: max deviation over n <= {n_max}, 6 random points of the open arc = {mp.nstr(maxdev, 3)}")

say()
say("(3) Lemma 4.8: |phi_n|^2 on the middle third vs (a) 1+P^2+Q^2 <= h(a) <= 7/3, (b)/(c) B_delta^2 (double, n < 4000)")
for delta in [1e-3, 0.2, 1.0, 1.7, 2.09]:
    a = np.cos(3 * delta / 4); rho = np.sin(3 * delta / 4); c = np.cos(delta / 4)
    psi = np.linspace(-delta / 2, delta / 2, 1501)
    th = np.pi + psi
    s = np.sin(th / 2)
    kap = np.arccos(np.cos(th / 2) / rho)
    P = a / np.tan(kap); Q = (1 - a) * s / (rho * np.sin(kap))
    n = np.arange(4000)[:, None]
    phi2 = (np.cos(n * kap) + P * np.sin(n * kap))**2 + (Q * np.sin(n * kap))**2
    lam = (1 - a) * s / (s - a)
    B2 = (1 - a) * c / (c - a)
    B2closed = 0.5 * (np.sin(3 * delta / 8) / np.sin(delta / 4))**2
    h = 1 + a**2 / 3 + 4 / 3 * (1 - a) / (1 + a)
    say(f"  delta = {delta:6.3f}: max|phi|^2 = {phi2.max():.8f}, B^2 = {B2:.8f} (closed form {B2closed:.8f}), "
        f"max(|phi|^2 - lambda_max) = {(phi2 - lam).max():.2e}, max(1+P^2+Q^2) = {(1 + P**2 + Q**2).max():.6f} <= h(a) = {h:.6f} <= 7/3")

# ---------------------------------------------------------------------------------------------------------------
say()
say("(4) Lemma 4.9, Prop. 4.10, Thm A constants on 200000 steps delta in (0, 2pi/3) (double) and mpmath spot checks")
d = np.linspace(1e-6, 2 * np.pi / 3 - 1e-9, 200000)
a = np.cos(3 * d / 4); rho = np.sin(3 * d / 4); c = np.cos(d / 4)
one_m_a = 2 * np.sin(3 * d / 8)**2                 # cancellation-free forms; identities checked below in mpmath
c2_m_a2 = np.sin(d) * np.sin(d / 2)
c_m_a = 2 * np.sin(d / 2) * np.sin(d / 4)
m_d = d / (2 * np.pi) * np.sqrt(c2_m_a2) / (one_m_a * c)
M_d = d / (2 * np.pi) * rho / one_m_a
B2 = one_m_a * c / c_m_a
Cd = np.maximum(np.sqrt(M_d / m_d), np.sqrt(B2) * (m_d * M_d)**0.25)
say(f"  min m_delta = {m_d.min():.6f} > 4 sqrt3/(3 pi^2) = {4 * np.sqrt(3) / (3 * np.pi**2):.6f}; "
    f"max M_delta = {M_d.max():.6f} < 4/(3 pi) = {4 / (3 * np.pi):.6f}")
say(f"  max (M/m)^2 = {(M_d / m_d).max()**2:.9f} < 9/8; max B^2 = {B2.max():.9f} < 9/8; "
    f"max B^2 M = {(B2 * M_d).max():.6f} < pi/(3 sqrt3) = {np.pi / (3 * np.sqrt(3)):.6f}")
say(f"  max C_delta = {Cd.max():.9f} < (9/8)^(1/4) = {(9 / 8)**0.25:.9f}; C_delta monotone decreasing on the grid: "
    f"{bool(np.all(np.diff(Cd) <= 1e-15))}")
say(f"  Thm A: (pi/sqrt3)^(1/2) = {np.sqrt(np.pi / np.sqrt(3)):.6f}; (7/3)^(1/2) (mM)^(1/4) = "
    f"{np.sqrt(7 / 3) * (4 * np.sqrt(3) / (3 * np.pi**2) * 4 / (3 * np.pi))**0.25:.6f}")
mp.mp.dps = 40
worst = 0
for dd in [mp.mpf(10)**-8, mp.mpf(10)**-5, mp.mpf("0.001"), mp.mpf("0.5"), mp.mpf("2.0943"), 2 * mp.pi / 3 - mp.mpf(10)**-12]:
    a_, rho_, c_ = arc_params(dd)
    md_ = dd / (2 * mp.pi) * mp.sqrt(c_**2 - a_**2) / ((1 - a_) * c_)
    Md_ = dd / (2 * mp.pi) * rho_ / (1 - a_)
    B2_ = (1 - a_) * c_ / (c_ - a_)
    Cd_ = max(mp.sqrt(Md_ / md_), mp.sqrt(B2_) * (md_ * Md_)**mp.mpf(0.25))
    say(f"    mpmath delta = {mp.nstr(dd, 6)}: 9/8 - (M/m)^2 = {mp.nstr(mp.mpf(9) / 8 - (Md_ / md_)**2, 4)}, "
        f"9/8 - B^2 = {mp.nstr(mp.mpf(9) / 8 - B2_, 4)}, 4/(3pi) - M = {mp.nstr(4 / (3 * mp.pi) - Md_, 4)}, "
        f"(9/8)^(1/4) - C_delta = {mp.nstr((mp.mpf(9) / 8)**mp.mpf(0.25) - Cd_, 4)}")
    y = c_**2
    id1 = abs(1 - a_**2 - (1 - y) * (4 * y - 1)**2)
    id2 = abs(c_**2 - a_**2 - 8 * y * (1 - y) * (2 * y - 1))
    id3 = abs(c_**2 - a_**2 - mp.sin(dd) * mp.sin(dd / 2))
    id4 = abs(c_ - a_ - 4 * c_ * mp.sin(dd / 4)**2)
    worst = max(worst, id1, id2, id3, id4)
say(f"  identities 1-a^2=(1-y)(4y-1)^2, c^2-a^2=8y(1-y)(2y-1)=sin(d)sin(d/2), c-a=4c sin^2(d/4): max error {mp.nstr(worst, 3)}")

# ---------------------------------------------------------------------------------------------------------------
say()
say("(5) Theorem A end to end: Gram-Schmidt of e_{j delta} in L^2(W) by quadrature in x (mpmath 120 digits), N = 24")
mp.mp.dps = 120
for delta in [mp.mpf("0.2"), mp.mpf("1.0"), mp.mpf("2.0")]:
    a, rho, c = arc_params(delta)
    N = 24
    nodes = 700
    # x = 1/2 + psi/delta, sin(psi/2) = rho sin(phi): W(x) dx = d mu_a; moments of e^{i k delta x}
    mk = [mp.mpc(0)] * N
    for j in range(nodes):
        phi = 2 * mp.pi * j / nodes
        sp = mp.sin(phi)
        dens = rho**2 * mp.cos(phi)**2 / ((1 - a) * mp.pi * (1 - rho**2 * sp**2))
        x = mp.mpf(1) / 2 + 2 * mp.asin(rho * sp) / delta
        e = mp.expj(delta * x)
        ek = mp.mpf(1)
        for k in range(N):
            mk[k] += ek * dens
            ek *= e
    mk = [v * (mp.pi / nodes) for v in mk]
    G = mp.matrix(N, N)
    for j in range(N):
        for k in range(N):
            dlt = k - j
            G[j, k] = mk[dlt] if dlt >= 0 else mp.conj(mk[-dlt])   # <e_k, e_j>_W
    L = mp.cholesky(G.T)
    Linv = mp.inverse(L)
    xs = [mp.mpf(i) / 400 for i in range(401)]
    sup = 0
    for x in xs:
        ex = [mp.expj(j * delta * x) for j in range(N)]
        for n in range(N):
            sup = max(sup, abs(mp.fsum(Linv[n, j] * ex[j] for j in range(n + 1))))
    m_d = delta / (2 * mp.pi) * mp.sqrt(c**2 - a**2) / ((1 - a) * c)
    M_d = delta / (2 * mp.pi) * rho / (1 - a)
    B = mp.sqrt((1 - a) * c / (c - a))
    # weight extrema from the formula of W on a fine grid of 3I and of I
    def W(x):
        psi = delta * (x - mp.mpf(1) / 2)
        s = mp.cos(psi / 2)
        return delta / (2 * mp.pi) * mp.sqrt(max(s**2 - a**2, 0)) / ((1 - a) * s)
    Wmax = max(W(mp.mpf(-1) + 3 * mp.mpf(i) / 3000) for i in range(1, 3000))
    WminI = min(W(mp.mpf(i) / 1000) for i in range(1001))
    Ceff = max(mp.sqrt(Wmax / WminI), sup * (WminI * Wmax)**mp.mpf(0.25))
    say(f"  delta = {mp.nstr(delta, 3)}: sup_I |GS basis| = {mp.nstr(sup, 8)} <= B_delta = {mp.nstr(B, 8)}; "
        f"grid max W = {mp.nstr(Wmax, 7)} (M_delta {mp.nstr(M_d, 7)}), grid min_I W = {mp.nstr(WminI, 7)} (m_delta {mp.nstr(m_d, 7)}); "
        f"rescaled constant {mp.nstr(Ceff, 7)} < (9/8)^(1/4)")

# ---------------------------------------------------------------------------------------------------------------
say()
say("(6) Theorem B: Loewdin bases for gamma_0-separated sets (double precision)")
g0 = np.pi * np.sqrt(32 / 27)
rng = np.random.default_rng(7)


def lowdin_sup(xi, xgrid):
    D = xi[None, :] - xi[:, None]            # xi_k - xi_j
    with np.errstate(invalid="ignore", divide="ignore"):
        sinc = np.where(D == 0, 1.0, np.sin(0.75 * D) / (0.75 * D))
    G = np.exp(0.5j * D) * sinc**2
    E = G - np.eye(len(xi))
    colsum = np.abs(E).sum(axis=0).max()
    w, V = np.linalg.eigh(G)
    A = (V * w**-0.5) @ V.conj().T
    vals = np.exp(1j * np.outer(xgrid, xi)) @ A
    return colsum, np.abs(vals).max(), np.abs(A).sum(axis=0).max(), w.min()


xg = np.linspace(0, 1, 801)
for name, xi in [("progression step gamma_0, N=500", g0 * np.arange(500)),
                 ("gaps gamma_0 or gamma_0+0.37 at random, N=400", np.cumsum(np.r_[0, g0 + 0.37 * rng.integers(0, 2, 399)])),
                 ("gaps uniform in [gamma_0, 2 gamma_0], N=400", np.cumsum(np.r_[0, rng.uniform(g0, 2 * g0, 399)]))]:
    cs, sup, An, lmin = lowdin_sup(xi, xg)
    say(f"  {name}: max column sum {cs:.4f} (<= 1/2), ||G^-1/2||_1->1 = {An:.4f} (<= 2^1/2), lambda_min {lmin:.4f}, "
        f"sup_I |u| = {sup:.4f} (<= 2^1/2); rescaled sup {sup * (4 / 9 * 2 / 3)**0.25:.4f}")

# ---------------------------------------------------------------------------------------------------------------
say()
say("(7) Theorem C: (5.3) vs quadrature; Watson; constants; end-to-end test with unequal clusters at gap 4.6 n_*^2")


def cross_formula(k, l, D):
    Lam = 1.5 * D
    mu = min(k, l)
    s = 0
    for j in range(mu + 1):
        mj = abs(k - l) + 2 * j
        s += (1j)**mj * (mj + 1) * special.jv(mj + 1, Lam)
    return np.exp(0.5j * D) * 2 / Lam * s


def cross_quad(k, l, D):
    f = lambda ph, part: (np.exp(1j * D * (3 * np.cos(ph) + 1) / 2) * np.sin((k + 1) * ph) * np.sin((l + 1) * ph)
                          * 2 / np.pi)
    re = integrate.quad(lambda p: f(p, 0).real, 0, np.pi, limit=400, epsabs=1e-14)[0]
    im = integrate.quad(lambda p: f(p, 0).imag, 0, np.pi, limit=400, epsabs=1e-14)[0]
    return re + 1j * im


dev = max(abs(cross_formula(k, l, D) - cross_quad(k, l, D))
          for (k, l, D) in [(0, 3, 2.5), (5, 1, -11.0), (6, 6, 33.3), (3, 9, 120.0), (14, 2, 0.7)])
say(f"  (5.3) vs scipy quadrature at 5 parameter triples: max deviation {dev:.2e}")
worst_w = 0
mono = True
for nu in [0.5, 1, 2, 3, 7, 15, 40, 100]:
    x = nu * (1 + np.logspace(-6, 1, 3000))
    val = np.pi / 2 * np.sqrt(x**2 - nu**2) * (special.jv(nu, x)**2 + special.yv(nu, x)**2)
    worst_w = max(worst_w, val.max())
    mono &= bool(np.all(np.diff(val) > -1e-12))
say(f"  Watson (scipy): max (pi/2)(x^2-nu^2)^(1/2)(J^2+Y^2) over nu in {{0.5,...,100}}, x in (nu, 11 nu] = {worst_w:.12f}; "
    f"increasing: {mono}")
mp.mp.dps = 40
big = []
for nu in [mp.mpf("0.5"), mp.mpf(1), mp.mpf(7), mp.mpf(100)]:
    vals = []
    for x in [11 * nu, 100 * nu, 1000 * nu, 10000 * nu]:
        vals.append(mp.pi / 2 * mp.sqrt(x**2 - nu**2) * (mp.besselj(nu, x)**2 + mp.bessely(nu, x)**2))
    big.append(max(vals))
    assert all(vals[i] < vals[i + 1] for i in range(3))
say(f"  Watson (mpmath, 40 digits, x = 11, 100, 1000, 10^4 times nu): max value 1 - {mp.nstr(1 - max(big), 4)}, increasing along x")
KW = np.sqrt(2 / np.pi) * (4 / 3)**0.25
r = 0
for nu in range(1, 301):
    x = np.linspace(2 * nu, 2 * nu + 400, 20001)
    r = max(r, (np.abs(special.jv(nu, x)) * np.sqrt(x)).max() / KW)
say(f"  K_W = {KW:.10f}; max over integers 1<=nu<=300, 2nu<=x<=2nu+400 of |J_nu(x)| x^(1/2)/K_W = {r:.6f}")
mp.mp.dps = 30
const = 4 * mp.sqrt(2 / mp.pi) * (mp.mpf(4) / 3)**mp.mpf(0.25) * mp.zeta(1.5) * (mp.mpf(2) / 3)**mp.mpf(1.5)
constL = 4 * mp.mpf("0.7857468704") * mp.zeta(mp.mpf(4) / 3) * (mp.mpf(2) / 3)**(mp.mpf(4) / 3)
say(f"  4 K_W zeta(3/2)(2/3)^(3/2) = {mp.nstr(const, 10)}; / 4.6^(3/2) = {mp.nstr(const / mp.mpf('4.6')**1.5, 10)}; "
    f"4 c_L zeta(4/3)(2/3)^(4/3) = {mp.nstr(constL, 10)}; / 7^(4/3) = {mp.nstr(constL / mp.mpf(7)**(mp.mpf(4) / 3), 10)}")
say(f"  zeta(3/2) = {mp.nstr(mp.zeta(1.5), 10)}, (2/3)^(3/2) = {mp.nstr((mp.mpf(2)/3)**1.5, 10)}, 4.6^(3/2) = {mp.nstr(mp.mpf('4.6')**1.5, 10)}")

xg = np.linspace(0, 1, 1201)
tg = (2 * xg - 1) / 3
for sizes, extra in [([5, 1, 3, 5, 2, 4], [0, 0, 0, 0, 0]), ([7, 7, 1, 7], [0, 0.31, 0]), ([4, 2, 4, 1, 3, 4, 4], [0.5, 0, 1.2, 0, 0, 3.0])]:
    ns = max(sizes)
    g = 4.6 * ns**2
    eta = np.cumsum(np.r_[0.0, g * (1 + np.array(extra))])
    idx = [(i, k) for i, n in enumerate(sizes) for k in range(n)]
    Nn = len(idx)
    X = np.zeros((Nn, Nn), complex)
    for p, (i, k) in enumerate(idx):
        for q, (i2, l) in enumerate(idx):
            if i != i2:
                X[p, q] = cross_formula(k, l, eta[i2] - eta[i])     # <u_l^{(i2)}, u_k^{(i)}>
    colsum = np.abs(X).sum(axis=0).max()
    G = np.eye(Nn) + X
    w, V = np.linalg.eigh(G)
    A = (V * w**-0.5) @ V.conj().T
    phi = np.arccos(tg)
    F = np.zeros((len(xg), Nn), complex)
    for p, (i, k) in enumerate(idx):
        F[:, p] = np.exp(1j * eta[i] * xg) * np.sin((k + 1) * phi) / np.sin(phi)
    sup = np.abs(F @ A).max()
    # check one cross entry by direct quadrature
    i0 = next(p for p, (i, k) in enumerate(idx) if i == 1)
    qchk = abs(X[0, i0] - cross_quad(idx[0][1], idx[i0][1], eta[idx[i0][0]] - eta[idx[0][0]]))
    m, M = 8 * np.sqrt(2) / (9 * np.pi), 4 / (3 * np.pi)
    say(f"  sizes {sizes}, n_* = {ns}, gaps >= 4.6 n_*^2: column-sum norm {colsum:.4f} (bound 0.4944), "
        f"sup_I |u| = {sup:.4f} (<= 1.5), final C = {max((M / m)**0.5, sup * (m * M)**0.25):.6f}; quad check {qchk:.1e}")

# ---------------------------------------------------------------------------------------------------------------
say()
say("(8) Prop. 3.1 (Legendre on 3I): sup over n < 3000, x in I of |u_n| vs (sqrt2/pi)^(1/2)")
t = np.linspace(-1 / 3, 1 / 3, 2001)
P0, P1 = np.ones_like(t), t.copy()
best = (1 / 3)**0.5
for n in range(1, 3000):
    best = max(best, np.sqrt((2 * n + 1) / 3) * np.abs(P1).max())
    P0, P1 = P1, ((2 * n + 1) * t * P1 - n * P0) / (n + 1)
say(f"  sup = {best:.10f} < (sqrt2/pi)^(1/2) = {(np.sqrt(2) / np.pi)**0.5:.10f} < 0.671")

say()
say("(9) Remark 6.1 / (1.1): K_{1_{3I}}(x,x) <= N on I for random sets (mpmath 80 digits)")
mp.mp.dps = 80
rng = np.random.default_rng(11)
for N in [6, 12]:
    xi = np.sort(rng.uniform(0, 3 * N, N))
    X = [mp.mpf(float(v)) for v in xi]
    G = mp.matrix(N, N)
    for j in range(N):
        for k in range(N):
            t_ = X[k] - X[j]
            G[j, k] = mp.mpf(3) if j == k else (mp.expj(2 * t_) - mp.expj(-t_)) / (1j * t_)
    Gi = mp.inverse(G)
    worstK = 0
    for x in [mp.mpf(i) / 50 for i in range(51)]:
        e = mp.matrix([mp.expj(X[j] * x) for j in range(N)])
        K = mp.re((e.H * Gi.T * e)[0])
        worstK = max(worstK, K / N)
    say(f"  N = {N}: max_I K(x,x)/N = {mp.nstr(worstK, 6)} (<= 1)")

say()
say(f"total time {time.time() - T0:.1f} s")
