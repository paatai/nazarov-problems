# Curated by Paata Ivanisvili
"""Hostile audit A3, exact tests in R^d (d = 4, 5) on zonotopes K = sum [-a_i, a_i], from the definition of the projection body only.
(1) direct sums of solutions: Pi^2 L = c L with c = |Pi L|/|L|, for arbitrary scalings of the summands; formula (1.2) for c_L.
(2) G(w) (one vector w off the blocks) from the definition against Lemma 4.
(3) inf_w G(w)/(c_L Phi(w)) by minimisation, against the lower bound 1+kappa from Lemma 1."""
import itertools, math, sys
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261222)


def star(M):
    """rows of M: d-1 vectors; vector X with p.X = det(p, rows). M has shape (..., d-1, d)."""
    d = M.shape[-1]; idx = np.arange(d); out = np.empty(M.shape[:-2]+(d,))
    for i in range(d):
        out[..., i] = (-1)**i*np.linalg.det(M[..., idx != i]) if d > 1 else 1.0
    return out


def Pi(A):
    """generators of Pi K for generators A (n,d)."""
    n, d = A.shape
    if d == 1: return np.ones((1, 1))
    I = np.array(list(itertools.combinations(range(n), d-1)))
    return 2**(d-1)*star(A[I])


def h(A, X, block=4000):
    r = np.zeros(len(X))
    for k in range(0, len(A), block): r += np.abs(X@A[k:k+block].T).sum(1)
    return r


def vol(A):
    n, d = A.shape; I = np.array(list(itertools.combinations(range(n), d)))
    return 2**d*np.abs(np.linalg.det(A[I])).sum()


class Sum:
    """direct sum of zonotopes in coordinate blocks"""
    def __init__(self, blocks):
        self.B = [np.asarray(b, float) for b in blocks]; self.m = [b.shape[1] for b in self.B]; self.d = sum(self.m)
        self.off = np.cumsum([0]+self.m); self.s = len(self.B)
        self.A = np.vstack([np.hstack([np.zeros((len(b), self.off[a])), b, np.zeros((len(b), self.d-self.off[a+1]))]) for a, b in enumerate(self.B)])
        # H_a as a list of vectors: H_a(p) = sum over ordered (m_a-1)-tuples |det(p, ..)| = (m_a-1)! * sum over combinations
        self.Hv = [np.ones((1, 1)) if m == 1 else math.factorial(m-1)*star(b[np.array(list(itertools.combinations(range(len(b)), m-1)))]) for b, m in zip(self.B, self.m)]
        self.Z = [np.abs(b@Hv.T).sum() for b, Hv in zip(self.B, self.Hv)]

    def Hs(self, V):
        return np.stack([np.abs(V[..., self.off[a]:self.off[a+1]]@self.Hv[a].T).sum(-1) for a in range(self.s)], -1)

    def Phi(self, V):
        H = self.Hs(V); return H.sum(-1)-H.max(-1)

    def g(self, a):
        """constant g_a: image of (nu*)^(m-1) under star is g nu"""
        m = self.m[a]; b = self.B[a]
        if m == 1: return 1/np.abs(b).sum()
        X = rng.normal(size=(5, m)); S = self.Hv[a]   # generators of nu*^(as homogeneous measure): sum over ordered tuples
        T = math.factorial(m-1)*star(S[np.array(list(itertools.combinations(range(len(S)), m-1)))]) if len(S) >= m-1 else None
        q = h(T, X)/h(b, X); assert np.ptp(q) < 1e-9*q.mean(), 'block %d is not a solution' % a
        return q.mean()

    def c_formula(self):
        d = self.d; gam = 2**(d-1)/math.factorial(d-1); D = math.factorial(d-1)/math.prod(math.factorial(m) for m in self.m); ZZ = math.prod(self.Z)
        return gam**d*D**d*ZZ**(d-1)*math.prod(m**m*self.g(a)*self.Z[a]**(1-m) for a, m in enumerate(self.m))

    def G_def(self, W):
        """derivative of int Phi dN_{Pi^2} in the weight of an additional generator w (all terms with w exactly once)"""
        A, d = self.A, self.d; P = Pi(A); P = P[np.abs(P).sum(1) > 1e-12]
        I = np.array(list(itertools.combinations(range(len(A)), d-2))); J = np.array(list(itertools.combinations(range(len(P)), d-2))); out = []
        for w in W:
            M = np.concatenate([np.broadcast_to(w, (len(I), 1, d)), A[I]], 1); n = 2**(d-1)*star(M); n = n[np.abs(n).sum(1) > 1e-12]; t = 0.
            for v in n:
                for k in range(0, len(J), 20000):
                    q = P[J[k:k+20000]]; t += self.Phi(2**(d-1)*star(np.concatenate([np.broadcast_to(v, (len(q), 1, d)), q], 1))).sum()
            out.append(t)
        return np.array(out)

    def I_ab(self, w, a, b):
        def parts(a):
            m, B = self.m[a], self.B[a]; X = self.Hv[a]; w_ = w[self.off[a]:self.off[a+1]]
            HY = np.abs(B@self.Hv[a].T).sum(1); return np.abs(X@w_), np.abs(X@B.T), HY
        wa, XYa, Ha = parts(a); wb, XYb, Hb = parts(b)
        # min(|wa.Xa| |Xb.Yb| Ha(Ya), |wb.Xb| |Xa.Ya| Hb(Yb))
        L = wa[:, None, None, None]*Ha[None, :, None, None]*XYb[None, None, :, :]
        R = XYa[:, :, None, None]*wb[None, None, :, None]*Hb[None, None, None, :]
        return np.minimum(L, R).sum()

    def G_lemma4(self, W, c):
        return np.array([c*sum(self.m[a]*self.m[b]/(self.Z[a]*self.Z[b])*self.I_ab(w, a, b) for a in range(self.s) for b in range(a)) for w in W])


def kappa(b):
    """inf over p of R(p,1)-1, Lemma 1 (exact enumeration, minimised numerically)"""
    b = np.asarray(b, float); n, m = b.shape
    Hv = math.factorial(m-1)*star(b[np.array(list(itertools.combinations(range(n), m-1)))]); H = lambda p: np.abs(p@Hv.T).sum(-1); Hu = H(b); Z = Hu.sum()
    I = np.array(list(itertools.product(range(n), repeat=m))); U = b[I]; D = np.abs(np.linalg.det(U)); keep = D > 1e-12; I, U, D = I[keep], U[keep], D[keep]; inv = np.linalg.inv(U)
    def R(p):
        p = np.asarray(p)/H(np.asarray(p)); c = np.abs(np.einsum('i,kij->kj', p, inv)); return (D[:, None]*np.minimum(1, c*Hu[I])).sum()/Z
    P = list(b)+list(rng.normal(size=(60, m)))
    v = min(R(p) for p in P); q = min(P, key=R)
    for p0 in sorted(P, key=R)[:4]:
        r = minimize(R, p0, method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-12, maxiter=2000)); v = min(v, r.fun)
    return v-1


def polygon(k, irregular=1.0):
    t = (np.arange(k)+irregular*rng.uniform(-.4, .4, k))*np.pi/k; r = np.exp(irregular*rng.normal(0, .5, k)); return np.c_[r*np.cos(t), r*np.sin(t)]


def prism(k): p = polygon(k); return np.vstack([np.c_[p, np.zeros(k)], [[*rng.normal(0, .3, 2), 1.3]]])


if __name__ == '__main__':
    cases = {'2+2: 3,3 lines': [polygon(3), polygon(3)], '2+2: 4,3': [polygon(4), polygon(3)], '2+2: 3,2 (one parallelogram)': [polygon(3), polygon(2)], '2+2: 2,2 (two parallelograms)': [polygon(2), polygon(2)],
             '2+1+1: 3 lines, two segments': [polygon(3), [[.7]], [[1.9]]], '3+1: hexagonal prism, segment': [prism(3), [[.6]]],
             '2+2+1: 3,3,1 (R^5)': [polygon(3), polygon(3), [[1.4]]]}
    for name, bl in cases.items():
        L = Sum(bl); d = L.d; c = vol(Pi(L.A))/vol(L.A); X = rng.normal(size=(6, d))
        PP = Pi(L.A); PP = PP[np.abs(PP).sum(1) > 1e-12]; q = h(Pi(PP), X)/h(L.A, X) if d == 4 else np.full(6, np.nan)
        cf = L.c_formula(); W = rng.normal(size=(3 if d == 4 else 1, d)); gd = L.G_def(W); g4 = L.G_lemma4(W, c)
        kap = [kappa(b) if L.m[a] > 1 else 0. for a, b in enumerate(L.B)]
        low = 1+min(max(kap[a], kap[b]) for a in range(L.s) for b in range(a))
        f = lambda w: L.G_lemma4([w], 1.)[0]/max(L.Phi(np.asarray(w)[None])[0], 1e-300)
        st = [rng.normal(size=d)*np.exp(rng.normal(0, 1.5, d)) for _ in range(40)]
        st += [np.r_[x, y] if L.s == 2 else None for x in L.B[0] for y in L.B[1]] if L.s == 2 else []
        st = sorted(st, key=f)[:6]; best = min(minimize(f, w, method='Nelder-Mead', options=dict(maxiter=1500, xatol=1e-7, fatol=1e-10)).fun for w in st)
        print('%-32s Pi^2L/L const to %.0e, /c-1 = %.0e, (1.2)/c-1 = %+.0e | G def/Lemma4-1: %s | kappa %s | bound %.4f <= inf %.4f' % (
            name, np.ptp(q)/q.mean() if d == 4 else np.nan, q.mean()/c-1 if d == 4 else np.nan, cf/c-1, ' '.join('%+.0e' % v for v in gd/g4-1), ' '.join('%.4f' % k for k in kap), low, best))
        sys.stdout.flush()
