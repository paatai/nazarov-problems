"""Large-depth computation of ||L_S (x) I_2||_{L^2(W)} on the DPTV weight with its stopping family S.

||L_S||^2 = lambda_max(G_W G_V)  (constructor_A, Prop. 1), computed by Lanczos for the operator A = G_W G_V,
which is self-adjoint in the inner product <x,y>_{G_V} = x^T G_V y.  Gram matvecs in O(|S|) by tree accumulation:
  (G x)_I = |I|^{-1/2} Y_I + |I|^{1/2} A_I Z_I,  Y_I = sum_{J subset I} |J|^{1/2} A_J x_J,  Z_I = sum_{J strictly sup I} |J|^{-1/2} x_J.
S-tree: generation n has 2^n nodes, |I| = 4^{-n}; node m has S-children 2m (from I_-) and 2m+1 (from I_+).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import numpy as np
from dptv import DPTV


def mats(phi, x, y):
    c, s = np.cos(phi), np.sin(phi)
    # x a a^T + y b b^T, a=(c,s), b=(-s,c), vectorized over phi
    M = np.empty(phi.shape + (2, 2))
    M[..., 0, 0] = x * c * c + y * s * s
    M[..., 1, 1] = x * s * s + y * c * c
    M[..., 0, 1] = M[..., 1, 0] = (x - y) * c * s
    return M


class Tree:
    def __init__(self, Q, N, q=0.1, E0=1.0):
        P = DPTV(Q, 0, E0=E0, q=q)   # only for parameter recursion
        # rebuild parameters up to N
        self.Q, self.N = Q, N
        r = 2.0 - 1.0 / Q
        al, be = np.sqrt(E0), 1.0 / np.sqrt(E0)
        als, bes = Q / be, Q / al
        self.phi, self.AW, self.AV, self.AVmh, self.gen = [], [], [], [], []
        phi = np.zeros(1)
        for n in range(N + 1):
            d2 = q * q * be / al
            th = np.arctan(np.sqrt(d2))
            at, bt = (al - d2 * be) / (1 - d2), (be - d2 * al) / (1 - d2)
            ats, bts = (als - d2 * bes) / (1 - d2), (bes - d2 * als) / (1 - d2)
            s = at * bts / Q
            self.gen.append(dict(al=al, be=be, als=als, bes=bes, th=th, s=s))
            self.phi.append(phi)
            self.AV.append(mats(phi, al, be))
            self.AW.append(mats(phi, bes, als))
            self.AVmh.append(mats(phi, al ** -0.5, be ** -0.5))
            newphi = np.empty(2 * phi.size)
            newphi[0::2] = phi - th
            newphi[1::2] = phi + th
            phi = newphi
            al, bes, als, be = r * at, bts / (s * r), r * ats, bt / (s * r)
        self.sizes = [2 ** n for n in range(N + 1)]
        self.offs = np.cumsum([0] + self.sizes)
        self.n = int(self.offs[-1])

    def split(self, x):
        return [x[self.offs[k]:self.offs[k + 1]] for k in range(self.N + 1)]

    def gram_mv(self, A, x):
        """x: (n, 2) array (node-major).  Returns G x where G uses averages A[n]."""
        xs = self.split(x)
        N = self.N
        Y = [None] * (N + 1)
        for k in range(N, -1, -1):
            ln = 4.0 ** (-k)
            Yk = np.sqrt(ln) * np.einsum('mij,mj->mi', A[k], xs[k])
            if k < N:
                Yk = Yk + Y[k + 1][0::2] + Y[k + 1][1::2]
            Y[k] = Yk
        Z = [None] * (N + 1)
        Z[0] = np.zeros((1, 2))
        for k in range(1, N + 1):
            lp = 4.0 ** (-(k - 1))
            zp = Z[k - 1] + xs[k - 1] / np.sqrt(lp)
            Z[k] = np.repeat(zp, 2, axis=0)
        out = []
        for k in range(N + 1):
            ln = 4.0 ** (-k)
            out.append(Y[k] / np.sqrt(ln) + np.sqrt(ln) * np.einsum('mij,mj->mi', A[k], Z[k]))
        return np.concatenate(out, axis=0)

    def scaled(self, A, x, which):
        """Similarity D = blockdiag(<V>_I^{-1/2}):  GW' = D^-1 GW D^-1, GV' = D GV D."""
        D = np.concatenate(self.AVmh, axis=0)
        if which == 'V':
            y = np.einsum('mij,mj->mi', D, x)
            y = self.gram_mv(A, y)
            return np.einsum('mij,mj->mi', D, y)
        Di = np.linalg.inv(D)
        y = np.einsum('mij,mj->mi', Di, x)
        y = self.gram_mv(A, y)
        return np.einsum('mij,mj->mi', Di, y)

    def lanczos(self, k=80, seed=0, x0=None):
        rng = np.random.default_rng(seed)
        GV = lambda v: self.scaled(self.AV, v, 'V')
        GW = lambda v: self.scaled(self.AW, v, 'W')
        v = rng.standard_normal((self.n, 2)) if x0 is None else x0.copy()
        Gv = GV(v)
        nv = np.sqrt(np.sum(v * Gv))
        v, Gv = v / nv, Gv / nv
        Vs, GVs = [v], [Gv]
        al, be = [], []
        for j in range(k):
            w = GW(GVs[-1])
            a = np.sum(w * GVs[-1])
            al.append(a)
            w = w - a * Vs[-1] - (be[-1] * Vs[-2] if j > 0 else 0)
            for u, Gu in zip(Vs, GVs):    # full reorthogonalization in G_V inner product
                w = w - np.sum(w * Gu) * u
            Gw = GV(w)
            b = np.sqrt(max(np.sum(w * Gw), 0))
            if b < 1e-12 * abs(a):
                break
            be.append(b)
            Vs.append(w / b)
            GVs.append(Gw / b)
        Tm = np.diag(al) + np.diag(be[:len(al) - 1], 1) + np.diag(be[:len(al) - 1], -1)
        ev, U = np.linalg.eigh(Tm)
        y = U[:, -1]
        xvec = sum(y[i] * Vs[i] for i in range(len(al)))
        return ev[-1], xvec

    def test_I0(self, e):
        """||L_S(V 1_{I0} e)||^2_W / ||V 1_{I0} e||^2_W, via x_I = |I|^{1/2}<V>_I e (unscaled)."""
        x = np.concatenate([np.sqrt(4.0 ** (-k)) * np.einsum('mij,j->mi', self.AV[k], e) for k in range(self.N + 1)])
        Gx = self.gram_mv(self.AW, x)
        return np.sum(x * Gx) / (e @ self.AV[0][0] @ e)


if __name__ == "__main__":
    import sys, time
    Q = float(sys.argv[1]) if len(sys.argv) > 1 else 1e4
    Ns = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [4, 8]
    q = float(sys.argv[3]) if len(sys.argv) > 3 else 0.45
    E0 = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    k = int(sys.argv[5]) if len(sys.argv) > 5 else 60
    prev = None
    for N in Ns:
        t0 = time.time()
        T = Tree(Q, N, q=q, E0=E0)
        lam, x = T.lanczos(k=k)
        t1 = max(T.test_I0(np.array([1.0, 0.0])), T.test_I0(np.array([0.0, 1.0])))
        msg = f"Q={Q:g} q={q} N={N} |S|={T.n} ||L||^2/(QN)={lam/(Q*N):.4f} ||L||^2/Q^2={lam/Q**2:.4g} test/(QN)={t1/(Q*N):.4f}"
        if prev is not None:
            msg += f" slope d(||L||^2/Q)/dN={(lam/Q - prev[1])/(N - prev[0]):.4f}"
        prev = (N, lam / Q)
        print(msg, f"[{time.time()-t0:.1f}s]", flush=True)
