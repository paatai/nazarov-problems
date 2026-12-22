# Curated by Paata Ivanisvili
"""Paper audit 2 of version 3: independent check of the lemma on the two uncontrolled modes.

Torus: periods 2pi/a (a = 3/4) and 4pi; e = sin(ax) sin(y), Lambda e = (5/4) e.
Class X: odd in y, invariant under (x,y) -> (-x, 2pi - y).
(1) list of all frequencies < 3/2 in the class;
(2) d/dt <v,chi> = -<Lv, J(e,chi)> for the linearized equation at Theta_b = -lam*e, checked with
    random trigonometric polynomials v and an FFT-free evaluation on a grid (exact quadrature);
(3) the bound P' <= (a/4)*sqrt(5.2964)*sqrt(P*D_+) for random coefficients and at the maximizer;
(4) coercivity: <Lv,v> >= A0*(D_+ - nu*P) for random v.
Usage: python3 two_modes_audit.py
"""
import numpy as np

a, lam = 0.75, 1.25
rng = np.random.default_rng(11)

# (1)
low = []
for j in range(0, 12):
    for k in range(1, 24):
        if k % 2 == 0 and j >= 1:
            low.append((np.hypot(a * j, k / 2), "sin(%dax) sin(%dy)" % (j, k // 2)))
        if k % 2 == 1:
            low.append((np.hypot(a * j, k / 2), "cos(%dax) sin(%dy/2)" % (j, k)))
low.sort()
print("(1) lowest frequencies in the class:", [("%.4f" % r, n) for r, n in low[:6]])

# grid with exact quadrature for the trigonometric polynomials below
nx, ny = 64, 128
x = np.arange(nx) * (2 * np.pi / a) / nx
y = np.arange(ny) * (4 * np.pi) / ny
X, Yg = np.meshgrid(x, y, indexing="ij")
area = (2 * np.pi / a) * 4 * np.pi
A0 = area / 4


def integ(f):
    return f.mean() * area


class Fn:
    """sum of c * (cos|sin)(j a x) * sin(k y/2) in the class; derivatives and Lambda^s are exact."""

    def __init__(self, terms):
        self.t = terms                      # list of (kind, j, k, coefficient)

    def lam(self, s):
        return Fn([(q, j, k, c * np.hypot(a * j, k / 2) ** s) for q, j, k, c in self.t])

    def __add__(self, o):
        return Fn(self.t + o.t)

    def scale(self, m):
        return Fn([(q, j, k, c * m) for q, j, k, c in self.t])

    def val(self):
        return sum(c * (np.cos(j * a * X) if q == "c" else np.sin(j * a * X)) * np.sin(k * Yg / 2) for q, j, k, c in self.t)

    def dx(self):
        return sum(c * j * a * (-np.sin(j * a * X) if q == "c" else np.cos(j * a * X)) * np.sin(k * Yg / 2) for q, j, k, c in self.t)

    def dy(self):
        return sum(c * k / 2 * (np.cos(j * a * X) if q == "c" else np.sin(j * a * X)) * np.cos(k * Yg / 2) for q, j, k, c in self.t)


def J(p, q):
    return p.dx() * q.dy() - p.dy() * q.dx()


e = Fn([("s", 1, 2, 1.0)])
S1, N1 = Fn([("c", 0, 1, 1.0)]), Fn([("c", 1, 1, 1.0)])
S3, N3 = Fn([("c", 0, 3, 1.0)]), Fn([("c", 1, 3, 1.0)])
C1, C3 = Fn([("c", 2, 1, 1.0)]), Fn([("c", 2, 3, 1.0)])
print("    J(e,S1) = (a/4)(N1+N3): %.1e" % np.abs(J(e, S1) - a / 4 * (N1.val() + N3.val())).max(),
      "  J(e,N1) = (a/8)(3S3-S1-C3+3C1): %.1e" % np.abs(J(e, N1) - a / 8 * (3 * S3.val() - S1.val() - C3.val() + 3 * C1.val())).max())

nu = 5 / np.sqrt(13) - 1
lN, l1, l3 = 1 - np.sqrt(5) / 3, 1 - np.sqrt(10) / 4, 1 - 5 * np.sqrt(2) / 12
modes = [("c", j, k) for j in range(0, 7) for k in (1, 3, 5, 7)] + [("s", j, 2 * k) for j in range(1, 6) for k in range(1, 5)]
err2, err3, ratio, coer = 0.0, 0.0, 0.0, np.inf
for trial in range(300):
    co = rng.normal(size=len(modes)) * (1.0 if trial % 2 else 0.2)
    if trial % 3 == 0:
        co[4:] *= rng.random()
    v = Fn([(q, j, k, c) for (q, j, k), c in zip(modes, co)])
    psi1 = v.lam(-1)
    # linearized equation at Theta_b = -lam e, Lambda^{-1} Theta_b = -e:
    # v_t = -( {-e, v} + {Lambda^{-1} v, -lam e} ), {p,q} = J(p,q)
    vt = J(e, v) + lam * J(psi1, e)
    for chi in (S1, N1):
        lhs = integ(vt * chi.val())
        rhs = -integ((v.val() - lam * psi1.val()) * J(e, chi))
        err2 = max(err2, abs(lhs - rhs))
    cf = lambda f: integ(v.val() * f.val()) / integ(f.val() ** 2)
    q1, n1, q3, n3, w1, w3 = map(cf, (S1, N1, S3, N3, C1, C3))
    q1t = integ(vt * S1.val()) / (2 * A0)
    n1t = integ(vt * N1.val()) / A0
    P = 3 / nu * q1 ** 2 + n1 ** 2
    Pt = 6 / nu * q1 * q1t + 2 * n1 * n1t
    form = -(a / 4) * (3 * lN / nu * q1 * n3 + n1 * (q3 - l3 * w3 + 3 * l1 * w1))
    err3 = max(err3, abs(Pt - form))
    Dp = q3 ** 2 / 3 + lN * n3 ** 2 + l1 * w1 ** 2 + l3 * w3 ** 2
    ratio = max(ratio, Pt / (a / 4 * np.sqrt(5.2964) * np.sqrt(P * Dp)))
    E = integ((v.val() - lam * psi1.val()) * v.val())
    coer = min(coer, E - A0 * (Dp - nu * P))
print("(2) max error of d/dt<v,chi> = -<Lv,J(e,chi)>: %.1e" % err2)
print("(3) max error of the formula for P': %.1e; largest P'/bound for random v: %.3f" % (err3, ratio))
K = np.array([[0, 0], [0, 0]], float)
# maximizer: bilinear form in (sqrt(3/nu) q1, n1) x (q3/sqrt3, sqrt(lN) n3, sqrt(l1) w1, sqrt(l3) w3)
A = np.array([[0, np.sqrt(3 * lN / nu), 0, 0], [np.sqrt(3), 0, 3 * np.sqrt(l1), -np.sqrt(l3)]])
s = np.linalg.svd(A, compute_uv=False)
print("    operator norm of the form: %.6f, sqrt(5.2964) = %.6f; growth rate/a on E=0: %.6f (used: 0.179)" % (s[0], np.sqrt(5.2964), s[0] * np.sqrt(nu) / 8))
print("(4) min of <Lv,v> - A0(D_+ - nu P) over random v: %.3e (must be >= 0)" % coer)
