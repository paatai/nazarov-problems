"""Test of Lemma 2.1 (linear recursion) with exact solutions in the plane.

Omega = Psi(H), Psi(z) = z exp(G(z)), G = sum_j theta_j c_j g(2^j z), g(z) = z/(z+i)^2,
is a C^1 domain with horizontal tangent at 0 and boundary slope about theta_j at the
scale 2^-j.  h(Psi(z)) = Im(z^2 + a z) is harmonic and vanishes on the boundary.
D(r) = inf_c sup_{|Psi(z)|<r} |h - c Im w^2| / sup_{|Psi(z)|<r} |h|,  w = Psi(z).
The lemma says D(r) <= C [ sum_s min(r/s,s/r)^alpha theta(s) + (r/R)^alpha + (r_p/r)^alpha ].
Here R = infinity in effect (exact solution), and r_p is about a.
The test prints the largest quotient of the two sides for alpha = 1/2 and shows that
D depends linearly (not like a square root) on the size of the perturbation.
"""
import numpy as np

rng = np.random.default_rng(1)
J = 24
ang = np.linspace(0.0, np.pi, 61)
rad = 2.0 ** np.arange(-J - 2.0, 6.0, 0.125)
Z = (rad[:, None] * np.exp(1j * ang[None, :])).ravel()
X = np.concatenate([-rad[::-1], rad])


def G(z, th, c):
    s = 0
    for j in range(J):
        w = 2.0 ** j * z
        s = s + th[j] * c[j] * w / (w + 1j) ** 2
    return s


def dG(z, th, c):
    s = 0
    for j in range(J):
        w = 2.0 ** j * z
        s = s + th[j] * c[j] * 2.0 ** j * (1j - w) / (w + 1j) ** 3
    return s


def minimax(u, v):
    """min over c of max |u - c v| (convex in c)."""
    lo, hi = -4.0, 4.0
    for _ in range(80):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if np.max(np.abs(u - a * v)) < np.max(np.abs(u - b * v)):
            hi = b
        else:
            lo = a
    return np.max(np.abs(u - 0.5 * (lo + hi) * v))


def run(th, c, a):
    W = Z * np.exp(G(Z, th, c))
    h = np.imag(Z ** 2 + a * Z)
    v = np.imag(W ** 2)
    P = X * np.exp(G(X, th, c))
    dP = np.exp(G(X, th, c)) * (1 + X * dG(X, th, c))
    slope = np.abs(np.imag(dP) / np.real(dP))
    scales = 2.0 ** np.arange(-J + 1.0, 3.0)
    theta = np.array([slope[np.abs(P) <= s].max() for s in scales])
    D = []
    for r in scales:
        m = np.abs(W) < r
        sc = r ** 2
        D.append(minimax(h[m] / sc, v[m] / sc) / np.max(np.abs(h[m] / sc)))
    return scales, theta, np.array(D)


def bound(scales, theta, a, al=0.5):
    out = []
    for r in scales:
        s = scales[scales >= a] if a > 0 else scales
        t = theta[scales >= a] if a > 0 else theta
        out.append(np.sum(np.minimum(r / s, s / r) ** al * t) + (min(1.0, a / r) ** al if a > 0 else 0))
    return np.array(out)


worst = 0.0
for trial in range(60):
    eps = 10 ** rng.uniform(-3, -1.3)
    kind = trial % 3
    j = np.arange(J)
    if kind == 0:
        th = eps * rng.uniform(0, 1, J)
    elif kind == 1:
        th = eps / np.sqrt(j + 1.0) / np.log(j + 2.0)
    else:
        th = np.zeros(J); th[rng.integers(3, J - 3)] = eps
    c = np.exp(1j * rng.uniform(0, 2 * np.pi, J))
    a = 0.0 if trial % 2 == 0 else 2.0 ** (-rng.integers(4, 18))
    sc, theta, D = run(th, c, a)
    B = bound(sc, theta, a)
    ok = sc >= max(a, 0)
    worst = max(worst, np.max(D[ok] / B[ok]))
print("largest quotient D / bound over 60 random cases:", round(worst, 3))

print("linear dependence on the size (single bump at the scale 2^-10, a = 0), max_r D(r):")
for eps in [0.04, 0.02, 0.01, 0.005, 0.0025]:
    th = np.zeros(J); th[10] = eps
    sc, theta, D = run(th, np.ones(J), 0.0)
    print("  eps = %.4f   max D = %.5f   max D / eps = %.4f" % (eps, D.max(), D.max() / eps))

print("decay of the lower degree part, flat boundary, a = 2^-12: D(r) r / a")
sc, theta, D = run(np.zeros(J), np.ones(J), 2.0 ** -12)
print("  ", [round(float(x), 3) for x in (D * sc * 2 ** 12)[11:]])

print("square sums over the scales, theta_j = 0.05/(sqrt(j+1) log(j+2)):")
th = 0.05 / np.sqrt(np.arange(J) + 1.0) / np.log(np.arange(J) + 2.0)
sc, theta, D = run(th, np.exp(1j * rng.uniform(0, 2 * np.pi, J)), 0.0)
print("   sum D^2 = %.5f, sum theta^2 = %.5f, sum D = %.4f, sum theta = %.4f" % ((D ** 2).sum(), (theta ** 2).sum(), D.sum(), theta.sum()))
