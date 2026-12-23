# Curated by Paata Ivanisvili
# Audit A.  (1) exact arithmetic for (5.3) and for d=4.  (2) Theorem 2 (d=3): the operator b' -> int_0^R (A(y)-mean A(R)) b'(y) dy/sqrt(R^2-y^2)
# on odd b that vanish for |y|<=y0 and are flat there, discretised by b=-y int zeta/(2t^2), zeta=D^{3/2}(E0 P): one-dimensional kernel.
import sys
from fractions import Fraction as F
from rev3 import *
from design import prof
def c(j, d):
    r = F(1)
    for i in range(j): r *= F(2*i + 1, 2*i + d - 1)
    return r
def sig(de, d): return sum(j*de[j]*c(j, d)/(1 - c(j, d)) for j in range(1, len(de)))
def mul(a, b):
    r = [F(0)]*(len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b): r[i + j] += u*v
    return r
sq = [F(1), F(-2), F(1)]
d3 = mul(mul([F(0), F(1)], sq), [F(-4, 5), F(1)]); print('d=3 delta_* =', [str(v) for v in d3], ' sigma_3 =', sig(d3, 3), ' = 184/25575:', sig(d3, 3) == F(184, 25575))
d5 = mul([F(0), F(0), F(1)], sq); ok = True
for d in range(5, 60):
    D = d - 1; f = F(6*D*(D - 3)*(D + 1)*(D + 2)*(D + 5), (D - 1)*(D + 3)*(D + 7)*(D*D + 7*D + 15)*(D*D + 6*D + 15)); s = sig(d5, d); ok &= (s == f and s > 0)
print('formula (5.3) for d=5,...,59 exact and positive:', ok, '  sigma_5 =', sig(d5, 5), ' same profile w^2(w-1)^2 for d=3:', sig(d5, 3))
import random
random.seed(1); z = []
for _ in range(5):
    r = [F(random.randint(-9, 9)) for _ in range(5)]; de = mul(sq, r); de = [v - (de[0] if i == 0 else 0) for i, v in enumerate(de)]   # double zero at 1 up to a constant in w^0 is irrelevant for sigma
    e2 = mul(mul(sq, [F(0), F(1)]), r); z.append(sig(e2, 4))
print('d=4: sigma for five random profiles w(w-1)^2 r(w):', [str(v) for v in z], '(must vanish)')
print('d=3: sigma for w(w-1)^2 and w^2(w-1)^2:', sig(mul(mul(sq, [F(0), F(1)]), [F(1)]), 3), sig(d5, 3), ' so sigma[w(w-1)^2(w-th)]>0 iff th >', float(-sig(d5, 3)/-sig(mul(mul(sq, [F(0), F(1)]), [F(1)]), 3)))
# (2)
y0 = mpf('0.7')
for pr, vm in ((0.8, 0.02), ('lp:5:0.5:3', 0.15)):
    de, be = prof(pr, float(y0)**-2); wt = Weight(ld(y0), de, be); gr = Grid(wt, vm); N = 40; Z = gr.zeta_nodes(N)
    co = cheb_int(np.einsum('jk,nkp->jnp', _C if '_C' in globals() else __import__('rev3')._C, Z/(2*gr.T**2)))*gr.hl[None, None, :]; tot = co.sum(axis=0)
    co[0] += np.concatenate([np.zeros((N, 1), LD), np.cumsum(tot, axis=1)[:, :-1]], axis=1); Zc = np.einsum('jk,nkp->jnp', __import__('rev3')._C, Z)
    y0l = ld(y0); bc = [ld(b) for b in be]; cc = [ld(v) for v in [mpf(1)] + [mp.binomial(2*j, j)/mpf(4)**j for j in range(1, len(be))]]
    A = lambda y: -sum(bc[j]*(y/y0l)**(2*j) for j in range(1, len(bc))); Am = lambda R: -sum(cc[j]*bc[j]*(R/y0l)**(2*j) for j in range(1, len(bc)))
    B = Body(np.array([1], LD), gr)
    def row(R):
        ph0 = np.arcsin(gr.y0/R); pts = [np.arcsin(min(b/R, LD(1))) for b in gr.br if b < R] + [np.arcsin(LD(1))]; pts = np.array(pts, LD); h = (pts[1:] - pts[:-1])/2; md = (pts[1:] + pts[:-1])/2
        t = (md[:, None] + h[:, None]*GX[None, :]).ravel(); w = (h[:, None]*GW[None, :]).ravel(); y = np.minimum(R*np.sin(t), LD(1)); k, s = B.loc(y)
        def cl(C):
            b1 = np.zeros((N, len(y)), LD); b2 = np.zeros((N, len(y)), LD)
            for m in range(C.shape[0] - 1, 0, -1): b1, b2 = 2*s*b1 - b2 + C[m][:, k], b1
            return s*b1 - b2 + C[0][:, k]
        db = -cl(co) - cl(Zc)/(2*y); g = w*(A(y) - Am(R)); return db@g, np.abs(db)@np.abs(g)
    nx = 90; v = np.array([ld(mp.cos(mp.pi*(2*i + 1)/(2*nx))) for i in range(nx)])[::-1]; Rs = gr.y0 + gr.uofv(v); rows = np.array([row(R)[0] for R in Rs])
    E0 = np.asarray(wt.E0(Rs - gr.y0), float); L = np.asarray(rows, float)/(E0[:, None] + 1e-6)
    print('profile', pr, ' flat exponent %.5f' % wt.c0)
    for n in (12, 20, 28, N):
        U, S, V = np.linalg.svd(L[:, :n], full_matrices=False); print('   n=%d: singular values %.1e ... %.1e, smallest %.1e' % (n, S[0], S[-2], S[-1]))
    k0 = V[-1]; print('   kernel element, covariance / absolute integral at other radii:', ' '.join('%.1e' % abs(float(k0@np.asarray(r[0], float)/ (np.abs(k0)@np.asarray(r[1], float)))) for r in (row(gr.y0 + gr.u1*LD(f)) for f in (0.03, 0.1, 0.25, 0.4, 0.6, 0.8, 0.99, 1.0))))
