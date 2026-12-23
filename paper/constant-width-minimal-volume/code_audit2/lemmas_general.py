"""Section 3 and Section 4: exact identities, then numerical tests (floating point, evidence only)."""
from fractions import Fraction as Q
import numpy as np
from math import lgamma, log, pi, sqrt, exp
from scipy.optimize import minimize_scalar, brentq
from scipy.special import erfc, logsumexp
rng = np.random.default_rng(1)
# ---------- Lemma 4.1, exact
al, be, z = Q(14, 25), Q(7, 25), Q(9, 40)
assert al**2+2*al*be == 2*al**2 and Q(8, 3)*Q(3, 4)**2 == Q(3, 2)
c0 = Q(3, 2)+Q(8, 3)+4*z; ch = -2-Q(8, 3)*2*z; cs = z+Q(8, 3)*z*z; cb = -z
assert (c0, ch, cs, cb) == (Q(76, 15), -Q(16, 5), Q(9, 25), -Q(9, 40))
K0 = al**2+al*c0+4*be; Kh = 2*al*be+al*ch; Ks = be**2+al*cs-be; Kb = 1+al*cb-be
print('Lemma 4.1: constant %.6f, h %s, s %s, b %s; bound at h = 0.99, b = 2: %.6f < 4: %s' % (K0, float(Kh), Ks, float(Kb), K0+Kh*Q(99, 100)+2*Kb, K0+Kh*Q(99, 100)+2*Kb < 4)); assert Ks == 0 and K0 < Q(4271, 1000)


# worst case: maximum of |alpha u+beta p-q|^2 for <p,u> = h, |p|^2 <= 2, |q|^2 <= 2, |p-q| <= 2 (and, with opp, |p-2u-q| <= 2)
def worst(a, b, h=1.0, opp=False, m=41):
    # <v,q> minimal, v = a u+b p; for fixed s = |p|^2 the minimum over q of |q-v|^2 is a maximum of a convex function on a convex set: extreme points of the set in span(u,p) plus one more dimension
    best = 0
    for s in np.linspace(h*h, 2, m):
        p = np.array([h, sqrt(max(s-h*h, 0)), 0.]); u = np.array([1., 0, 0]); v = a*u+b*p
        T = np.linspace(0, 2*pi, 1441); C = np.array([(0., 0., 0.), p]+([p-2*u] if opp else [])); r = [sqrt(2), 2]+([2] if opp else [])
        for i in range(len(C)):                       # points on the circle number i in the plane span(u,p)
            q = C[i]+r[i]*np.c_[np.cos(T), np.sin(T), 0*T]; ok = np.all([np.linalg.norm(q-C[j], axis=1) <= r[j]+1e-9 for j in range(len(C))], axis=0)
            if ok.any(): best = max(best, np.max(np.sum((q[ok]-v)**2, axis=1)))
            for j in range(i):                        # and on the intersection of two spheres (a circle)
                d = C[j]-C[i]; D = np.linalg.norm(d); t = (D*D+r[i]**2-r[j]**2)/(2*D); R2 = r[i]**2-t*t
                if D > 0 and R2 >= 0:
                    e = d/D; f = np.array([-e[1], e[0], 0]); q = C[i]+t*e+sqrt(R2)*(np.cos(T)[:, None]*f+np.sin(T)[:, None]*np.array([0, 0, 1.])); ok = np.all([np.linalg.norm(q-C[k], axis=1) <= r[k]+1e-9 for k in range(len(C))], axis=0)
                    if ok.any(): best = max(best, np.max(np.sum((q[ok]-v)**2, axis=1)))
    return best


print('worst case of |S(u)-q| for alpha = .56, beta = .28: h = 1: %.5f, h = .99: %.5f' % (sqrt(worst(.56, .28)), sqrt(worst(.56, .28, .99))))
for opp in (False, True):
    res = []
    for b in np.arange(0, .62, .02):
        g = lambda a: worst(a, b, opp=opp, m=21)-4
        if g(.2) < 0: a = brentq(g, .2, .9, xtol=1e-7); res.append((sqrt(a*a+2*a*b), a, b))
    m = max(res); fine = []
    for b in np.arange(m[2]-.02, m[2]+.021, .004): a = brentq(lambda a: worst(a, b, opp=opp, m=61)-4, .2, .9, xtol=1e-8); fine.append((sqrt(a*a+2*a*b), a, b))
    print('best sqrt(alpha^2+2 alpha beta)%s: %.5f at alpha = %.4f, beta = %.3f; beta = 0: %.5f' % ((' with the point p(-u) as well' if opp else '',)+max(fine)+(res[0][0],)))

# ---------- Lemma 3.1 and Theorem 1.3
S = np.linspace(0, 1, 200001)[1:]


def I_from_volume(lv, R, t):           # log of int 2ts e^{t(4-s^2)} |{F<=s}| ds, lv(s) = log volume
    s = np.linspace(R, R+6/sqrt(t)+4, 60001); return logsumexp(np.log(2*t*s)+t*(4-s*s)+lv(s))+log(s[1]-s[0])


lk = lambda n: n/2*log(pi)-lgamma(n/2+1)
print('ball: n, best log(I/|K|), log(6 sqrt n), Theta, n beta/4 = n/4')
for n in (1, 2, 3, 10, 100, 1000):
    lv = lambda s: lk(n)+n*np.log(np.maximum(s-1, 1e-300)); f = lambda x: I_from_volume(lv, 1+1e-12, exp(x))-lk(n)
    b = min((f(x), x) for x in np.r_[np.linspace(-4, log(n)+2, 60), log(n/4)+np.linspace(-.3, .3, 61)]); atl = f(log(n/4)); th = sqrt(n/(2*pi*np.e))*exp((b[0]+lk(n))/n)
    assert atl <= log(1+4*sqrt(pi*n/4))+1e-6 and atl <= log(6*sqrt(n)); print('  %5d %.4f %.4f %.5f  (t of the lemma: %.4f)' % (n, b[0], log(6*sqrt(n)), th, atl))
V = 2/sqrt(3)*np.array([[np.cos(a), np.sin(a)] for a in (pi/2, pi/2+2*pi/3, pi/2+4*pi/3)]); g = np.linspace(-5, 5, 1601); X, Y = np.meshgrid(g, g)       # Reuleaux triangle of width 2
P = np.c_[X.ravel(), Y.ravel()]; F = np.max([np.linalg.norm(P-v, axis=1) for v in V], axis=0)                                                       # distance to the vertices
ang = [(V[i], np.arctan2(*(V[(i+1) % 3]-V[i])[::-1]), np.arctan2(*(V[(i+2) % 3]-V[i])[::-1])) for i in range(3)]
for v, a, b in ang:                                                                                                                              # and to the arcs, for points on the far side
    w = P-v; r = np.linalg.norm(w, axis=1); th = np.arctan2(-w[:, 1], -w[:, 0]); mid = np.angle(np.exp(1j*a)+np.exp(1j*b)); inside = np.abs(np.angle(np.exp(1j*(th-mid)))) <= pi/6; F = np.where(inside, np.maximum(F, r+2), F)
area = np.sum(F <= 2)*(g[1]-g[0])**2; h2 = (g[1]-g[0])**2
b = min((log(np.sum(np.exp(t*(4-F**2)))*h2), t) for t in np.linspace(.1, 2.5, 60)); print('Reuleaux triangle: area %.4f (exact %.4f), min over t of I = %.4f at t = %.2f, (1+4.64 sqrt2)|K| = %.3f, Theta = %.4f' % (area, 2*(pi-sqrt(3)), exp(b[0]), b[1], (1+4.64*sqrt(2))*area, sqrt(2/(2*pi*np.e))*exp(b[0]/2)))
print('Remark 3.4: max over n of (1+4.64 sqrt n)/sqrt(pi n) = %.4f at n = 1, limit %.4f' % (5.64/sqrt(pi), 4.64/sqrt(pi)))
