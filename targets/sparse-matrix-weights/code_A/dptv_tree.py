"""O(|S|) Lanczos for ||T (x) I_2||_{L^2(W)} on the DPTV weight, for
   T in {L_S, L_{S+}, L_{S-}, R_{-+}, R_{+-}, Pi}   (S = stopping family, I_pm = rotation children).
  L_F f = sum_{I in F} <f>_I 1_I;  R_{-+} f = sum_{I in S} <f>_{I-} 1_{I+};  Pi f = sum_{I in S} <f>_I (1_{I+} - 1_{I-}).
||T||^2 = lambda_max(G_W^(B) G_V^(A)) (constructor_A, Cor. 1).  Every node of generations 0..N gets rotation children.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import numpy as np
from dptv_fast import mats

MV = lambda A, x: np.einsum('mij,mj->mi', A, x)


class DTree:
    def __init__(self, Q, N, q=0.45, E0=1.0, r=None):
        self.Q, self.N = Q, N
        r = 2.0 - 1.0 / Q if r is None else r
        al, be = np.sqrt(E0), 1.0 / np.sqrt(E0)
        als, bes = Q / be, Q / al
        self.avg = {k: [] for k in ('SW', 'SV', 'PW', 'PV', 'MW', 'MV', 'SVmh', 'PVmh', 'MVmh')}
        phi = np.zeros(1)
        for n in range(N + 1):
            d2 = q * q * be / al
            th = np.arctan(np.sqrt(d2))
            at, bt = (al - d2 * be) / (1 - d2), (be - d2 * al) / (1 - d2)
            ats, bts = (als - d2 * bes) / (1 - d2), (bes - d2 * als) / (1 - d2)
            s = at * bts / Q
            A = self.avg
            A['SV'].append(mats(phi, al, be)); A['SW'].append(mats(phi, bes, als))
            A['SVmh'].append(mats(phi, al ** -.5, be ** -.5))
            for key, ph in (('P', phi + th), ('M', phi - th)):
                A[key + 'V'].append(mats(ph, at, bt)); A[key + 'W'].append(mats(ph, bts, ats))
                A[key + 'Vmh'].append(mats(ph, at ** -.5, bt ** -.5))
            newphi = np.empty(2 * phi.size)
            newphi[0::2] = phi - th
            newphi[1::2] = phi + th
            phi = newphi
            al, bes, als, be = r * at, bts / (s * r), r * ats, bt / (s * r)
        self.offs = np.cumsum([0] + [2 ** n for n in range(N + 1)])
        self.n = int(self.offs[-1])

    def split(self, x):
        return [x[self.offs[k]:self.offs[k + 1]] for k in range(self.N + 1)]

    def gram(self, fam, A, x):
        """Gram matvec for fam in {'S','P','M'} (indicators of I, I_+, I_-) with averages A[n]."""
        xs, N = self.split(x), self.N
        L = [4.0 ** (-k) * (1.0 if fam == 'S' else 0.5) for k in range(N + 1)]
        u = [np.sqrt(L[k]) * MV(A[k], xs[k]) for k in range(N + 1)]
        U = [None] * (N + 2)                 # subtree sums over S(K), K in generation k
        U[N] = u[N]
        for k in range(N - 1, -1, -1):
            U[k] = u[k] + U[k + 1][0::2] + U[k + 1][1::2]
        Y = []
        for k in range(N + 1):
            if fam == 'S':
                Y.append(U[k])
            elif k == N:
                Y.append(u[k])
            else:
                Y.append(u[k] + (U[k + 1][1::2] if fam == 'P' else U[k + 1][0::2]))
        Z = [np.zeros((1, 2))]
        for k in range(1, N + 1):
            add = xs[k - 1] / np.sqrt(L[k - 1])
            z = np.repeat(Z[k - 1], 2, axis=0)
            if fam in ('S', 'M'):
                z[0::2] += add
            if fam in ('S', 'P'):
                z[1::2] += add
            Z.append(z)
        return np.concatenate([Y[k] / np.sqrt(L[k]) + np.sqrt(L[k]) * MV(A[k], Z[k]) for k in range(N + 1)])

    def gram_haar(self, x):
        """Gram matvec, in L^2(W), of h_I = (1_{I+} - 1_{I-})/|I|^{1/2}, I in S."""
        xs, N, A = self.split(x), self.N, self.avg
        L = [4.0 ** (-k) for k in range(N + 1)]
        H = [0.5 * (A['PW'][k] - A['MW'][k]) for k in range(N + 1)]
        u = [np.sqrt(L[k]) * MV(H[k], xs[k]) for k in range(N + 1)]
        U = [None] * (N + 1)
        U[N] = u[N]
        for k in range(N - 1, -1, -1):
            U[k] = u[k] + U[k + 1][0::2] + U[k + 1][1::2]
        Z = [np.zeros((1, 2))]
        for k in range(1, N + 1):
            add = xs[k - 1] / np.sqrt(L[k - 1])
            z = np.repeat(Z[k - 1], 2, axis=0)
            z[1::2] += add
            z[0::2] -= add
            Z.append(z)
        out = []
        for k in range(N + 1):
            y = MV(A['SW'][k], xs[k]) + np.sqrt(L[k]) * MV(H[k], Z[k])
            if k < N:
                y = y + (U[k + 1][1::2] - U[k + 1][0::2]) / np.sqrt(L[k])
            out.append(y)
        return np.concatenate(out)

    def _embed(self, y, odd):
        """Vector indexed by parents (generations 0..N-1) -> S-vector supported on children 2p+odd."""
        x = np.zeros((self.n, 2))
        for k in range(self.N):
            x[self.offs[k + 1] + odd:self.offs[k + 2]:2] = y[self.offs[k]:self.offs[k + 1]]
        return x

    def _restrict(self, x, odd):
        y = np.zeros((int(self.offs[self.N]), 2))
        for k in range(self.N):
            y[self.offs[k]:self.offs[k + 1]] = x[self.offs[k + 1] + odd:self.offs[k + 2]:2]
        return y

    def cousin_op(self):
        """R_c f = sum_{I in S_{<N}} <f>_{I_{++}} 1_{I_{-+}}: averages over S-child 2p+1, target S-child 2p."""
        A = self.avg
        D = np.concatenate(A['SVmh'])
        Dodd = np.concatenate([D[self.offs[k + 1] + 1:self.offs[k + 2]:2] for k in range(self.N)])
        Di = np.linalg.inv(Dodd)
        GVa = lambda v: MV(Dodd, self._restrict(self.gram('S', A['SV'], self._embed(MV(Dodd, v), 1)), 1))
        GWb = lambda v: MV(Di, self._restrict(self.gram('S', A['SW'], self._embed(MV(Di, v), 0)), 0))
        return GWb, GVa

    def op(self, name):
        """Return (GW_B matvec, GV_A matvec, Dv blocks) in the scaled coordinates."""
        if name == 'R_c':
            return self.cousin_op()
        A = self.avg
        spec = {'L_S': ('S', 'S'), 'L_S+': ('P', 'P'), 'L_S-': ('M', 'M'),
                'R_-+': ('P', 'M'), 'R_+-': ('M', 'P'), 'Pi': ('H', 'S')}[name]
        Bf, Af = spec
        D = np.concatenate(A[Af + 'Vmh'])
        Di = np.linalg.inv(D)
        GVa = lambda v: MV(D, self.gram(Af, A[Af + 'V'], MV(D, v)))
        if Bf == 'H':
            GWb = lambda v: MV(Di, self.gram_haar(MV(Di, v)))
        else:
            GWb = lambda v: MV(Di, self.gram(Bf, A[Bf + 'W'], MV(Di, v)))
        return GWb, GVa

    def lanczos(self, name, k=80, seed=0):
        GW, GV = self.op(name)
        rng = np.random.default_rng(seed)
        v = rng.standard_normal((int(self.offs[self.N]) if name == 'R_c' else self.n, 2))
        Gv = GV(v); nv = np.sqrt(np.sum(v * Gv)); v, Gv = v / nv, Gv / nv
        Vs, GVs, al, be = [v], [Gv], [], []
        for j in range(k):
            w = GW(GVs[-1])
            a = np.sum(w * GVs[-1]); al.append(a)
            for u, Gu in zip(Vs, GVs):
                w = w - np.sum(w * Gu) * u
            for u, Gu in zip(Vs, GVs):
                w = w - np.sum(w * Gu) * u
            Gw = GV(w)
            b = np.sqrt(max(np.sum(w * Gw), 0))
            if b < 1e-11 * abs(a):
                break
            be.append(b); Vs.append(w / b); GVs.append(Gw / b)
        m = len(al)
        Tm = np.diag(al) + np.diag(be[:m - 1], 1) + np.diag(be[:m - 1], -1)
        return np.linalg.eigvalsh(Tm)[-1]


if __name__ == "__main__":
    import sys, time
    Q = float(sys.argv[1]) if len(sys.argv) > 1 else 1e6
    Ns = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [4, 8, 12]
    q = float(sys.argv[3]) if len(sys.argv) > 3 else 0.45
    names = sys.argv[4].split(',') if len(sys.argv) > 4 else ['L_S', 'L_S+', 'R_-+', 'Pi']
    k = int(sys.argv[5]) if len(sys.argv) > 5 else 80
    prev = {}
    for N in Ns:
        t0 = time.time()
        T = DTree(Q, N, q=q)
        row = [f"Q={Q:g} q={q} N={N:2d}"]
        for nm in names:
            lam = T.lanczos(nm, k=k)
            s = f"{nm}: {lam/(Q*N):7.4f}"
            if nm in prev:
                s += f" (slope {(lam/Q - prev[nm][1])/(N - prev[nm][0]):6.3f})"
            prev[nm] = (N, lam / Q)
            row.append(s)
        print(" | ".join(row), f"[{time.time()-t0:.1f}s]", flush=True)
