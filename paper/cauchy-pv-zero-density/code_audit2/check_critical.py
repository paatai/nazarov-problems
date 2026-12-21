# Curated by Paata Ivanisvili
# Numerical check (evidence only) of the one-dimensional examples: positive measures on trajectories of
# -R dz^2, R = P/Q, and one complex solution.  mu = (1/pi)|sqrt(R) dz| on the trajectories, so in the natural
# parameter t (sqrt(R) dz = +- i dt) the measure is dt/pi.
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, fsolve

XG, WG = np.polynomial.legendre.leggauss(60)


def path_integral(R, a, b, sing_a, sing_b, n=4000):
    """int_a^b sqrt(R) dz along the segment, continuous branch; sing = True for an inverse square root end."""
    x, w = np.polynomial.legendre.leggauss(400)
    th = 0.25 * np.pi * (x + 1) * 2          # theta in (0, pi)
    s = 0.5 * (1 - np.cos(th))               # clusters quadratically at both ends
    ds = 0.5 * np.sin(th) * w * 0.5 * np.pi
    z = a + (b - a) * s
    r = np.sqrt(R(z).astype(complex))
    for k in range(1, len(r)):
        if abs(r[k] + r[k - 1]) < abs(r[k] - r[k - 1]):
            r[k] = -r[k]
    return np.sum(r * ds) * (b - a)


class Arc:
    """Trajectory that starts at the simple pole a; z = a + u^2, du/dt = i/H(u), H = 2 sqrt(u^2 R)."""

    def __init__(self, R, dQa, Pa, a, T, sign):
        self.a, self.T = a, T
        c = np.sqrt(complex(Pa / dQa))       # sqrt(R) ~ c/(sqrt(z-a))
        self.c = c * sign

        def H(u, ref):
            if abs(u) < 1e-7:
                return 2 * self.c
            v = 2 * np.sqrt(complex(u * u * R(a + u * u)))
            return v if abs(v - ref) <= abs(v + ref) else -v

        self.ref = 2 * self.c

        def rhs(t, y):
            u = y[0] + 1j * y[1]
            h = H(u, self.ref)
            self.ref = h
            d = 1j / h
            return [d.real, d.imag]

        # small steps keep the branch continuous
        self.sol = solve_ivp(rhs, [0, T], [0.0, 0.0], method="DOP853", rtol=1e-12, atol=1e-13,
                             dense_output=True, max_step=T / 60)

    def z(self, t):
        y = self.sol.sol(t)
        u = y[0] + 1j * y[1]
        return self.a + u * u


def integrate(arc, f, t0, t1, panels=40, grade=None):
    """Gauss quadrature of f(z(t)) dt on [t0,t1]; geometric grading towards grade."""
    if t1 <= t0:
        return 0.0
    if grade is None:
        e = np.linspace(t0, t1, panels + 1)
    else:
        L = t1 - t0
        q = L * 0.5 ** np.arange(0, 48)
        q = q[q > 1e-13 * L]
        e = np.sort(np.concatenate([[0.0], q]))
        e = t0 + e if grade == "left" else np.sort(t1 - e)
    tot = 0.0
    for p, r in zip(e[:-1], e[1:]):
        t = 0.5 * (p + r) + 0.5 * (r - p) * XG
        tot = tot + np.sum(f(arc.z(t)) * WG) * 0.5 * (r - p)
    return tot


def cauchy(arcs, z):
    return sum(integrate(A, lambda w: 1 / (z - w), 0, A.T, 60) for A in arcs) / np.pi


def truncated(arcs, k0, t0, eps):
    """C_eps mu(x), x = z(t0) on arc number k0."""
    x = arcs[k0].z(t0)
    tot = 0.0
    for k, A in enumerate(arcs):
        g = lambda t: abs(A.z(t) - x) - eps
        ts = np.linspace(0, A.T, 4001)
        if k == k0:
            ts = np.sort(np.concatenate([ts, t0 + (A.T) * np.outer([-1, 1], 0.5 ** np.arange(1, 30)).ravel()]))
            ts = ts[(ts >= 0) & (ts <= A.T)]
        v = np.array([abs(A.z(t) - x) - eps for t in ts])
        roots = [brentq(g, ts[i], ts[i + 1], xtol=1e-15) for i in range(len(ts) - 1) if v[i] * v[i + 1] < 0]
        ed = [0.0] + roots + [A.T]
        for p, r in zip(ed[:-1], ed[1:]):
            m = 0.5 * (p + r)
            if g(m) > 0:
                f = lambda w: 1 / (x - w)
                tot += integrate(A, f, p, m, grade="left") + integrate(A, f, m, r, grade="right")
    return x, tot / np.pi


def report(name, R, arcs, poles, pts):
    print("==", name)
    print("  total mass", sum(A.T for A in arcs) / np.pi)
    rng = np.random.default_rng(1)
    err = 0
    for _ in range(6):
        z = complex(*(rng.uniform(-2, 2, 2)))
        d = min(np.min(abs(A.z(np.linspace(0, A.T, 2000)) - z)) for A in arcs)
        if d < 0.15:
            continue
        err = max(err, abs(cauchy(arcs, z) ** 2 - R(z)))
    print("  max |(C mu)^2 - R| off the support: %.2e" % err)
    for k0, frac in pts:
        t0 = frac * arcs[k0].T
        row = []
        for eps in (1e-1, 1e-2, 1e-3, 1e-4):
            x, c = truncated(arcs, k0, t0, eps)
            row.append(abs(c))
        bd = sum(abs(x - a) ** -0.5 for a in poles)
        print("  x=%.4f%+.4fi  |C_eps mu(x)|, eps=1e-1..1e-4:" % (x.real, x.imag),
              " ".join("%.2e" % q for q in row), "  pi*density=%.3f  sum|x-a|^-1/2=%.3f" % (abs(R(x)) ** 0.5, bd))


# ---- 1. three points, no symmetry: R = (z-v)/((z-a1)(z-a2)(z-a3)), the Chebotarev continuum ----
a = np.array([-1.0 + 0j, 1.0 + 0.1j, 0.35 + 1.2j])


def Rtri(v):
    return lambda z: (z - v) / ((z - a[0]) * (z - a[1]) * (z - a[2]))


def eqs(p):
    v = p[0] + 1j * p[1]
    return [path_integral(Rtri(v), a[j], v, True, False).real for j in (0, 1)]


s = fsolve(eqs, [np.mean(a).real, np.mean(a).imag], xtol=1e-13)
v = s[0] + 1j * s[1]
R = Rtri(v)
I = [path_integral(R, a[j], v, True, False) for j in range(3)]
print("three points: v =", v, " Re I_j =", [float("%.1e" % q.real) for q in I], " masses", [abs(q.imag) / np.pi for q in I])
arcs = []
for j in range(3):
    dQ = np.prod([a[j] - a[k] for k in range(3) if k != j])
    best = None
    for sg in (1, -1):
        A = Arc(R, dQ, a[j] - v, a[j], abs(I[j].imag) * (1 - 1e-7), sg)
        d = abs(A.z(A.T) - v)
        if best is None or d < best[0]:
            best = (d, A)
    print("  arc %d ends at distance %.1e from v" % (j, best[0]))
    arcs.append(best[1])
report("three points (critical measure, zero of R on the support)", R, arcs, a, [(0, 0.5), (1, 0.3), (2, 0.8)])

# ---- 2. four points, two arcs with different constants of the potential: R = (z-v)^2/Q ----
b = np.array([-1.3 - 0.2j, -0.4 + 0.3j, 0.5 - 0.35j, 1.2 + 0.4j])
m1 = 0.45


def R4(v):
    return lambda z: (z - v) ** 2 / ((z - b[0]) * (z - b[1]) * (z - b[2]) * (z - b[3]))


def eq4(p):
    v = p[0] + 1j * p[1]
    q = path_integral(R4(v), b[0], b[1], True, True)
    if q.imag < 0:
        q = -q
    return [q.real, q.imag - np.pi * m1]


s = fsolve(eq4, [0.05, 0.0], xtol=1e-13)
v = s[0] + 1j * s[1]
R = R4(v)
I = [path_integral(R, b[0], b[1], True, True), path_integral(R, b[2], b[3], True, True)]
print("four points: v =", v, " I/(i pi) =", [q / (1j * np.pi) for q in I])
arcs = []
for j, T in ((0, abs(I[0].imag)), (2, abs(I[1].imag))):
    ends = []
    for q in (j, j + 1):
        dQ = np.prod([b[q] - b[k] for k in range(4) if k != q])
        cand = [Arc(R, dQ, (b[q] - v) ** 2, b[q], T / 2, sg) for sg in (1, -1)]
        ends.append(cand)
    # z = a + u^2 does not depend on the sign of u, so both signs give the same curve
    A, B = ends[0][0], ends[1][0]
    print("  halves meet with error %.1e" % abs(A.z(A.T) - B.z(B.T)))
    arcs += [A, B]
report("four points, m1 = 0.45 (critical, not equilibrium)", R, arcs, b, [(0, 0.6), (1, 0.4), (2, 0.5), (3, 0.9)])


def pot(z):
    return sum(integrate(A, lambda w: np.log(abs(z - w)), 0, A.T, 60) for A in arcs) / np.pi


w = [np.mean([pot(arcs[k].z(f * arcs[k].T) + 1e-9) for f in (0.31, 0.62)]) for k in (0, 1, 2, 3)]
print("  U on the four half arcs:", " ".join("%.6f" % q for q in w))

# ---- 3. complex solution of Remark 9.2: s' = s(1-2 1_G), G a rectangle around [-1,1] ----
print("== complex solution: arcsine measure and the boundary of a rectangle")
corners = [1.5 - 0.7j, 1.5 + 0.8j, -1.4 + 0.8j, -1.4 - 0.7j]


def sbr(z):
    z = np.asarray(z, dtype=complex)
    return 1 / (np.sqrt(z - 1) * np.sqrt(z + 1))


def quad(f, p, q, grade):
    L = q - p
    if L <= 0:
        return 0
    e = L * np.concatenate([[0], 0.5 ** np.arange(47, -1, -1)])
    e = p + e if grade == "left" else np.sort(q - e)
    tot = 0
    for c, d in zip(e[:-1], e[1:]):
        t = 0.5 * (c + d) + 0.5 * (d - c) * XG
        tot = tot + np.sum(f(t) * WG) * 0.5 * (d - c)
    return tot


def Ceps(x, eps):
    tot = 0
    # - arcsine measure on [-1,1]:  t = cos(theta), d omega = d theta/pi
    if abs(x.imag) < 1e-14 and abs(x.real) < 1:
        t1, t2 = np.arccos(x.real + eps), np.arccos(x.real - eps)
        f = lambda th: 1 / (x - np.cos(th)) / np.pi
        for p, q in ((0, t1), (t2, np.pi)):
            m = 0.5 * (p + q)
            tot -= quad(f, p, m, "left") + quad(f, m, q, "right")
    else:
        tot -= quad(lambda th: 1 / (x - np.cos(th)) / np.pi, 0, np.pi, "left")
    # nu = (1/pi) s n_out ds on the boundary of G
    for k in range(4):
        c, d = corners[k], corners[(k + 1) % 4]
        L = abs(d - c)
        tau = (d - c) / L
        nout = -1j * tau
        y = (x - c) / tau
        f = lambda t: sbr(c + tau * t) * nout / np.pi / (x - c - tau * t)
        if abs(y.imag) < eps:
            h = np.sqrt(eps ** 2 - y.imag ** 2)
            iv = [(0, max(0, y.real - h)), (min(L, y.real + h), L)]
        else:
            iv = [(0, L)]
        for p, q in iv:
            if q > p:
                m = 0.5 * (p + q)
                tot += quad(f, p, m, "left") + quad(f, m, q, "right")
    return tot


for x in (0.3 + 0j, -0.85 + 0j, 1.5 + 0.2j, 0.4 + 0.8j, -1.4 - 0.1j):
    print("  x=%.3f%+.3fi  |C_eps nu(x)|, eps=1e-1..1e-4:" % (x.real, x.imag),
          " ".join("%.2e" % abs(Ceps(x, e)) for e in (1e-1, 1e-2, 1e-3, 1e-4)))
for z in (0.2 + 0.4j, 2.0 + 1.0j, -1.0 - 0.3j):
    print("  z=%s  |(C nu)^2 - 1/(z^2-1)| = %.1e" % (z, abs(Ceps(z, 0) ** 2 - 1 / (z * z - 1))))
