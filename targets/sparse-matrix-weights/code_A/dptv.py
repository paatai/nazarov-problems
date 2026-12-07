"""Exact L^2(W) norms of positive / cancellative dyadic operators on the DPTV 2x2 weight (finite depth).

DPTV = Domelevo--Petermichl--Treil--Volberg, arXiv:2402.06961, Sec. 4 (construction) and Lemma 5.1.
Stopping generation S_n: <V>_I = alpha_n aa^T + beta_n bb^T, <W>_I = beta#_n aa^T + alpha#_n bb^T, alpha beta# = alpha# beta = Q.
Rotation children I_pm: bases turned by +-theta_n, tan theta_n = delta_n = q sqrt(beta_n/alpha_n); eigenvalues (e:wt alpha beta 02).
Stretching: S_{n+1} = {I_{++}, I_{-+}} (right halves of I_pm), (e:wt alpha to alpha) with r = 2 - 1/Q.
Below generation N the weight is completed by DPTV Lemma 3.4 (constant on children), so [W]^dy = Q exactly.

Norm formula (constructor_A, Prop. 1/Cor. 1): for T = sum_k c_k b_k a_k^T (a_k = 1_{A_k}/|A_k|^{1/2}, b_k = h_k normalized),
  ||T (x) I_2||^2_{L^2(W)} = rho( C G_W^(B) C  G_V^(A) ),   G_W^(B)[k,l] = <W b_k, b_l>,  G_V^(A)[k,l] = <V a_k, a_l>.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import numpy as np


def R(phi):
    c, s = np.cos(phi), np.sin(phi)
    return np.array([[c, -s], [s, c]])


def mat(phi, x, y):
    """x a a^T + y b b^T with a = (cos phi, sin phi), b = (-sin phi, cos phi)."""
    U = R(phi)
    return U @ np.diag([x, y]) @ U.T


def contains(A, B):
    (j1, i1), (j2, i2) = A, B
    return j2 >= j1 and (i2 >> (j2 - j1)) == i1


class DPTV:
    def __init__(self, Q, N, E0=1.0, q=0.1, r=None):
        self.Q, self.N, self.q = Q, N, q
        self.r = r if r is not None else 2.0 - 1.0 / Q
        al, be = np.sqrt(E0), 1.0 / np.sqrt(E0)
        als, bes = Q / be, Q / al
        self.gen = []
        for n in range(N + 1):
            d2 = q * q * be / al
            at, bt = (al - d2 * be) / (1 - d2), (be - d2 * al) / (1 - d2)
            ats, bts = (als - d2 * bes) / (1 - d2), (bes - d2 * als) / (1 - d2)
            s = at * bts / Q
            assert abs(ats * bt / Q - s) < 1e-9 * max(1, s)
            self.gen.append(dict(al=al, be=be, als=als, bes=bes, theta=np.arctan(np.sqrt(d2)),
                                 at=at, bt=bt, ats=ats, bts=bts, s=s))
            al, bes, als, be = self.r * at, bts / (s * self.r), self.r * ats, bt / (s * self.r)
        self.W, self.V, self.Vmh = {}, {}, {}
        self.S = []        # list of (n, key) stopping intervals, generations 0..N
        self.rot = {}      # key of I in S_{<N} -> (key I_-, key I_+)
        self.term = {}     # key of I in S_{<N} -> (key I_{--}, key I_{+-})
        self._build((0, 0), 0, 0.0)
        Wd = [self.W[k] for (_, k) in self.S]
        self.a2 = self._a2()

    def _put(self, key, phi, vx, vy, wx, wy):
        self.V[key] = mat(phi, vx, vy)
        self.W[key] = mat(phi, wx, wy)
        self.Vmh[key] = mat(phi, vx ** -0.5, vy ** -0.5)

    def _build(self, key, n, phi):
        g = self.gen[n]
        self._put(key, phi, g['al'], g['be'], g['bes'], g['als'])
        self.S.append((n, key))
        if n == self.N:
            return
        j, i = key
        km, kp = (j + 1, 2 * i), (j + 1, 2 * i + 1)
        self.rot[key] = (km, kp)
        th = g['theta']
        s, r, Q = g['s'], self.r, self.Q
        tm = []
        for kk, ph in ((km, phi - th), (kp, phi + th)):
            self._put(kk, ph, g['at'], g['bt'], g['bts'], g['ats'])
            jj, ii = kk
            kterm, kstop = (jj + 1, 2 * ii), (jj + 1, 2 * ii + 1)
            # terminal interval: V-eigenvalues ((2-r) at, (2-1/(s r)) bt), W-eigenvalues ((2-1/(s r)) bts, (2-r) ats)
            self._put(kterm, ph, (2 - r) * g['at'], (2 - 1 / (s * r)) * g['bt'],
                      (2 - 1 / (s * r)) * g['bts'], (2 - r) * g['ats'])
            tm.append(kterm)
            self._build(kstop, n + 1, ph)
        self.term[key] = tuple(tm)

    def _a2(self):
        best = 0.0
        for k in self.W:
            w, v = self.W[k], self.V[k]
            ew, U = np.linalg.eigh(w)
            ws = (U * np.sqrt(ew)) @ U.T
            best = max(best, np.linalg.eigvalsh(ws @ v @ ws).max())
        return best


def length(key):
    return 2.0 ** (-key[0])


def gram_ind(keys, avg):
    """Gram matrix of normalized indicators 1_K/|K|^{1/2} (x) e_j in L^2(avg-weight)."""
    n = len(keys)
    G = np.zeros((2 * n, 2 * n))
    for p in range(n):
        for q in range(p, n):
            A, B = keys[p], keys[q]
            if contains(A, B):
                blk = np.sqrt(length(B) / length(A)) * avg[B]
            elif contains(B, A):
                blk = np.sqrt(length(A) / length(B)) * avg[A]
            else:
                continue
            G[2*p:2*p+2, 2*q:2*q+2] = blk
            G[2*q:2*q+2, 2*p:2*p+2] = blk.T
    return G


def gram_haar(keys, rot, avg):
    """Gram matrix of h_I = (1_{I+} - 1_{I-})/|I|^{1/2} (x) e_j in L^2(avg-weight)."""
    n = len(keys)
    G = np.zeros((2 * n, 2 * n))
    for p in range(n):
        for q in range(p, n):
            A, B = keys[p], keys[q]
            if A == B:
                blk = avg[A]
            elif contains(A, B) or contains(B, A):
                big, small = (A, B) if contains(A, B) else (B, A)
                bm, bp = rot[big]
                eps = 1.0 if contains(bp, small) else -1.0
                sm, sp = rot[small]
                blk = eps * np.sqrt(length(small) / length(big)) * 0.5 * (avg[sp] - avg[sm])
            else:
                continue
            G[2*p:2*p+2, 2*q:2*q+2] = blk
            G[2*q:2*q+2, 2*p:2*p+2] = blk.T
    return G


def blockdiag_conj(G, Ds, left=True):
    """Return D G D for block-diagonal D with 2x2 symmetric blocks Ds."""
    n = len(Ds)
    D = np.zeros((2 * n, 2 * n))
    for k, d in enumerate(Ds):
        D[2*k:2*k+2, 2*k:2*k+2] = d
    return D @ G @ D, D


def psd_sqrt(G):
    ev, U = np.linalg.eigh((G + G.T) / 2)
    return (U * np.sqrt(np.maximum(ev, 0))) @ U.T


def norm_sq(GWB, GVA, c=None, Dv=None):
    """rho(C GWB C GVA); Dv = list of blocks <V>_{A_k}^{-1/2} used as a similarity for conditioning."""
    if c is not None:
        cc = np.repeat(c, 2)
        GWB = GWB * np.outer(cc, cc)
    if Dv is not None:
        GVA, D = blockdiag_conj(GVA, Dv)
        Di = np.linalg.inv(D)
        GWB = Di @ GWB @ Di
    S = psd_sqrt(GVA)
    M = S @ GWB @ S
    return np.linalg.eigvalsh((M + M.T) / 2)[-1]


def test_I0(GWB, Akeys, Alen_c, Vavg, VI0, e):
    """||T(V 1_{I0} e)||^2 / ||V 1_{I0} e||^2_{L^2(W)}, with y_k = c_k |A_k|^{1/2} <V>_{A_k} e."""
    y = np.concatenate([Alen_c[k] * (Vavg[K] @ e) for k, K in enumerate(Akeys)])
    return float(y @ GWB @ y) / float(e @ VI0 @ e)


def operators(D):
    """Dictionary name -> (GWB, GVA, c, Dv, Akeys, coef) for the operators of interest."""
    S = [k for (_, k) in D.S]
    Sl = [k for (n, k) in D.S if n < D.N]          # intervals with rotation children
    Sm = [D.rot[k][0] for k in Sl]
    Sp = [D.rot[k][1] for k in Sl]
    ops = {}
    GVS = gram_ind(S, D.V)
    ops['L_S'] = (gram_ind(S, D.W), GVS, None, [D.Vmh[k] for k in S], S, np.array([np.sqrt(length(k)) for k in S]))
    for name, fam in (('L_S+', Sp), ('L_S-', Sm), ('L_S+-', Sp + Sm), ('L_SuS+-', S + Sp + Sm)):
        ops[name] = (gram_ind(fam, D.W), gram_ind(fam, D.V), None, [D.Vmh[k] for k in fam], fam,
                     np.array([np.sqrt(length(k)) for k in fam]))
    # sibling transfers R_{-+} f = sum <f>_{I-} 1_{I+},  R_{+-} f = sum <f>_{I+} 1_{I-}
    ops['R_-+'] = (gram_ind(Sp, D.W), gram_ind(Sm, D.V), None, [D.Vmh[k] for k in Sm], Sm,
                   np.array([np.sqrt(length(k)) for k in Sm]))
    ops['R_+-'] = (gram_ind(Sm, D.W), gram_ind(Sp, D.V), None, [D.Vmh[k] for k in Sp], Sp,
                   np.array([np.sqrt(length(k)) for k in Sp]))
    # DPTV paraproduct Pi f = sum_{I in S, gen<N} <f>_I (1_{I+} - 1_{I-})  (includes I^0; harmless)
    ops['Pi'] = (gram_haar(Sl, D.rot, D.W), gram_ind(Sl, D.V), None, [D.Vmh[k] for k in Sl], Sl,
                 np.array([np.sqrt(length(k)) for k in Sl]))
    return ops


if __name__ == "__main__":
    import sys, time
    Qs = [float(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else [1e2]
    Ns = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [4, 6]
    q = float(sys.argv[3]) if len(sys.argv) > 3 else 0.1
    E0 = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    which = sys.argv[5].split(',') if len(sys.argv) > 5 else None
    for Q in Qs:
        for N in Ns:
            t0 = time.time()
            D = DPTV(Q, N, E0=E0, q=q)
            ops = operators(D)
            I0 = (0, 0)
            out = [f"Q={Q:g} N={N} q={q} E0={E0:g} A2={D.a2:.4g} smin={min(g['s'] for g in D.gen):.3f}"]
            for name, (GWB, GVA, c, Dv, Akeys, alc) in ops.items():
                if which and name not in which:
                    continue
                ns = norm_sq(GWB, GVA, c, Dv)
                # best test over e for f = V 1_{I0} e  (2x2 generalized eigenproblem)
                y1 = np.concatenate([alc[k] * (D.V[K] @ np.array([1.0, 0.0])) for k, K in enumerate(Akeys)])
                y2 = np.concatenate([alc[k] * (D.V[K] @ np.array([0.0, 1.0])) for k, K in enumerate(Akeys)])
                Yt = np.stack([y1, y2])
                Mt = Yt @ GWB @ Yt.T
                VI0 = D.V[I0]
                ev = np.linalg.eigvals(np.linalg.solve(VI0, Mt)).real.max()
                out.append(f"{name}: n2/QN={ns/(Q*N):.3f} test/QN={ev/(Q*N):.3f}")
            print(" | ".join(out), f"[{time.time()-t0:.1f}s]", flush=True)
