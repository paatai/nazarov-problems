# Curated by Paata Ivanisvili
# Own check of the planar table (constructor_A.md, Section 5) with other formulas.  usage: python3 check_table.py table.bin  (table.bin is written by code_A/make_table.py; writes own_table.npz, own_table.bin)
# V(f1,f2) = int_Q (<x,n>-g) r ds dr, Q = conv(I, arc), is computed by a fan from the ORIGIN (two triangles and a cone over the arc), not by Green's formula.
import sys, numpy as np
NK, K0 = 3601, 600; raw = np.fromfile(sys.argv[1]); U = raw[:91*NK].reshape(91, NK); MS = raw[91*NK:]
kap = (np.arange(NK)-K0)/1000.; R = np.sqrt(1+kap**2); pm = np.arccos(-kap/R)
def arc(g, k, R, s, c, f):                       # primitive of (<X,n>/4-g/3) r |X x X'|, X=(R sin f, k+R cos f), |X x X'| = R(R+k cos f)
    S, C = np.sin(f), np.cos(f); C2 = (f+S*C)/2; C3 = S-S**3/3; SC = S*S/2; SC2 = -C**3/3; S1 = -C; C1 = S
    a, b = k*k*c/4-g*k/3+k*0, 0                  # expand (s R sin/4 + c(k+R cos)/4 - g/3)(k+R cos)(R+k cos)
    A0, A1 = c*k/4-g/3, c*R/4                    # A0 + A1 cos + B sin
    B = s*R/4; p0, p1, p2 = k*R, R*R+k*k, k*R    # (k+R cos)(R+k cos) = p0 + p1 cos + p2 cos^2
    return R*(A0*(p0*f+p1*C1+p2*C2)+A1*(p0*C1+p1*C2+p2*C3)+B*(p0*S1+p1*SC+p2*SC2))
def V(g, k, R, s, c, f1, f2):
    def tri(x0, f):                              # triangle 0,(x0,0),X : area*(1/12)(u_X r+(u_0+u_1+u_X) r), area = r/2
        X = s*R*np.sin(f)+c*(k+R*np.cos(f)); r = k+R*np.cos(f); return r*r/24*(-g+(s*x0-g)+2*(X-g))
    return tri(1., f2)+tri(-1., f1)+arc(g, k, R, s, c, f2)-arc(g, k, R, s, c, f1)
worst = -9; low = 9; xm = 9; nrev = 0; M = np.zeros_like(U)
for i in range(91):
    s, c = np.sin(np.radians(i)), np.cos(np.radians(i))
    def sup(g):
        xL, xR = ((4*g+s)/3-k*c)/R, ((4*g-s)/3-k*c)/R; f2 = np.minimum(np.radians(i)+np.arccos(np.clip(xR, -1, 1)), pm); f1 = np.maximum(np.radians(i)-np.arccos(np.clip(xL, -1, 1)), -pm)
        empty = (xL >= 1) | (f1 >= pm); return np.where(empty, -1., V(g, k, R, s, c, np.minimum(f1, f2), f2)), xL, xR, f1, f2
    k = kap; a, b = np.full(NK, s/2+1e-12), np.full(NK, 6.)
    for _ in range(60):
        m = (a+b)/2; pos = sup(m)[0] > 0; a = np.where(pos, m, a); b = np.where(pos, b, m)
    M[i] = b; d = U[i]-M[i]; worst = max(worst, d.max()); low = min(low, d.min()); v, xL, xR, f1, f2 = sup(U[i])
    xm = min(xm, xR.min(), xL.min()); nrev += int(((f1 >= pm) & (xL < 1)).sum())
print('U_ij minus own value of the planar maximum: between %.3g and %.3g (must be positive)' % (low, worst))
print('smallest value of x = ((4U-+sin)/3 - kappa cos)/R over all nodes: %.4f (x>=0: the sets J\', J\'\' of Lemma 3 are intervals)' % xm)
print('nodes where J\' lies completely to the right of the arc (kappa<0; phi_1 does not exist, Lemma 3 applies, V has no meaning there):', nrev)
# mass of D(kappa) by quadrature
x, w = np.polynomial.legendre.leggauss(200); H = kap+R; t = (x+1)/2*np.pi/2; m2 = np.array([(w*np.pi/4*2*h*np.sin(t)*np.cos(t)*2*(h*np.sin(t)**2)*np.sqrt(np.maximum(1+2*q*h*np.sin(t)**2-(h*np.sin(t)**2)**2, 0))).sum() for h, q in zip(H, kap)])
print('mass table minus quadrature: between %.2g and %.2g' % ((MS-m2).min(), (MS-m2).max()))
# Lemma 3 itself: maximum over ALL pairs (f1,f2) on a grid, and random convex polygons Q, against U at random nodes
rng = np.random.default_rng(4); w1 = w2 = 9
for _ in range(1500):
    i, j = rng.integers(0, 91), rng.integers(0, NK); s, c = np.sin(np.radians(i)), np.cos(np.radians(i)); g = U[i, j]; f = np.linspace(-pm[j], pm[j], 161); F1, F2 = np.meshgrid(f, f, indexing='ij'); ok = F1 < F2
    w1 = min(w1, -V(g, kap[j], R[j], s, c, F1[ok], F2[ok]).max())
    n = rng.integers(1, 7); ph = rng.uniform(-pm[j], pm[j], n); q = rng.choice([1, 1, rng.uniform(.3, 1)], n); P = np.vstack([[[-1, 0], [1, 0]], np.c_[q*R[j]*np.sin(ph), q*(kap[j]+R[j]*np.cos(ph))]]); 
    from scipy.spatial import ConvexHull
    try: h = P[ConvexHull(P).vertices]
    except Exception: continue
    x0 = h[0]; mu = 0; mom = np.zeros(2)
    for A, B in zip(h[1:-1], h[2:]):
        ar = abs((A-x0)[0]*(B-x0)[1]-(A-x0)[1]*(B-x0)[0])/2; T = np.array([x0, A, B]); mu += ar*T[:, 1].mean(); mom += ar/12*(T.T@T[:, 1]+T.sum(0)*T[:, 1].sum())
    w2 = min(w2, g-(mom@[s, c])/mu)
print('smallest -V over all grid pairs at 1500 random nodes: %.2e (>0); smallest U - functional for random polygons: %.2e (>0)' % (w1, w2))
# supplement S1: W(theta)=V for kappa=0, g=c_3
from scipy.optimize import brentq
t0 = brentq(lambda t: 3*(t-np.sin(t)*np.cos(t))-np.cos(t)**3, .1, 1.5, xtol=1e-15); c3 = .75*np.cos(t0)
def W(t): s, c = np.sin(t), np.cos(t); return V(c3, 0., 1., s, c, t-np.arccos((4*c3+s)/3), t+np.arccos((4*c3-s)/3))
print('S1: W(0) = %.1e, W/theta^2 at .1, .3, 1 degrees:' % W(0.), [round(float(W(np.radians(x))/np.radians(x)**2), 5) for x in (.1, .3, 1)], '; M(0,1 deg)/cos(.5 deg) = %.7f < c_3 = %.7f' % (M[1:, 600].max()/np.cos(np.radians(.5)), c3))
np.savez('own_table.npz', M=M)
# table for indep.cpp and indep_A.cpp: own values + 2e-7, masses + 1e-8
with open('own_table.bin', 'wb') as fo: (M+2e-7).astype('f8').tofile(fo); (m2+1e-8).astype('f8').tofile(fo)
