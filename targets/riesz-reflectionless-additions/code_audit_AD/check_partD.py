# Curated by Paata Ivanisvili
# Tests of Part D (N054): (C nu)^2 = sum m_j^2 (z-z_j)^(-2), nu(C)^2 = sum m_j^2.
import numpy as np

rng = np.random.default_rng(3)
N = 4000
th = (np.arange(N) + 0.5) * np.pi / N          # Gauss-Chebyshev angles


def example1():
    """atoms 1 at +1 and -1, density -(sqrt2/pi) sqrt(1-t^2)/(1+t^2) dt on the segment [-i,i];
    C nu = sqrt2 sqrt(z^2+1)/(z^2-1). C_* nu is bounded on the support."""
    t = np.cos(th)
    w = -(np.sqrt(2) / np.pi) * np.sin(th) ** 2 / (1 + t * t) * np.pi / N
    pts, mass = 1j * t, w
    C = lambda z: 1 / (z - 1) + 1 / (z + 1) + np.sum(mass / (z - pts))
    print("example 1: total mass", 2 + mass.sum(), " sqrt(sum m_j^2) =", np.sqrt(2))
    print("   C(nu) at the atoms:", 0.5 + np.sum(mass / (1 - pts)), -0.5 + np.sum(mass / (-1 - pts)))
    # principal value on the segment at the Chebyshev points of the second family (midpoints in the angle)
    s = np.cos(np.arange(1, N) * np.pi / N)[::500]
    pv = [2j * x / (-x * x - 1) + np.sum(mass / (1j * x - pts)) for x in s]
    print("   C(nu) on the segment, max modulus at sample points:", np.abs(pv).max())
    z = rng.normal(size=6) + 1j * rng.normal(size=6)
    err = [abs(C(q) ** 2 - (1 / (q - 1) ** 2 + 1 / (q + 1) ** 2)) for q in z]
    print("   max error of the formula at random points:", max(err))
    # C_* on the segment is bounded: check sup over eps numerically at points near the end i
    for x in (0.9, 0.99, 0.999, 0.9999):
        dist = np.abs(1j * x - pts)
        o = np.argsort(-dist)
        cum = np.cumsum((mass / (1j * x - pts))[o]) + 2j * x / (-x * x - 1)
        print(f"   C_* nu at {x}i (atoms farther than the arc): {np.abs(cum).max():.3f}")


def example2():
    """three complex atoms and two arcs joining the zeros of Q = sum m_j^2/(z-z_j)^2 (complex solution)"""
    zj = np.array([0.0, 2.0 + 0.3j, 0.7 + 1.9j])
    mj = np.array([1.0 + 0.4j, -0.6 + 1.1j, 0.8 - 0.5j])
    P = np.zeros(1, complex)
    for k in range(3):
        o = [zj[i] for i in range(3) if i != k]
        P = np.polyadd(P, mj[k] ** 2 * np.poly(o + o))
    p = np.roots(P)
    c = np.sqrt(P[0])
    # pair the zeros by straight segments; rho = product of sqrt((z-p)(z-q)) with cuts on the segments
    best = None
    for (a, b) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
        segs = [(p[a[0]], p[a[1]]), (p[b[0]], p[b[1]])]
        d = np.linspace(0, 1, 200)
        S = [u + d * (v - u) for u, v in segs]
        gap = min(np.abs(S[0][:, None] - S[1][None]).min(), min(np.abs(q - zj[:, None]).min() for q in S))
        if best is None or gap > best[0]:
            best = (gap, segs)
    gap, segs = best

    def root(z, u, v):
        m, h = (u + v) / 2, (v - u) / 2
        y = (z - m) / h
        return h * np.sqrt(y - 1) * np.sqrt(y + 1)
    s = lambda z: c * root(z, *segs[0]) * root(z, *segs[1]) / np.prod([z - q for q in zj], axis=0)
    # atoms = residues; density on the segment u..v : (i/2pi)(s_- - s_+) dw, computed from the jump
    atoms = np.array([(s(q + 1e-6) * 1e-6 + s(q - 1e-6) * (-1e-6)) / 2 for q in zj])
    tot = atoms.sum()
    pieces = []
    for k, (u, v) in enumerate(segs):
        m, h = (u + v) / 2, (v - u) / 2
        x = np.cos(th)
        w = m + h * x
        other = root(w, *segs[1 - k])
        # upper side of the cut: y = x + i0: sqrt(y-1) sqrt(y+1) = i sqrt(1-x^2)
        splus = c * h * 1j * np.sin(th) * other / np.prod([w - q for q in zj], axis=0)
        # C nu jumps by s_+ - s_- = -2 pi i g for nu = g dw
        g = -2 * splus / (2j * np.pi)
        pieces.append((w, g * h * np.sin(th) * np.pi / N))
        tot += pieces[-1][1].sum()
    C = lambda z: np.sum(atoms / (z - zj)) + sum(np.sum(q / (z - w)) for w, q in pieces)
    print("example 2: distance of the arcs from each other and from the atoms:", round(gap, 3))
    print("   residues / masses:", np.round(atoms / mj, 6))
    z = np.array([3 + 3j, -2 + 1j, 1 - 2j, 5.0])
    print("   |C nu - s| at test points:", [f"{abs(C(q) - s(q)):.1e}" for q in z])
    print("   nu(C)^2 =", np.round(tot ** 2, 8), "  sum m_j^2 =", np.round(np.sum(mj ** 2), 8))
    print("   C(nu) at the atoms:", [f"{abs(sum(atoms[i]/(zj[k]-zj[i]) for i in range(3) if i != k) + sum(np.sum(q/(zj[k]-w)) for w, q in pieces)):.1e}" for k in range(3)])


def example3():
    """positive solution with an atom whose C_* is NOT integrable: atom m at 0 and
    (1/pi)(M x^2 - m a b)/(|x| sqrt((x^2-a^2)(b^2-x^2))) on a<|x|<b.  The formula must fail."""
    a, b, m, M = 1.0, 2.0, 0.7, 2.0
    # x^2 = (a^2+b^2)/2 + (b^2-a^2)/2 cos(th): dx/(sqrt(..)) = dth/(2x)
    x = np.sqrt((a * a + b * b) / 2 + (b * b - a * a) / 2 * np.cos(th))
    w = (M * x * x - m * a * b) / (np.pi * x) / (2 * x) * np.pi / N
    x2 = np.concatenate([x, -x])
    w2 = np.concatenate([w, w])
    print("example 3: density positive:", bool(np.all(w > 0)), " total mass", m + w2.sum(), "= M;  M^2 =", M * M, " m^2 =", m * m)
    # principal value on the support at the midpoints of the angle grid
    y = np.sqrt((a * a + b * b) / 2 + (b * b - a * a) / 2 * np.cos(np.arange(1, N) * np.pi / N))[::400]
    print("   C(nu) on the support:", np.abs([m / q + np.sum(w2 / (q - x2)) for q in y]).max())
    for lev in (1e-2, 1e-4, 1e-6):
        n = 400000
        t = (np.arange(n) + 0.5) * np.pi / n
        # integral of C_* over |x|>a+lev is of the order int dx/(x-a): logarithmic growth
        xx = a + lev
        print(f"   lower bound |C_eps nu| at distance {lev} from the end point, eps = {lev}: ", end="")
        X = np.sqrt((a * a + b * b) / 2 + (b * b - a * a) / 2 * np.cos(t))
        W = (M * X * X - m * a * b) / (np.pi * X) / (2 * X) * np.pi / n
        far = np.abs(xx - X) > lev
        val = m / xx + np.sum((W / (xx - X))[far]) + np.sum(W / (xx + X))
        print(f"{abs(val):.3f},  times sqrt(distance) = {abs(val)*np.sqrt(lev):.4f}")


example1()
example2()
example3()
