# Curated by Paata Ivanisvili
"""Paper audit 1, second set (numerical evidence only; own code).
(a) Section 8: J(f) is invariant under permutations, J(B Phi) = J(G0 Phi) = sum over odd polynomials, for a random Phi.
(b) Proposition 6.3: the triple integral of |Sigma_G - Sigma_Gn| for a random Cantor measure of dimension s = 3.5 in R^4."""
import numpy as np

rng = np.random.default_rng(1604)
X, W = np.polynomial.legendre.leggauss(28)


def box(a1, b1, a2, b2, F):
    x = (b1-a1)/2*X+(a1+b1)/2
    y = (b2-a2)/2*X+(a2+b2)/2
    A, B = np.meshgrid(x, y, indexing="ij")
    return (b1-a1)*(b2-a2)/4*(W[:, None]*W[None, :]*F(A, B)).sum()


def cyl(F, d):
    """integral over R x S^(d-1) of F(t, theta), t of both signs, without the area of S^(d-2).
    Graded boxes in polar coordinates at (0,0); graded boxes at theta = pi."""
    g = lambda t, th: (F(t, th)+F(-t, th))*np.sin(th)**(d-2)
    I = 0.
    cut = [0]+[2.**(-k) for k in range(16, -1, -1)]
    ang = [0]+[np.pi/2*2.**(-k) for k in range(12, -1, -1)]
    for a, b in zip(cut[:-1], cut[1:]):
        for a2, b2 in zip(ang[:-1], ang[1:]):
            I += box(a, b, a2, b2, lambda rho, ph: rho*g(rho*np.cos(ph), rho*np.sin(ph)))
    gr = [0]+[2.**(-k) for k in range(14, -1, -1)]              # distance of theta to pi, in units of the length of the interval
    for a, b in zip(gr[:-1], gr[1:]):
        # 0<t<1, theta from sqrt(1-t^2) to pi; t = sin(v)
        I += box(0, np.pi/2, a, b, lambda v, w: np.cos(v)*(np.pi-np.cos(v))*g(np.sin(v), np.pi-w*(np.pi-np.cos(v))))
    for a1, b1 in ((1, 3), (3, 8), (8, 20), (20, 60), (60, 160)):
        for a, b in zip(gr[:-1], gr[1:]):
            I += box(a1, b1, a*np.pi/2, b*np.pi/2, lambda t, w: g(t, np.pi-w)+g(t, w))
    return I


def Dsq(t, th):
    return 4*np.sinh(t/2)**2+4*np.sin(th/2)**2


def data(t, th):
    """squares of the sides and the numbers (sides at the vertex) * cos(angle) at x, y, z, for |y|^2 = e^t, |z|^2 = e^-t, angle th at x = 0"""
    u = 2*np.sin(th/2)**2
    return dict(P=np.exp(t), Q=np.exp(-t), R=Dsq(t, th), x=1-u, y=np.expm1(t)+u, z=np.expm1(-t)+u, D2=np.sin(th)**2)


def B(v, S, s):
    """printed definition (1.4) at the vertex v: 4 Delta^(3-s) cos(v) cos(difference of the other two angles)/(pqr)^2"""
    o = [w for w in "xyz" if w != v]
    return 4*S["D2"]**((3-s)/2)*S[v]*(S[o[0]]*S[o[1]]+S["D2"])/(S["P"]*S["Q"]*S["R"])**2


print("(a) d, s, exponents: J(B Phi) with B at the vertices x, y, z;  J(G0 Phi)")
for d, s, sig in ((6, 4.2, (.5, .6, .7)), (5, 3.5, (.3, .5, .7)), (8, 5.5, (.4, 1., 1.1)), (7, 3.2, (.8, 1.2, 1.8))):
    assert abs(sum(sig)-(d-s)) < 1e-12 and max(sig) < (d-s)/2
    perms = {(sig[i], sig[j], sig[k]) for i in range(3) for j in range(3) for k in range(3) if len({i, j, k}) == 3}

    def Phi(S):
        return sum(S["P"]**(-a)*S["Q"]**(-b)*S["R"]**(-c) for a, b, c in perms)

    def F(v):
        def f(t, th):
            S = data(t, th)
            return (4*S["D2"]**((3-s)/2)*S["x"] if v == "G" else B(v, S, s))*Phi(S)
        return f
    v = [cyl(F(w), d) for w in ("x", "y", "z", "G")]
    print("   d=%d s=%.1f %s: %s" % (d, s, sig, "  ".join("%.7f" % u for u in v)), flush=True)

# ------------------------------------------------------------------------------------------------ (b)
s, d, a = 3.5, 4, .25
h = 16**(-1/s)                                                  # each cube has 16 children of side 16^(-1/3.5) = 0.4529 (corners would need h<1/2)


def cantor(gen):
    pts = np.zeros((1, d))
    size = 1.
    for _ in range(gen):
        new = []
        for p in pts:                                           # children at the 16 corners, each shifted at random
            c = np.array(np.meshgrid(*[[0, 1]]*d, indexing="ij")).reshape(d, -1).T
            new.append(p+c*(size*(1-h))+rng.uniform(-1, 1, c.shape)*size*(1-2*h)/2)
        pts = np.concatenate(new)
        size *= h
    return pts, size


def ck(n):
    c = [1.]
    for k in range(1, n):
        c.append(c[-1]*(a+k-1)/k)
    return np.array(c)


pts, size = cantor(3)
N = len(pts)
delta = size
D = np.sqrt(((pts[:, None, :]-pts[None, :, :])**2).sum(-1))
rad = delta*np.exp(np.linspace(0, np.log(200/delta), 400))
th = np.array([(D < r).sum(1)/N/r**s for r in rad])
Wd = (th**2).mean(1)[:-1]@np.diff(np.log(rad))
growth = th.max()
print("(b) N=%d points, delta=%.4f, growth constant %.2f, W_delta=%.3f" % (N, delta, growth, Wd), flush=True)
cen = rng.choice(N, 6, replace=False)
sub = rng.choice(N, 1024, replace=False)                        # y runs through all points, z through a random quarter
ns = (1, 4, 16, 64)
res = np.zeros(len(ns))
for i in cen:
    p = D[i][:, None]
    q = D[i][None, sub]
    r = D[:, sub]
    ok = (p > delta) & (q > delta) & (r > delta)
    v = (pts-pts[i])/np.maximum(D[i], 1e-300)[:, None]
    ca = np.clip(v@v[sub].T, -1, 1)
    with np.errstate(all="ignore"):
        cb = np.clip((p*p+r*r-q*q)/(2*p*r), -1, 1)
        cg = np.clip((q*q+r*r-p*p)/(2*q*r), -1, 1)
        for j, n in enumerate(ns):
            c = ck(n)

            def Dn(x):
                return 4*x*((1-x*x)**(-a)-np.polyval(c[::-1], x*x))
            f = (p*q)**(-s)*Dn(ca)+(p*r)**(-s)*Dn(cb)+(q*r)**(-s)*Dn(cg)
            res[j] += np.abs(np.where(ok, f, 0.)).sum()/N/len(sub)/len(cen)
print("   triple integral of |Sigma_G-Sigma_Gn| over U_delta, divided by W_delta + Lambda^2 nu(R^d):")
for n, v in zip(ns, res):
    print("   n=%3d: %.4f   times n^(1/2): %.3f" % (n, v/(Wd+growth**2), v/(Wd+growth**2)*np.sqrt(n)))
