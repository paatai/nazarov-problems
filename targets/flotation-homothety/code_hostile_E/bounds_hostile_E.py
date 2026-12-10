"""Hostile audit E, check 2: the inequalities of Lemma E.2(b)-(c), Theorem E.3, and the kernels of Proposition E.4.

Part A. For trigonometric f (pi-periodic, scaled to d3 = ||f||_{C^3} = a0+a1+a2+a3 = 0.01) and lambda down to 0.005:
  max|T|, max|tau''|, max|B'|, max|B''| over both endpoints against the bounds of Lemma E.2(b)-(c), and
  ||N'''|| (closed formula (I)+(II)+(III), checked in identity_hostile_E.py) against
  (K1 d1 d3 + K2 d2^2)/lam + K3 d1 d3 (Theorem E.3).  The constants are my own enclosures (constants_hostile_E.py).
Part B. Proposition E.4, kappa = 0.091:
  (1) the kernel of k -> max(0, 1 - |k| beta0/a) is >= 0 also for non-integer a/beta0 (Step 2);
  (2) true C(T) norms of T_0, T_2 (L^1 norm of the periodic kernel, FFT) versus Carlson (||phi|| ||phi'||)^{1/2}
      and the certified (n_a n_b)^{1/4};
  (3) single-frequency lower bounds max_{|k|>N0} 1/|m_k|.
Evidence only.
"""
import numpy as np

rng = np.random.default_rng(20261210)

# ---------------------------------------------------------------- constants (upper bounds from constants_hostile_E.py)
lam0, eta0 = 0.4, 0.01
rho_m, rho_p = 1 - eta0, 1 + eta0
h_p = 1 + eta0
Cp = lam0 * h_p + eta0
Sm = np.sqrt(1 - Cp ** 2)
dbar, c_tau = 0.0155352888, 1.144409176
K1, K2, K3 = 3.725158772, 4.162504183, 5.505865303


class Trig:
    """f(beta) = sum a_k cos k beta + b_k sin k beta (no constant term); h = 1 + f."""

    def __init__(self, ks, a, b):
        self.k = np.asarray(ks, float)
        self.a = np.asarray(a, float)
        self.b = np.asarray(b, float)

    def f(self, x, n=0):
        x = np.asarray(x, float)
        out = np.zeros(x.shape)
        kn = self.k ** n
        ph = n % 4
        # chunk over modes to bound memory
        for j0 in range(0, len(self.k), 64):
            k = self.k[j0:j0 + 64, None]
            a = (self.a[j0:j0 + 64] * kn[j0:j0 + 64])[:, None]
            b = (self.b[j0:j0 + 64] * kn[j0:j0 + 64])[:, None]
            c, s = np.cos(k * x[None, :]), np.sin(k * x[None, :])
            if ph == 0:
                out += (a * c + b * s).sum(0)
            elif ph == 1:
                out += (-a * s + b * c).sum(0)
            elif ph == 2:
                out += (-a * c - b * s).sum(0)
            else:
                out += (a * s - b * c).sum(0)
        return out

    def scale_to(self, d3, M):
        x = np.linspace(0, 2 * np.pi, M, endpoint=False)
        a = np.array([np.max(np.abs(self.f(x, j))) for j in range(4)])
        s = d3 / a.sum()
        self.a *= s
        self.b *= s
        return a * s


def beta_plus(F, th, u, iters=8):
    """Newton from the disc value theta + arccos(u); valid under (SA) (S >= S_-, rho >= rho_-)."""
    beta = th + np.arccos(np.clip(u, -1, 1))
    for _ in range(iters):
        al = beta - th
        G = (1 + F.f(beta)) * np.cos(al) - F.f(beta, 1) * np.sin(al) - u
        Gp = -(1 + F.f(beta) + F.f(beta, 2)) * np.sin(al)
        beta = beta - G / Gp
    return beta


def endpoint_data(F, lam, th):
    """N''' by the closed formula and the endpoint quantities of Lemma E.2."""
    b0 = np.arcsin(lam)
    f = F.f
    h = 1 + f(th)
    res = dict(T=0.0, tau2=0.0, B1=0.0, B2=0.0)
    ellv = np.zeros_like(th); ell1 = np.zeros_like(th); ell2 = np.zeros_like(th)
    II = np.zeros_like(th); III = np.zeros_like(th)
    for eps in (+1, -1):
        ue, ue1, ue2 = eps * lam * h, eps * lam * f(th, 1), eps * lam * f(th, 2)
        tau = beta_plus(F, th, ue)
        al = tau - th
        C, S = np.cos(al), np.sin(al)
        f0, f1, f2, f3 = (f(tau, j) for j in range(4))
        rho_t = 1 + f0 + f2
        rho1_t = f1 + f3
        B = (1 + f0) * S + f1 * C
        taup = (B - ue1) / (rho_t * S)
        T = (f1 * C - f2 * S - ue1) / (rho_t * S)
        tau2 = (f2 * C - f3 * taup * S - f1 * S * T - ue2 - T * (rho1_t * taup * S + rho_t * C * T)) / (rho_t * S)
        B1 = (f1 - ue1 * C) / S
        B2 = (f2 * taup - ue2 * C + ue1 * S * T) / S - (f1 - ue1 * C) * C * T / S ** 2
        res['T'] = max(res['T'], np.max(np.abs(T)))
        res['tau2'] = max(res['tau2'], np.max(np.abs(tau2)))
        res['B1'] = max(res['B1'], np.max(np.abs(B1)))
        res['B2'] = max(res['B2'], np.max(np.abs(B2)))
        ellv += B; ell1 += B1; ell2 += B2
        sgn = -eps
        tau0 = th + np.pi / 2 - eps * b0
        q1 = 2 * f1 * (f0 + f2)
        q2 = 2 * f0 * f2 + 2 * f2 ** 2 + 2 * f1 ** 2 + 2 * f1 * f3
        II += sgn * (f2 * taup ** 2 - f(tau0, 2) + f1 * tau2) / (2 * lam)
        III += sgn * (q2 * taup ** 2 + q1 * tau2) / (4 * lam)
    I_ = 0.5 * ell2 * f(th, 1) + ell1 * f(th, 2) + 0.5 * (ellv - 2 * np.cos(b0)) * f(th, 3)
    res['N3'] = np.max(np.abs(I_ + II + III))
    return res


def even_near(x):
    k = int(round(x / 2.0)) * 2
    return max(k, 4)


def family(name, lam):
    if name == "low 4..12 random":
        ks = [4, 6, 8, 10, 12]
        return Trig(ks, rng.normal(size=5) / np.array(ks) ** 3, rng.normal(size=5) / np.array(ks) ** 3)
    if name == "mode 4 + mode ~1/lam":
        k = even_near(1 / lam)
        return Trig([4, k], [1.0, 0.0], [0.0, 3.0 / k ** 3])
    if name == "pair ~1/lam":
        k = even_near(1 / lam)
        return Trig([k, k + 4], [1.0, 0.0], [0.3, 1.0])
    if name == "pair ~3/lam":
        k = even_near(3 / lam)
        return Trig([k, k + 6], [1.0, 0.5], [0.0, 1.0])
    if name == "mode 2 + mode ~1/lam (no (N))":
        k = even_near(1 / lam)
        return Trig([2, k], [1.0, 0.0], [0.0, 8.0 / k ** 3])
    if name == "big d1 (mode 2) + high mode ~2/lam":
        k = even_near(2 / lam)
        return Trig([2, k], [1.0, 1.0 / k ** 3], [0.0, 0.0])
    if name == "broadband 4..3/lam":
        kmax = even_near(3 / lam)
        ks = np.unique(np.concatenate([np.arange(4, min(kmax, 40) + 1, 2),
                                       2 * rng.integers(2, kmax // 2 + 1, size=30)]))
        amp = rng.normal(size=(2, len(ks))) / ks ** 2.5
        return Trig(ks, amp[0], amp[1])
    raise KeyError(name)


fams = ["low 4..12 random", "mode 4 + mode ~1/lam", "pair ~1/lam", "pair ~3/lam",
        "mode 2 + mode ~1/lam (no (N))", "big d1 (mode 2) + high mode ~2/lam", "broadband 4..3/lam"]
lams = [0.4, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005]

print("Part A: Lemma E.2(b)-(c) and Theorem E.3 on families with d3 = 0.01 (ratios to the proved bounds)")
print(f"{'family':38s} {'lam':>6s} {'T':>6s} {'tau2':>6s} {'B1':>6s} {'B2':>6s} {'E.3':>6s} {'N3/((d1d3+d2^2)/lam)':>22s}")
worst = dict(T=0, tau2=0, B1=0, B2=0, E3=0, simple=0)
for nm in fams:
    for lam in lams:
        F = family(nm, lam)
        kmax = int(F.k.max())
        M = int(2 ** np.ceil(np.log2(max(4096, 24 * kmax))))
        a = F.scale_to(0.01, M)
        d = np.cumsum(a)
        th = np.linspace(0, 2 * np.pi, M, endpoint=False)
        r = endpoint_data(F, lam, th)
        bT = (a[2] + (Cp + lam0) * a[1]) / (rho_m * Sm)
        btau2 = c_tau * (a[1] + a[2] + a[3])
        bB1 = (1 + lam0 * Cp) * a[1] / Sm
        bB2 = ((1 + dbar + lam0 * Cp) * a[2] + lam0 * dbar * a[1]) / Sm + (1 + lam0 * Cp) * Cp * dbar * a[1] / Sm ** 2
        bE3 = (K1 * d[1] * d[3] + K2 * d[2] ** 2) / lam + K3 * d[1] * d[3]
        rr = dict(T=r['T'] / bT, tau2=r['tau2'] / btau2, B1=r['B1'] / bB1, B2=r['B2'] / bB2, E3=r['N3'] / bE3,
                  simple=r['N3'] / ((d[1] * d[3] + d[2] ** 2) / lam))
        for key in worst:
            worst[key] = max(worst[key], rr[key])
        print(f"{nm:38s} {lam:6.3f} {rr['T']:6.3f} {rr['tau2']:6.3f} {rr['B1']:6.3f} {rr['B2']:6.3f} {rr['E3']:6.3f} "
              f"{rr['simple']:22.3f}")
print("max ratios:", {k: round(v, 4) for k, v in worst.items()})
print("all ratios <= 1:", all(v <= 1 for k, v in worst.items() if k != 'simple'))

# ---------------------------------------------------------------- Part B: Proposition E.4
print("\nPart B: Proposition E.4, kappa = 0.091")
kappa = 0.091
beta1 = kappa / 16
lam1 = np.sin(beta1)
xc = 3.0

print("(1) kernel of k -> max(0, 1 - |k| beta0 / a), non-integer a/beta0: min over theta (should be >= 0)")
Mk = 2 ** 16
thk = np.linspace(0, 2 * np.pi, Mk, endpoint=False)
for lam in [lam1, 0.004, 0.0031, 0.00125]:
    b0 = np.arcsin(lam)
    for a_ in [xc, 2 * xc, 1.0]:
        n = int(np.floor(a_ / b0))
        c = np.zeros(Mk)
        ks = np.arange(1, n + 1)
        c[0] = 1.0
        c[ks] = 1 - ks * b0 / a_
        c[-ks] = c[ks]
        ker = np.real(np.fft.fft(c))  # sum_k c_k e^{-ik theta}
        print(f"   lam={lam:.5f} a={a_:.1f} a/beta0={a_ / b0:10.4f}: min kernel = {ker.min():.3e}, mean = {ker.mean():.6f}")


def sinc(x):
    return np.sinc(x / np.pi)


def phi_c(x, c, lam):
    b0 = np.arcsin(lam)
    b = b0 / lam
    ax = np.abs(x)
    w = np.clip(2 * ax / kappa - 1, 0, 1)
    v = np.clip(2 - ax / xc, 0, 1)
    mu = np.cos(b0) + (b if c == 0 else -b) * sinc(ax)
    out = np.where((ax >= kappa / 2) & (ax <= 2 * xc), w * v / np.where(np.abs(mu) > 0, mu, 1), 0.0)
    return out


print("(2) ||T_c|| = L^1 norm of the periodic kernel (FFT) vs Carlson (||phi_c|| ||phi_c'||)^{1/2}; certified 7.0 (c=0), 4462.9 (c=2)")
for lam in [lam1, 0.0025, 0.00125]:
    b0 = np.arcsin(lam)
    eps_ = 4 * b0
    for c in (0, 2):
        nmax = int(np.ceil((2 * xc + 2 * b0) / eps_)) + 2
        L = 2 ** int(np.ceil(np.log2(64 * (2 * nmax + 1))))
        coef = np.zeros(L, complex)
        ns = np.arange(-nmax, nmax + 1)
        coef[ns % L] = phi_c(eps_ * ns + c * b0, c, lam)
        P = np.fft.fft(coef)  # P(t_j) = sum_n s_n e^{-i n t_j}; |P| has the same L^1 norm as sum s_n e^{int}
        normT = np.mean(np.abs(P))
        xs = np.linspace(-2 * xc - 0.1, 2 * xc + 0.1, 2_000_001)
        ph = phi_c(xs, c, lam)
        dx = xs[1] - xs[0]
        n0 = np.sqrt(np.sum(ph ** 2) * dx)
        n1 = np.sqrt(np.sum((np.diff(ph) / dx) ** 2) * dx)
        print(f"   lam={lam:.5f} c={c}: ||T_c|| ~ {normT:9.2f}   Carlson {np.sqrt(n0 * n1):9.2f}")

print("(3) single-frequency lower bounds max_{|k|>N0, k even} 1/|m_k| (6/kappa^2 = %.1f)" % (6 / kappa ** 2))
for lam in [lam1, 0.0025, 0.00125, 0.0005]:
    b0 = np.arcsin(lam)
    b = b0 / lam
    N0 = int(np.ceil(kappa / lam))
    ks = np.arange(N0 + 1, int(20 / b0))
    ks = ks[ks % 2 == 0]
    mk = np.cos(b0) + np.where(ks % 4 == 0, 1, -1) * b * sinc(ks * b0)
    print(f"   lam={lam:.5f} N0={N0}: max 1/|m_k| = {np.max(1 / np.abs(mk)):8.2f} at k = {ks[np.argmax(1 / np.abs(mk))]}")
