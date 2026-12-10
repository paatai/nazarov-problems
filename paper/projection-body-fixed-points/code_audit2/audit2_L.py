"""Paper auditor 2: the cylinder operator L of Proposition 5.5 (main.tex v1).

Adjoint on functions of the polar angle theta in [0, pi/2]:
    L^* f(theta) = int_0^{2pi} f(Theta(theta, phi)) g(theta, phi) dphi,
    g = sqrt(cos^2 theta / 16 + sin^2 theta sin^2 phi / pi^2),
    cos Theta = |sin theta sin phi| / (pi g).
First derived here from scratch: for w = (sin th, 0, cos th), v = (cos ph, sin ph, 0),
|T0^{-1}(w x v)| with T0 = diag(4,4,pi) is g, and the polar angle of T0^{-1}(w x v) is Theta.
Checks:
 (a) w x v and |T0^{-1}(w x v)| = g, Theta, by direct vector algebra at random points;
 (b) column sums L^*1: endpoint values pi/2 and 4/pi, the derivative 2(1/pi - pi/8) in t = sin^2 th,
     monotonicity; hence (4/pi)^k <= ||L^k|| <= (pi/2)^k;
 (c) L^*f(0) = (pi/2) f(pi/2), L^*f(pi/2) = (4/pi) f(0); (L^*)^{2k}1(0) = 2^k;
 (d) max L^{*2}1 (paper: 2.128) and its location;
 (e) power iteration: max (L^*)^{2k} 1 / 2^k and two-step ratios sqrt(max L^{*n}1 / max L^{*(n-2)}1);
 (f) Nystrom matrices (linear interpolation in theta, trapezoid in phi) and their Perron roots,
     an implementation independent of the paper's binned matrix.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import quad

out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


rng = np.random.default_rng(7)
T0inv = np.diag([0.25, 0.25, 1 / np.pi])

# (a)
err = 0.0
for _ in range(1000):
    th = rng.uniform(0, np.pi / 2); ph = rng.uniform(0, 2 * np.pi)
    w = np.array([np.sin(th), 0, np.cos(th)]); v = np.array([np.cos(ph), np.sin(ph), 0])
    x = T0inv @ np.cross(w, v)
    g = np.sqrt(np.cos(th) ** 2 / 16 + np.sin(th) ** 2 * np.sin(ph) ** 2 / np.pi ** 2)
    Th = np.arccos(min(1.0, abs(np.sin(th) * np.sin(ph)) / (np.pi * g)))
    Th_direct = np.arccos(min(1.0, abs(x[2]) / np.linalg.norm(x)))
    err = max(err, abs(np.linalg.norm(x) - g), abs(Th - Th_direct))
say(f"(a) |T0^-1(w x v)| = g and polar angle Theta: max abs err {err:.1e}")


def g_fun(th, ph):
    return np.sqrt(np.cos(th) ** 2 / 16 + np.sin(th) ** 2 * np.sin(ph) ** 2 / np.pi ** 2)


def Lstar1_exact(th):
    return quad(lambda p: g_fun(th, p), 0, 2 * np.pi, epsabs=1e-14, epsrel=1e-14, limit=400)[0]


# (b)
v0, v1 = Lstar1_exact(0.0), Lstar1_exact(np.pi / 2)
say(f"(b) L*1(0) = {v0:.15f} (pi/2 = {np.pi/2:.15f});  L*1(pi/2) = {v1:.15f} (4/pi = {4/np.pi:.15f})")
dt = 1e-6
der = (Lstar1_exact(np.arcsin(np.sqrt(dt))) - v0) / dt
say(f"    d/dt L*1 at t=sin^2(theta)=0: {der:.6f} (2(1/pi - pi/8) = {2*(1/np.pi-np.pi/8):.6f})")
ths = np.linspace(0, np.pi / 2, 2001)
L1 = np.array([Lstar1_exact(t) for t in ths])
say(f"    L*1 strictly decreasing on a 2001-point grid: {bool(np.all(np.diff(L1) < 0))}; "
    f"range [{L1.min():.6f}, {L1.max():.6f}]")

# (c), (d), (e) with a spline representation of iterates on a fine theta grid
M = 4001
TH = np.linspace(0, np.pi / 2, M)
Q = 8192
PH = (np.arange(Q) + 0.5) * 2 * np.pi / Q            # midpoint rule, periodic integrand
G = g_fun(TH[:, None], PH[None, :])
with np.errstate(invalid="ignore", divide="ignore"):
    cosT = np.abs(np.sin(TH)[:, None] * np.sin(PH)[None, :]) / (np.pi * G)
THETA = np.arccos(np.clip(np.nan_to_num(cosT, nan=1.0), 0, 1))
W = G * (2 * np.pi / Q)


def apply_Lstar(fvals):
    cs = CubicSpline(TH, fvals)
    return np.sum(cs(THETA) * W, axis=1)


f = np.ones(M)
f1 = apply_Lstar(f)
say(f"(c) grid L*1: endpoints {f1[0]:.12f}, {f1[-1]:.12f}; max abs diff to quad on grid "
    f"{np.max(np.abs(f1[::2] - L1)):.1e}")
f2 = apply_Lstar(f1)
i2 = int(np.argmax(f2))
say(f"(d) max L*^2 1 = {f2.max():.6f} at theta = {TH[i2]:.4f} (deg {np.degrees(TH[i2]):.2f}); "
    f"L*^2 1(0) = {f2[0]:.10f}, L*^2 1(pi/2) = {f2[-1]:.10f} (both 2)")
maxes = {0: 1.0, 1: f1.max(), 2: f2.max()}
fk = f2
for k in range(3, 41):
    fk = apply_Lstar(fk)
    maxes[k] = fk.max()
    if k % 10 == 0:
        say(f"    k={k}: (L*)^k 1 at 0 and pi/2: {fk[0]:.6e}, {fk[-1]:.6e}" + (f"  (2^(k/2) = {2**(k/2):.6e})" if k % 2 == 0 else ""))
say("(e) max (L*)^{2k}1 / 2^k:", ", ".join(f"2k={k}: {maxes[k]/2**(k//2):.4f}" for k in (10, 20, 30, 40)))
say("    two-step ratios sqrt(max L*^n 1 / max L*^(n-2) 1):",
    ", ".join(f"n={n}: {np.sqrt(maxes[n]/maxes[n-2]):.5f}" for n in (20, 30, 40)), f"(sqrt2 = {np.sqrt(2):.6f})")


# (f) Nystrom matrices with linear interpolation (different from the paper's binning)
def nystrom_perron(Mn, Qn):
    th = np.linspace(0, np.pi / 2, Mn)
    ph = (np.arange(Qn) + 0.5) * 2 * np.pi / Qn
    Gn = g_fun(th[:, None], ph[None, :])
    with np.errstate(invalid="ignore", divide="ignore"):
        c = np.abs(np.sin(th)[:, None] * np.sin(ph)[None, :]) / (np.pi * Gn)
    Th = np.arccos(np.clip(np.nan_to_num(c, nan=1.0), 0, 1))
    h = th[1] - th[0]
    pos = Th / h
    j = np.minimum(np.floor(pos).astype(int), Mn - 2)
    fr = pos - j
    A = np.zeros((Mn, Mn))
    wts = Gn * (2 * np.pi / Qn)
    rows = np.repeat(np.arange(Mn)[:, None], Qn, axis=1)
    np.add.at(A, (rows, j), wts * (1 - fr))
    np.add.at(A, (rows, j + 1), wts * fr)
    x = np.ones(Mn)
    lam = 0.0
    for it in range(4000):           # power iteration on A^2 (period-2 structure at the endpoints)
        y = A @ (A @ x)
        lam_new = np.sqrt(np.max(y) / np.max(x))
        x = y / np.max(y)
        if abs(lam_new - lam) < 1e-13:
            break
        lam = lam_new
    ev = np.linalg.eigvals(A)
    rho = np.max(np.abs(ev))
    # rows 0 and Mn-1 only see columns Mn-1 and 0, so A is block triangular with the
    # endpoint block [[0, pi/2], [4/pi, 0]] (eigenvalues +-sqrt2) and the interior block
    rho_int = np.max(np.abs(np.linalg.eigvals(A[1:-1, 1:-1])))
    return lam_new, rho, rho_int, A.sum(axis=1)[[0, -1]]


for Mn in (101, 201, 401, 801):
    lam, rho, rho_int, rowsum = nystrom_perron(Mn, 2048)
    say(f"(f) Nystrom M={Mn}: Perron root {rho:.6f} (power iteration on A^2: {lam:.6f}); "
        f"interior block {rho_int:.6f}; row sums at theta=0, pi/2: {rowsum[0]:.6f}, {rowsum[1]:.6f}")
say("    (the endpoint block reproduces the pole-equator two-cycle exactly, so every such matrix has the "
    "eigenvalue sqrt2; the interior block stays below sqrt2 and grows slowly with M, like the truncated "
    "windows of Sec. 6.3(c); the paper's binned matrix approaches sqrt2 from above. Consistent with "
    "r(L) = sqrt2 as a numerical statement, not a proof)")

with open(__file__.replace(".py", ".txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
