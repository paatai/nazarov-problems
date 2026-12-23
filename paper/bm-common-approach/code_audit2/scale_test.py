# Curated by Paata Ivanisvili
# Paper audit 2, bm-common-approach: Lemma 3.1 on families with 40 scales, c_j = +-2^j, l_j = q 2^j (1+j)^(-0.6), j = 0,...,39 (sum l_j^2/c_j^2 converges,
# sum l_j/c_j diverges, so there is no uniform decay from scale to scale).  L from (3.3) with A = 2/eps, eps = 1/16.
# (1) growth estimate (3.4) at random points;  (2) sup over x of int L(t)^(-1) b((x-t)/L(t)) dt - pi for several A', q (Lemma 3.1(d), beta = b);
import numpy as np
from construction_test import b, B1
rng = np.random.default_rng(1); eps = 1/16; A = 2/eps
def fam(q, J=40): j = np.arange(J); c = 2.**j; l = q*c*(1+j)**-.6; return np.concatenate([c, -c]), np.concatenate([l, l])
def Lfun(c, l, Ap):
    def L(x):
        x = np.asarray(x, float); r = np.zeros(x.shape)
        for cj, lj in zip(c, l): r = np.maximum(r, A*lj*(1+np.abs(x-cj)/(Ap*lj))**-2*np.minimum(1, np.abs(x)/abs(cj))**2)
        return 1/eps+r
    return L
def grid(c, l):                               # break points: geometric around 0 and around every c_j
    g = np.concatenate([[0]]+[s*np.exp(np.linspace(-3, np.log(2.**42), 1500)) for s in (1, -1)]+[cj+s*np.exp(np.linspace(np.log(lj*1e-2), np.log(abs(cj)*.6), 60)) for cj, lj in zip(c, l) for s in (1, -1)])
    return np.unique(g)
def integral(L, g, xs):
    out = []
    for x in xs:
        Lx = L(np.array([x]))[0]; h = np.unique(np.concatenate([g, x+Lx*np.concatenate([np.linspace(-6, 6, 241), 6*np.exp(np.linspace(0, 6, 80)), -6*np.exp(np.linspace(0, 6, 80))])]))
        m = .5*(h[1:]+h[:-1]); w = np.diff(h)/6; v = 0
        for t, f in ((h[:-1], 1), (m, 4), (h[1:], 1)): Lt = L(t); v += np.sum(w*f*b((x-t)/Lt)/Lt)
        out.append(v)
    return np.array(out)
if __name__ == '__main__':
    print('Curated by Paata Ivanisvili\n')
    for q, r in ((1e-2, 4), (1e-2, 32), (1e-3, 32), (1e-4, 32), (1e-5, 256)):
        Ap = r*A; c, l = fam(q); L = Lfun(c, l, Ap); g = grid(c, l)
        x = np.concatenate([rng.choice(g, 40000)*(1+.2*rng.normal(size=40000))]); s = (rng.random(40000)-.5)*x; bound = 9*L(x)+6*(1/r)**(2/3)*np.abs(s)**(2/3)*L(x)**(1/3)
        xs = np.concatenate([[0], c[::4], c[::4]+l[::4], c[::4]*.75, -c[::6]*1.3]); I = integral(L, g, xs)-np.pi
        print("A'/A = %4d, q = %.0e: (3.4) max of left/right = %.3f;  Lemma 3.1(d): max of integral - pi = %.4f (min %.4f);  max L/(1/eps) = %.1e" % (r, q, (L(x+s)/bound).max(), I.max(), I.min(), L(c).max()*eps), flush=True)
