# Curated by Paata Ivanisvili
# Hostile audit of Proposition 8 (N108, additions A2), evidence only: bodies of revolution N close to the ball in the sup norm only (edges, flat faces, vertices).
# r(N) = || grad( h_{Pi N}/pi - 2 R h_N ) || / || grad h_N ||  in L^2(S^2), <h_N> = 1.  The claim: r -> 0 when N -> B in the Hausdorff metric.
# Everything is computed from Legendre coefficients: h_{Pi N} = C S_N, C P_m = 2 pi P_m(0)/(2-m(m+1)) P_m, R P_m = P_m(0) P_m.
import numpy as np, math
MM = 4000                                                               # degrees up to MM
P0 = np.zeros(MM + 1); P0[0] = 1
for m in range(2, MM + 1, 2): P0[m] = -P0[m - 2] * (m - 1) / m          # P_m(0)
def legendre_table(t, M):                                               # yields P_m(t), m = 0..M
    a = np.ones_like(t); yield a
    b = t.copy(); yield b
    for m in range(1, M):
        a, b = b, ((2 * m + 1) * t * b - m * a) / (m + 1); yield b
def coefficients(theta, w, h, atoms, dens):
    """theta, w: quadrature on (0, pi/2) for d theta; h(theta), dens(theta) = density of S_N with respect to sigma; atoms = list of (theta, mass of the latitude pair)"""
    t = np.cos(theta); W = 2 * np.pi * np.sin(theta) * w * 2             # both hemispheres
    ta = np.cos(np.array([a[0] for a in atoms])) if atoms else np.zeros(0); ma = np.array([a[1] for a in atoms]) if atoms else np.zeros(0)
    H = np.zeros(MM + 1); S = np.zeros(MM + 1)
    for m, (P, Pa) in enumerate(zip(legendre_table(t, MM), legendre_table(ta, MM))):
        if m % 2 == 0: H[m] = (W * h * P).sum(); S[m] = (W * dens * P).sum() + (ma * Pa).sum()
    return H, S                                                          # integrals of h P_m d sigma and of P_m dS_N
def ratio(H, S):
    s = 4 * np.pi / H[0]; H = H * s; S = S * s * s                       # normalise <h> = 1
    m = np.arange(MM + 1); ev = (m % 2 == 0) & (m > 0); mm = m[ev]; lam = mm * (mm + 1.); nor = (2 * mm + 1) / (4 * np.pi)
    d = 2 * P0[ev] / (2 - lam) * (S[ev] - (2 - lam) * H[ev]); return math.sqrt((lam * nor * d**2).sum() / (lam * nor * H[ev]**2).sum()), math.sqrt((lam * nor * H[ev]**2).sum())
def quad(breaks):                                                       # Gauss nodes, at least 4 per period of P_MM on every interval of smoothness
    th, ww = [], []
    for a, b in zip(breaks[:-1], breaks[1:]):
        x, w = np.polynomial.legendre.leggauss(min(3000, 20 + int(4 * (b - a) * MM / (2 * np.pi)))); th.append((a + b) / 2 + (b - a) / 2 * x); ww.append((b - a) / 2 * w)
    return np.concatenate(th), np.concatenate(ww)
print('ball cut by |z| <= cos(a): flat faces and an edge'); 
for a in (.6, .4, .3, .2, .15, .1, .07, .05):
    th, w = quad([0, a] + list(np.linspace(a, np.pi / 2, 12))[1:]); h = np.where(th < a, np.cos(th - a), 1.); dens = np.where(th < a, 0., 1.)
    r, e = ratio(*coefficients(th, w, h, [(0., 2 * np.pi * np.sin(a)**2)], dens)); print('  a = %.2f, eta = %.4f: |grad h| = %.4f, r = %.4f' % (a, 1 - math.cos(a), e, r))
print('convex hull of the ball and +-e_3/cos(a): vertices');
for a in (.6, .4, .3, .2, .15, .1, .07, .05):
    th, w = quad([0, a] + list(np.linspace(a, np.pi / 2, 12))[1:]); h = np.where(th < a, np.cos(th) / math.cos(a), 1.); dens = np.where(th < a, 0., 1.)
    cone = np.pi * math.sin(a) * math.tan(a)                             # lateral area of the cone over the circle of radius sin a with side tan a; normals at the angle a from the axis
    r, e = ratio(*coefficients(th, w, h, [(a, 2 * cone)], dens)); print('  a = %.2f, eta = %.4f: |grad h| = %.4f, r = %.4f' % (a, 1 / math.cos(a) - 1, e, r))
print('polygon of revolution: hull of k latitude circles (all edges and conical faces)')
for k in (4, 6, 8, 12, 16, 24, 32, 48):                                  # inscribed polygon with vertices at angles (j + 1/2) pi/(2k), j = 0..2k-1, symmetric
    v = (np.arange(2 * k) + .5) * np.pi / (2 * k); nrm = (np.arange(2 * k + 1)) * np.pi / (2 * k); c = math.cos(np.pi / (4 * k))
    up = nrm <= np.pi / 2 + 1e-12; br = list(nrm[up]); th, w = quad(br); j = np.clip((th / (np.pi / (2 * k))).astype(int), 0, 2 * k - 1); h = np.cos(th - v[j]); at = [(0., 2 * np.pi * np.sin(v[0])**2)]
    for i in range(1, k + 1):                                            # frustum between v[i-1] and v[i], normal angle nrm[i]
        A = np.pi * (np.sin(v[i - 1]) + np.sin(v[i])) * 2 * math.sin(np.pi / (4 * k)); at.append((nrm[i], A if i == k else 2 * A))
    r, e = ratio(*coefficients(th, w, h, at, 0 * th)); print('  k = %2d, eta = %.4f: |grad h| = %.4f, r = %.4f' % (k, 1 - c, e, r))
print('largest |2 P_m(0)| for even m >= 4: %.4f' % max(abs(2 * P0[4::2])))
