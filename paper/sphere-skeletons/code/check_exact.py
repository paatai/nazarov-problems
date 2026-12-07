"""Exact checks for the paper "Skeletons of gravitational allocation for random
points on the sphere".  Single-threaded; needs sympy.

1. Hessians of U_A at edge midpoints and face centres of the regular
   tetrahedron, octahedron and icosahedron (Section 7, formula (7.1)).
2. The degenerate maximum of Remark 5.3: A = {+-1/sqrt3, +-i}.
3. The N = 3 family {t, -t, oo}: critical points and |R'| (Section 6).
4. Dipole and petal families: R and |R'| at the critical points (Section 7).

Run:  python3 check_exact.py
"""
import itertools
import sympy as sp


def hess_along(x0, v, pts):
    """Second derivative of U_A at the critical point x0 along the great circle
    x0 cos t + v sin t (v a unit tangent vector at x0)."""
    tot = 0
    for a in pts:
        u = sp.nsimplify(sum(x0[i] * a[i] for i in range(3)))
        w = sp.nsimplify(sum(v[i] * a[i] for i in range(3)))
        tot += u / (2 * (1 - u)) - w**2 / (2 * (1 - u) ** 2)
    return sp.radsimp(sp.simplify(tot))


def normalize(p):
    n = sp.sqrt(sum(c**2 for c in p))
    return tuple(sp.simplify(c / n) for c in p)


def grad_U(x0, pts):
    """Tangential part of sum (x0-a)/|x0-a|^2 (zero at a critical point)."""
    g = [0, 0, 0]
    for a in pts:
        d = [x0[i] - a[i] for i in range(3)]
        n2 = sum(c**2 for c in d)
        for i in range(3):
            g[i] += d[i] / n2
    dot = sum(g[i] * x0[i] for i in range(3))
    return [sp.simplify(g[i] - dot * x0[i]) for i in range(3)]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def check_solid(name, verts, edge, face):
    N = len(verts)
    print(f"--- {name}: N = {N}")
    # edge midpoint saddle
    a, b = verts[edge[0]], verts[edge[1]]
    x0 = normalize(tuple(a[i] + b[i] for i in range(3)))
    vpar = normalize(tuple(a[i] - b[i] for i in range(3)))
    vperp = normalize(cross(x0, vpar))
    assert all(sp.simplify(c) == 0 for c in grad_U(x0, verts)), "edge midpoint not critical"
    hpar = hess_along(x0, vpar, verts)
    hperp = hess_along(x0, vperp, verts)
    # mixed term vanishes (mirror symmetry); check numerically via polarisation
    vsum = normalize(tuple(vpar[i] + vperp[i] for i in range(3)))
    hsum = hess_along(x0, vsum, verts)
    mixed = sp.simplify(hsum - (hpar + hperp) / 2)
    print("  edge midpoint: along edge", hpar, "=", sp.N(hpar, 8),
          "; across", hperp, "=", sp.N(hperp, 8), "; mixed", mixed,
          "; trace", sp.simplify(hpar + hperp))
    # face centre maximum
    c = normalize(tuple(sum(verts[j][i] for j in face) for i in range(3)))
    assert all(sp.simplify(q) == 0 for q in grad_U(c, verts)), "face centre not critical"
    t1 = normalize(cross(c, (1, 0, 0)) if sp.simplify(cross(c, (1, 0, 0))[0]**2 + cross(c, (1, 0, 0))[1]**2 + cross(c, (1, 0, 0))[2]**2) != 0 else cross(c, (0, 1, 0)))
    t2 = normalize(cross(c, t1))
    h1, h2 = hess_along(c, t1, verts), hess_along(c, t2, verts)
    print("  face centre: Hessian values", h1, h2, " (expected -N/4 =", sp.Rational(-N, 4), ")")


s3 = sp.sqrt(3)
tet = [normalize(p) for p in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
check_solid("tetrahedron", tet, (0, 1), (0, 1, 2))

octa = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
check_solid("octahedron", octa, (0, 2), (0, 2, 4))

phi = (1 + sp.sqrt(5)) / 2
ico_raw = []
for s1, s2 in itertools.product([1, -1], repeat=2):
    ico_raw += [(0, s1, s2 * phi), (s1, s2 * phi, 0), (s2 * phi, 0, s1)]
ico = [normalize(p) for p in ico_raw]
# an edge: (0,1,phi) and (0,-1,phi) are at distance 2 (edge length of this model)
e0 = ico_raw.index((0, 1, phi))
e1 = ico_raw.index((0, -1, phi))
# a face containing both: third vertex (phi,0,1)
f2 = ico_raw.index((phi, 0, 1))
check_solid("icosahedron", ico, (e0, e1), (e0, e1, f2))
print("  claimed icosahedron values: -3 -+ 11*sqrt(5)/5 =",
      sp.N(-3 - 11 * sp.sqrt(5) / 5, 8), sp.N(-3 + 11 * sp.sqrt(5) / 5, 8))

# 2. degenerate maximum
print("--- Remark 5.3")
z, x, y = sp.symbols("z x y")
p = (z**2 - sp.Rational(1, 3)) * (z**2 + 1)
N = 4
R = sp.simplify(sp.diff(p, z) / (N * p - z * sp.diff(p, z)))
print("  R =", sp.factor(R), "; R(0) =", R.subs(z, 0), "; R'(0) =", sp.diff(R, z).subs(z, 0))
U = sp.log(sp.Abs(p.subs(z, x + sp.I * y))) - 2 * sp.log(1 + x**2 + y**2)
P2 = sp.expand((p.subs(z, x + sp.I * y)) * sp.conjugate(p.subs(z, x + sp.I * y)))
P2 = sp.simplify(sp.expand(P2.subs({sp.conjugate(x): x, sp.conjugate(y): y})))
Uexp = sp.Rational(1, 2) * sp.log(P2) - 2 * sp.log(1 + x**2 + y**2)
t = sp.symbols("t")
ser = sp.series(Uexp.subs({x: t * x, y: t * y}), t, 0, 6).removeO()
ser = sp.expand(sp.simplify(ser - Uexp.subs({x: 0, y: 0})))
print("  U(z)-U(0) up to order 5 (t = scaling):", sp.collect(ser, t))

# 3. N = 3 family {t,-t,oo}
print("--- N = 3 family {t,-t,oo}")
tt = sp.symbols("t", positive=True)
p = z**2 - tt**2
R = sp.simplify(sp.diff(p, z) / (3 * p - z * sp.diff(p, z)))
Rp = sp.simplify(sp.diff(R, z))
print("  R =", R, "; R' =", sp.factor(Rp))
x0 = sp.sqrt(2 + 3 * tt**2)
y0 = sp.sqrt(2 - 3 * tt**2)
for name, pt in [("0", 0), ("x0", x0), ("i*y0", sp.I * y0)]:
    fix = sp.simplify(R.subs(z, pt) - sp.conjugate(pt))
    print(f"  {name}: R(z)-conj(z) = {fix}; |R'| = {sp.simplify(sp.Abs(Rp.subs(z, pt)))}")

# 4. dipole and petals
print("--- dipole")
Nn, r = 5, sp.Rational(1, 2)
p = z**Nn - r**Nn
R = sp.simplify(sp.diff(p, z) / (Nn * p - z * sp.diff(p, z)))
print("  N = 5, r = 1/2: R =", R)
rho = r ** sp.Rational(Nn, Nn - 2)
sk = rho * sp.exp(sp.I * sp.pi / Nn)
print("  s_0 fixed:", sp.simplify(sp.N(R.subs(z, sk) - sp.conjugate(sk), 20)),
      "|R'(s_0)| =", sp.N(sp.Abs(sp.diff(R, z).subs(z, sk)), 15))
print("--- petals")
for m in [2, 3, 4, 5]:
    Nn = m + 1
    h = sp.symbols("rho", positive=True)
    # threshold 2(m-2)^((m-2)/2), with 0^0 = 1
    thr = 2 if m == 2 else 2 * (m - 2) ** sp.Rational(m - 2, 2)
    r = sp.nsimplify(1.2 * (float(thr) / Nn) ** (1.0 / m))  # just above threshold
    p = z**m - r**m
    R = sp.simplify(sp.diff(p, z) / (Nn * p - z * sp.diff(p, z)))
    rho0 = sp.nsolve(h ** (m - 2) * (h**2 - m) - Nn * r**m, h, m + 1)
    val = sp.N(sp.Abs(sp.diff(R, z).subs(z, rho0)), 15)
    print(f"  m = {m}: rho0 = {sp.N(rho0, 10)} > r = {sp.N(r, 6)}; |R'(rho0)| = {val};"
          f" rho0^2 - m + 1 = {sp.N(rho0**2 - m + 1, 15)}; |R'(0)| = {sp.N(sp.Abs(sp.diff(R, z).subs(z, 0)), 6)}")
