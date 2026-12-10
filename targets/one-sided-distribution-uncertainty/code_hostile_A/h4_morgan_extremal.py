"""Hostile audit A, script h4: the one-sided Morgan extremal of P005 section 2.3 run through Theorem M's machinery.

P005 (lines 2296-2331): P(z) = prod_n (1 + z/n^(1/q)) exp(-z/n^(1/q)), log|P(z)| = -g_P |z|^q cos(q arg z) + o(|z|^q),
g_P = pi / sin(pi (q-1)); F(z) = P(z) P(-alpha^(1/q) z) with phase phi(alpha) = arg(1 + alpha e^{i(2-q)pi}) chosen equal
to pi/q - pi/2.  Then log|F(R e^{i th})| = -beta cos(q th + phi) R^q + o(R^q), beta = g_P |1 + alpha e^{i(2-q)pi}|:
 growth constant c_F = beta sin(pi/q) / sin^q(pi/q) in terms of |Im z|^q, decay beta sin(pi/q) x^q on R_+;
 decay / growth = sin^q(pi/q): exactly Theorem M's threshold (with B' = beta sin(pi/q), c = c_F).
In Theorem M's orientation G(z) = F(-z) and H(w) = G(Z(w)), Z(w) = e^{i(pi-gamma)} w^(1/q), so that
 log|H(w)| = log|F(|w|^(1/q) e^{i(pi - arg w)/q})|.  F has no zeros in the open sector, hence
 (J) is an IDENTITY: log|H(i)| = int log|H(u)| k_U(u) du + int log|H(U e^{it})| a_U(t) dt,
even though F has zeros on the decay ray (at w = -n/alpha).  We check this identity, the profile, the growth
constant, and the two log U slopes (ray and negative axis), which must balance at criticality.
log|P| is computed from N factors plus the exact tail sum_{k>=2} (-1)^{k+1} z^k zeta(k/q, N+1) / k.
"""
import numpy as np
from scipy import integrate, optimize, special

PI = np.pi


def kU(u, U):
    return (1 / PI) * (1 / (1 + u * u) - U * U / (U ** 4 + u * u))


def aU(t, U):
    Y = 0.5 * (U - 1 / U)
    return Y * np.sin(t) / (PI * (np.cos(t) ** 2 + Y * Y))


class LogAbsP:
    def __init__(self, q, N, K=60):
        self.q, self.N, self.K = q, N, K
        self.an = np.arange(1, N + 1) ** (1 / q)
        self.aN1 = (N + 1) ** (1 / q)
        self.sk = np.array([special.zeta(k / q, N + 1) * self.aN1 ** k for k in range(2, K + 1)])

    def __call__(self, z):
        z = np.atleast_1d(np.asarray(z, complex))
        out = np.empty(len(z))
        for i0 in range(0, len(z), 256):
            zc = z[i0:i0 + 256]
            v = zc[:, None] / self.an[None, :]
            with np.errstate(divide="ignore"):
                direct = np.sum(np.log(np.abs(1 + v)) - v.real, axis=1)
            zz = zc / self.aN1
            if np.max(np.abs(zz)) > 0.45:
                raise ValueError("tail series outside its safe range; increase N")
            t = np.zeros(len(zc), complex)
            p = zz * zz
            for j, k in enumerate(range(2, self.K + 1)):
                t += ((-1) ** (k + 1) / k) * p * self.sk[j]
                p = p * zz
            out[i0:i0 + 256] = direct + t.real
        return out


def setup(q):
    gP = PI / np.sin(PI * (q - 1))
    e = np.exp(1j * (2 - q) * PI)
    target = PI / q - PI / 2
    alpha = optimize.brentq(lambda a: np.angle(1 + a * e) - target, 1e-12, 1e12, xtol=1e-15)
    beta = gP * abs(1 + alpha * e)
    return gP, alpha, beta, target


def Q(f, a, b, pts=None):
    return integrate.quad(f, a, b, points=pts, limit=4000, epsabs=1e-9, epsrel=1e-10)[0]


def make_logF(q, alpha, Rmax):
    N = int(np.ceil((2.3 * max(1.0, alpha ** (1 / q)) * Rmax) ** q)) + 50
    P = LogAbsP(q, N)
    a1q = alpha ** (1 / q)
    return (lambda z: P(z) + P(-a1q * np.asarray(z, complex))), N


for q in [1.25, 1.5, 1.75]:
    gP, alpha, beta, phi = setup(q)
    gam = PI / q
    Umax = 101.0
    logF, N = make_logF(q, alpha, (1.6 * Umax) ** (1 / q))
    logF2, _ = make_logF(q, alpha, 1.26 * (1.6 * Umax) ** (1 / q))
    cF = beta * np.sin(gam) / np.sin(gam) ** q
    Bdec = beta * np.sin(gam)
    print(f"q={q}: g_P={gP:.6f}, alpha={alpha:.6f}, beta={beta:.6f}, phi={phi:.6f} (= pi/q - pi/2),"
          f" growth c_F={cF:.6f}, decay B'={Bdec:.6f}, B'/c_F={Bdec/cF:.6f} = sin^q(pi/q)={np.sin(gam)**q:.6f}; N={N}")
    zt = np.array([3.0 * np.exp(0.7j), 10 * np.exp(1.1j), (1.5 * Umax) ** (1 / q) * np.exp(0.4j)])
    print(f"   truncation check |logF(N) - logF(larger N)| = {np.max(np.abs(logF(zt) - logF2(zt))):.1e}")
    # asymptotic profile at growing R (pointwise; this is what forces the two log U slopes to balance)
    for R in [20.0, 100.0, 400.0]:
        lF, _ = make_logF(q, alpha, R)
        th = np.array([gam / 2, gam, 0.5 * (gam + PI)])
        num = lF(R * np.exp(1j * th)) / R ** q
        model = -beta * np.cos(q * th + phi)
        # decay axis theta = 0 carries zeros: average log|F| over one zero period in u = x^q, divided by -u
        n0 = int(alpha * R ** q)
        lo, hi = n0 / alpha, (n0 + 1) / alpha
        avg = Q(lambda u: float(lF(np.array([u ** (1 / q) + 0j]))[0]), lo, hi) / (hi - lo) / (0.5 * (lo + hi))
        thg = np.linspace(0.3, PI - 0.3, 241)
        ratio = lF(R * np.exp(1j * thg)) / (R * np.sin(thg)) ** q
        i = np.argmax(ratio)
        print(f"   R={R:5.0f}: logF/R^q at theta=(gamma/2, gamma, (gamma+pi)/2): {np.round(num,4)} vs model {np.round(model,4)};"
              f" decay-axis average logF/x^q = {avg:.4f} vs -B' = {-Bdec:.4f};"
              f" max_th logF/(R sin th)^q = {ratio[i]:.4f} at th={thg[i]:.3f} (c_F={cF:.4f} at {gam:.3f})")
    # Theorem M identity and slopes
    logH = lambda w: logF(np.abs(w) ** (1 / q) * np.exp(1j * (PI - np.angle(w)) / q))
    res = []
    for U in [10.3, 31.7, Umax]:
        Jl = float(logH(np.array([1j]))[0])
        pos = Q(lambda u: float(logH(np.array([u + 0j]))[0]) * kU(u, U), 0, U, list(np.geomspace(1e-3, U, 25)[:-1]))
        zeros = np.arange(1, int(np.floor(alpha * U)) + 1) / alpha
        edges = np.concatenate([[0.0], zeros[zeros < U], [U]])
        neg = 0.0
        for lo, hi in zip(edges[:-1], edges[1:]):
            neg += Q(lambda s: float(logH(np.array([-s + 0j]))[0]) * kU(-s, U), lo, hi)
        arc = Q(lambda t: float(logH(np.array([U * np.exp(1j * t)]))[0]) * aU(t, U), 0, PI, list(np.linspace(0, PI, 40)[1:-1]))
        res.append((U, Jl, pos, neg, arc))
        print(f"   U={U:6.1f}: (J) lhs={Jl:.8f} rhs={pos+neg+arc:.8f} diff={pos+neg+arc-Jl: .1e} | ray={pos:.5f}"
              f" neg={neg:.5f} arc={arc:.5f}  [zeros on the decay ray inside: {len(zeros[zeros < U])}]")
    (U1, _, p1, n1, a1), (U3, _, p3, n3, a3) = res[0], res[-1]
    L = np.log(U3 / U1)
    print(f"   slopes in log U over [10,101]: ray={(p3-p1)/L:.4f}, -neg={-(n3-n1)/L:.4f}; limit for both = B'/pi = c_F sin^q(gamma)/pi"
          f" = {Bdec/PI:.4f} (slow o(R^q) convergence, see the profile lines); arc -> beta sin(phi) = {beta*np.sin(phi):.4f}"
          f" (observed {a3:.4f})")
