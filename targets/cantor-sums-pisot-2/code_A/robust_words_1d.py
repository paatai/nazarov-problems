# Curated by Paata Ivanisvili
# Exploration only (floating point, no proof). One-dimensional screen for recurrent-set certificates with words.
# Pair a = g^-SA, b' = g^-SB (rational log ratio; b' approximates the true b). For a fixed class s0*g^i the moves permute the rows
# i (a-move i -> i+SA, b-move i -> i-SB). J_i is a finite union of closed x-intervals. Iterate, starting from J_i = [0,1]:
#   J_i <- { x : some word of length 1..N (all intermediate rows in the window) maps x into J_{i'} at distance >= eps from its complement }.
# The limit is the largest eps-robust family for words of length <= N. Components shorter than MU are dropped (this only makes it smaller).
#   python3 robust_words_1d.py g SA SB R ilow eps N classes(k/of,k/of,...) [itmax] [mu]
import sys, math, time
import numpy as np

def clean(lo, hi, mu):
    k = hi - lo > 0
    lo = lo[k]; hi = hi[k]
    if len(lo) == 0: return lo, hi
    o = np.argsort(lo, kind="stable"); lo = lo[o]; hi = hi[o]
    e = np.maximum.accumulate(hi)
    cut = np.nonzero(lo[1:] > e[:-1])[0]
    s = np.concatenate([[0], cut + 1]); f = np.concatenate([cut, [len(lo) - 1]])
    L = lo[s]; H = e[f]; k = H - L > mu
    return L[k], H[k]

class Sys:
    def __init__(self, g, SA, SB, R, ilow, frac, mu):
        self.A = g**-SA; self.B = g**-SB; self.SA = SA; self.SB = SB; self.R = R
        self.s = g**(ilow + frac + np.arange(R)); self.mu = mu
    def pre(self, V):
        A, B, s, R = self.A, self.B, self.s, self.R
        out = []
        for i in range(R):
            los = []; his = []
            if i + self.SA < R and len(V[i + self.SA][0]):
                lo, hi = V[i + self.SA]
                for u in (0.0, 1 - A):
                    los.append((lo * (A + s[i]) + u) / (1 + s[i])); his.append((hi * (A + s[i]) + u) / (1 + s[i]))
            if i - self.SB >= 0 and len(V[i - self.SB][0]):
                lo, hi = V[i - self.SB]
                for w in (0.0, 1.0):
                    d = (1 - B) * s[i] * w
                    los.append((lo * (1 + B * s[i]) + d) / (1 + s[i])); his.append((hi * (1 + B * s[i]) + d) / (1 + s[i]))
            if los:
                lo = np.clip(np.concatenate(los), 0, 1); hi = np.clip(np.concatenate(his), 0, 1)
                out.append(clean(lo, hi, self.mu))
            else: out.append((np.zeros(0), np.zeros(0)))
        return out

def erode(J, eps):
    out = []
    for lo, hi in J:
        k = hi - lo > 2 * eps
        out.append((lo[k] + eps, hi[k] - eps))
    return out

def union(U, V, mu):
    return [clean(np.concatenate([u[0], v[0]]), np.concatenate([u[1], v[1]]), mu) for u, v in zip(U, V)]

def run(sysm, eps, N, itmax=60, verbose=False, tlimit=1e9):
    R = sysm.R
    J = [(np.array([0.0]), np.array([1.0])) for _ in range(R)]
    t0 = time.time(); m_old = float(R)
    for it in range(1, itmax + 1):
        E = erode(J, eps)
        V = E
        for n in range(N - 1): V = union(E, sysm.pre(V), sysm.mu)
        J = sysm.pre(V)
        m = sum((h - l).sum() for l, h in J)
        if verbose: print(f"      it {it}: measure {m:.4f}, components {sum(len(l) for l, h in J)}, {time.time()-t0:.0f}s", flush=True)
        if m == 0: return it, 0.0, J
        if abs(m_old - m) < 1e-7 * R: return it, m, J
        if time.time() - t0 > tlimit: return -it, m, J
        m_old = m
    return -itmax, m, J

if __name__ == "__main__":
    g = float(sys.argv[1]); SA = int(sys.argv[2]); SB = int(sys.argv[3]); R = int(sys.argv[4]); ilow = int(sys.argv[5])
    eps = float(sys.argv[6]); N = int(sys.argv[7]); cl = [tuple(map(int, c.split("/"))) for c in sys.argv[8].split(",")]
    itmax = int(sys.argv[9]) if len(sys.argv) > 9 else 60; mu = float(sys.argv[10]) if len(sys.argv) > 10 else 1e-6
    for k, of in cl:
        S = Sys(g, SA, SB, R, ilow, k / of, mu); t = time.time()
        it, m, J = run(S, eps, N, itmax)
        live = [i for i in range(R) if len(J[i][0])]
        lon = [max((h - l).max() for l, h in [J[i]]) if len(J[i][0]) else 0 for i in range(R)]
        print(f"class {k}/{of} eps {eps:.1e} N {N}: {'STABLE' if it > 0 and m > 0 else ('dead' if it > 0 else 'not converged')} after {abs(it)} rounds, measure {m:.3f} of {R}, "
              f"live rows {len(live)}, longest component {max(lon):.4f}, min longest over live rows {min([x for x in lon if x > 0], default=0):.4f}, {time.time()-t:.0f}s", flush=True)
