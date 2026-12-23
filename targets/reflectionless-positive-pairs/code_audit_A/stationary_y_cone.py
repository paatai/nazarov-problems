# Curated by Paata Ivanisvili
# Check of the identity (6.6) (proof of Theorem 3 (a)) for a stationary V with an edge which lives on a part of the support of mu only.
# n = 2, d = 3.  Y, Y' = two systems of three half-planes meeting at 120 degrees, with different edges R e and R e' through 0;
# mu = H^2 on Y u Y',  V = sum_i w_i H^2 on the i-th half-plane of Y.  V is stationary iff w_1 = w_2 = w_3.  mu is not reflectionless and u is not constant
# on Y; then the term of (6.6) at s_1 -> 0 has the limit int zeta u |x|^{-n-1} dV.  All sets are cones, u(0) = 0, so q = 0 and the fluxes through the two
# shells cancel.  Per unit of log-scale (6.6) reads
#     L := int_0^oo s (1+s^2)^(-3/2) int_link D(theta,s) dtheta ds  =  R := int_link u dtheta      (link of V, weights w_i),
# D(theta,s) = 3 int |y^perp|^2 (|theta-y|^2+s^2)^(-5/2) dmu(y),   u(theta) = int_{link of mu} (1 + B log(1-B)) dg,   B = theta.g .
# For a single half-plane V is not stationary, the edge contributes, and L = R must fail.
import numpy as np
from scipy.integrate import quad
gx, gw = np.polynomial.legendre.leggauss(8)
def nodes(e):
    e = np.asarray(e, float); a, b = e[:-1, None], e[1:, None]
    return ((a + b)/2 + (b - a)/2*gx).ravel(), ((b - a)/2*gw).ravel()
def graded(pts, m):       # nodes on [pts[0], pts[-1]], graded at all points of pts
    out = [np.array([pts[0]])]
    for a, b in zip(pts[:-1], pts[1:]):
        g = (b - a)/2*2.0**-np.arange(0, m); out += [a + g[::-1], (b - g)[1:], np.array([b])]
    return nodes(np.concatenate(out))
def J(B, A):              # int_0^oo r^3 (r^2 - 2 B r + A)^(-5/2) dr
    D = A - B*B; q = np.sqrt(D); x = -B/q; v = np.sqrt(D/A); v3 = v*v*v; B2 = B*B
    return (B2*B*(2 - x*v3 - 2*x*v)/3 + B2*q*v3 + B*D*(1 - x*x*x*v3) + D*q*(v - v3/3))/(D*D)
for B, A in ((.3, 1.2), (-.8, 1.01), (.95, 1.1)):
    v = quad(lambda r: r**3*(r*r - 2*B*r + A)**-2.5, 0, 5, limit=200)[0] + quad(lambda r: r**3*(r*r - 2*B*r + A)**-2.5, 5, np.inf)[0]
    print("closed form of the radial integral: %.8f  quadrature %.8f" % (J(B, A), v), flush=True)
def system(e, phase):     # edge e, unit vectors of the three half-planes
    e = np.array(e, float); e /= np.linalg.norm(e); a = np.cross(e, [0.3, -0.5, 0.8]); a /= np.linalg.norm(a); b = np.cross(e, a)
    return e, [np.cos(t)*a + np.sin(t)*b for t in phase + 2*np.pi/3*np.arange(3)]
e, E = system([1, 0, 0], 0.2); e1, E1 = system([0.6, 0.7, -0.2], 0.5)
S, WS = nodes(np.concatenate([[0], 2.0**-np.arange(9, -1, -1.0), [2, 3.5, 6, 11, 22, 60, 200, 1500, 2e4, 1e6]]))
def link(ax, v, pts):
    a, w = graded(pts, 14); return np.outer(np.cos(a), ax) + np.outer(np.sin(a), v), w
res = []
for i in range(3):
    nu = np.cross(e, E[i]); cuts = []; others = [link(e, E[j], [0, np.pi]) for j in range(3) if j != i]
    for v in E1:
        c = np.cross(nu, np.cross(e1, v)); c /= np.linalg.norm(c); c = c if c @ E[i] > 0 else -c
        if c @ v > 0: cuts.append(np.arctan2(c @ E[i], c @ e)); others.append(link(e1, v, [0, np.arctan2(c @ v, c @ e1), np.pi]))
        else: others.append(link(e1, v, [0, np.pi]))
    th, wth = graded([0] + sorted(cuts) + [np.pi], 6); T = np.outer(np.cos(th), e) + np.outer(np.sin(th), E[i])
    L = 0.0
    for s, ws in zip(S, WS):
        L += ws*s*(1 + s*s)**-1.5*sum(wth @ (3*(w*(g @ nu)**2*J(np.clip(T @ g.T, -1, 1), 1 + s*s)).sum(1)) for g, w in others)
    R = 0.0
    for g, w in others:
        d2 = np.maximum(((T[:, None, :] - g[None, :, :])**2).sum(2), 1e-300); R += wth @ (w*(1 + (1 - d2/2)*np.log(d2/2))).sum(1)
    for t, wt in zip(th, wth):       # the own half-plane
        a, wa = nodes(np.concatenate([[0], (t - t*2.0**-np.arange(1, 30)), [t], (t + (np.pi - t)*2.0**-np.arange(29, 0, -1.0)), [np.pi]]))
        d2 = np.maximum(4*np.sin((a - t)/2)**2, 1e-300); R += wt*(wa @ (1 + (1 - d2/2)*np.log(d2/2)))
    res.append((L, R)); print("half-plane %d alone (not stationary): L = %.5f  R = %.5f  difference %.5f" % (i + 1, L, R, L - R), flush=True)
L, R = np.sum(res, axis=0)
print("V = H^2 on Y (stationary):             L = %.5f  R = %.5f  difference %.5f" % (L, R, L - R))
