# Curated by Paata Ivanisvili
# Hostile audit of n045_S1: own program for the examples s = 14 and s = 13 (orthogonal planes, 32 orthants with the signs of a punctured Reed-Muller code).
# f(x) = F(counts of |x_k| in the four intervals) on 32 orthants.  Method: F is a symmetric tensor in (R^4)^{(x)s}; apply the 4x4 transition matrices
# index by index (function of counts), derivative matrix on one separate index; orthants at Hamming distance h by Fourier inversion in a marker eps.
# own = -(1/p) 2 int dv E[f N.grad P_{v^2} f];  other = (1-p) 2 int dv E_mu[(|x|^2/v^2)e^{-|x|^2/2v^2}] rho(v^2).
import sys, numpy as np
from math import comb, factorial
from scipy.special import erf, erfc
import os; V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_S1', '')
Phi = lambda x: .5 * erfc(-np.asarray(x) / np.sqrt(2)); ph = lambda x: np.exp(-np.minimum(np.asarray(x) ** 2 / 2, 700)) / np.sqrt(2 * np.pi)
def states(k): return [(a, b, c, k - a - b - c) for a in range(k + 1) for b in range(k + 1 - a) for c in range(k + 1 - a - b)]
class Ex:
    def __init__(z, s, edges, F):
        z.s = s; z.e = np.array(list(edges) + [np.inf]); z.F = F.astype(complex); z.st = [states(k) for k in range(s + 1)]; z.id = [{n: i for i, n in enumerate(L)} for L in z.st]
        z.up = [np.array([[z.id[k + 1][tuple(n[c] + (c == a) for c in range(4))] for a in range(4)] for n in z.st[k]]) for k in range(s)]
        assert len(F) == len(z.st[s]); z.n = np.array(z.st[s]); z.mult = np.array([factorial(s) / np.prod([float(factorial(i)) for i in n]) for n in z.st[s]])
        z.g, z.w = np.polynomial.legendre.leggauss(24)
    def cells(z, v):                                                     # nodes in every I_a, refined near its ends on the scale v
        out = []
        for a in range(4):
            lo, hi = z.e[a], min(z.e[a + 1], 12.); pts = {lo, hi}
            for k in (.5, 1, 2, 4, 8, 16, 40):
                if lo + k * v < hi: pts.add(lo + k * v)
                if np.isfinite(z.e[a + 1]) and hi - k * v > lo: pts.add(hi - k * v)
            for q in np.arange(lo, hi, 1.0): pts.add(q)
            P = sorted(pts); X = np.concatenate([(q - p) / 2 * z.g + (p + q) / 2 for p, q in zip(P, P[1:])]); W = np.concatenate([(q - p) / 2 * z.w for p, q in zip(P, P[1:])]); out.append((X, W * ph(X)))
        return out
    def mats(z, v):
        t = np.zeros((2, 4, 4)); d = np.zeros((2, 4, 4))
        for a, (X, W) in enumerate(z.cells(v)):
            for b in range(4):
                lo, hi = z.e[b], z.e[b + 1]
                for sg, (l, h) in enumerate(((lo, hi), (-hi, -lo))):
                    # P(l<x+vN<h), stable for both tails
                    u1, u2 = (l - X) / v, (h - X) / v; pr = np.where(u1 > 0, .5 * erfc(u1 / np.sqrt(2)) - .5 * erfc(u2 / np.sqrt(2)), Phi(u2) - Phi(u1))
                    t[sg, a, b] = W @ pr; d[sg, a, b] = W @ (X * (ph(u1) - ph(u2)) / v)
        return t, d
    def SD(z, T, D):                                                     # <F,T^{(x)s}F>, s<F,(D(x)T^{(x)(s-1)})F>
        s = z.s
        def run(first, rest):
            H = np.stack([sum(first[a, b] * z.F[z.up[s - 1][:, b]] for b in range(4)) for a in range(4)])[:, None, :]   # H[a1][n][m]
            for k in range(s - 1):
                m = s - 2 - k; New = np.zeros((4, len(z.st[k + 1]), len(z.st[m])), complex); seen = np.zeros(len(z.st[k + 1]), bool)
                for a in range(4):
                    idx = z.up[k][:, a]; todo = ~seen[idx]
                    if todo.any():
                        New[:, idx[todo], :] = sum(rest[a, b] * H[:, todo, :][:, :, z.up[m][:, b]] for b in range(4)); seen[idx[todo]] = True
                H = New
            mm = np.array([factorial(s - 1) / np.prod([float(factorial(i)) for i in n]) for n in z.st[s - 1]])
            return sum((mm * H[a, :, 0] * z.F[z.up[s - 1][:, a]]).sum() for a in range(4))
        return run(T, T), s * run(D, T)
    def q(z, t): r = np.sqrt(t); return np.diff(Phi(z.e / r))
    def Ef(z, t): return float((z.mult * z.F.real * np.prod(z.q(t)[None, :] ** z.n, 1)).sum())    # one orthant
if __name__ == "__main__":
    s = int(sys.argv[1]); edges = [0, .24, .671, 2.295] if s == 13 else [0, .24, .67, 2.3]; F = np.load(V + f'F_s{s}.npy'); z = Ex(s, edges, F); e = z.Ef(1.); p = 32 * e
    ts = np.exp(np.linspace(np.log(1e-4), np.log(1e5), 40001)); R = np.array([z.Ef(t) for t in ts]) / e; k = R.argmax()
    print(f"s={s}: one orthant weight e={e:.6e}, p=32e, 1/p={1/p:.3f}; F in [{F.min()},{F.max()}]; max rho(t)-1 on 40001 points in [1e-4,1e5]: {R.max()-1:.2e} at t={ts[k]:.4f}; E_mu|x|^2 = {2*(z.Ef(1+1e-4)-z.Ef(1-1e-4))/2e-4/e+s:.6f}")
    from scipy.linalg import hadamard
    H = hadamard(16)[:, 1:s + 1]; C = np.concatenate([H, -H]); dist = [int((C[0] != c).sum()) for c in C]; hs = sorted(set(dist)); print("distances", {h: dist.count(h) for h in hs})
    x, w = np.polynomial.legendre.leggauss(int(sys.argv[2]) if len(sys.argv) > 2 else 12); own = dict.fromkeys(hs, 0.); oth = 0.
    segs = [0, .02, .05, .1, .2, .35, .55, .8, 1.1, 1.5, 2., 2.8, 4., 6., 10., 20., 60.]
    for lo, hi in zip(segs, segs[1:]):
        for v, wv in zip((hi - lo) / 2 * x + (hi + lo) / 2, (hi - lo) / 2 * w):
            t, d = z.mats(v); wv2 = 2 * wv
            J = s + 1; vals = []
            for j in range(J):
                ep = np.exp(2j * np.pi * j / J) if v > .3 else np.exp(2j * np.pi * j / J)
                vals.append(z.SD(t[0] + ep * t[1], d[0] + ep * d[1])[1])
            for h in hs: own[h] -= wv2 * (sum(vals[j] * np.exp(-2j * np.pi * j * h / J) for j in range(J)) / J).real / comb(s, h) / e
            tau = v * v; sig = 1 / np.sqrt(1 + 1 / tau); u = z.e / sig; f0 = np.diff(Phi(u)); g = np.where(np.isfinite(u), u, 0) * ph(np.where(np.isfinite(u), u, 0)); f2 = f0 - np.diff(g)
            pa = sig * f0; qa = sig ** 3 * f2 / tau; M0 = z.mult * F * np.prod(pa[None, :] ** z.n, 1); oth += wv2 * (M0 * (z.n * np.divide(qa, pa, out=np.zeros(4), where=pa > 0)[None, :]).sum(1)).sum() / e * z.Ef(tau) / e
    tot = sum(dist.count(h) * own[h] for h in hs)
    print("own part per orthant distance:", {h: round(own[h], 7) for h in hs}); print(f"own={tot:.5f} other={(1-p)*oth:.5f}  tr I/c = {tot+(1-p)*oth:.5f}")
