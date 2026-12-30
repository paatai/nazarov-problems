# Curated by Paata Ivanisvili
# Hostile audit no. 2 of n162_U: independent attack on Lemma 3 and Lemma 4 (gain of a layer).
# For S a proper subset of the p nodes, R the complement:
#   gain(S) = log max_{c in R}|u_S(c)| + min_{|omega|=1} log|v_S(X omega)|, X = 1+P0/p.
#   (1.2): ratio12(S) = max_{c in S} d_c|u_S^{(c)}(c)| / max_{c' in R}|u_S(c')|  (claimed <= 12).
# Attack: structured sets, random sets with structured densities, and descent over single flips and swaps, from many starts.
import numpy as np, sys
rng = np.random.default_rng(20261230)

def nodes(p, al):
    b = np.cos(al / 2)
    th = np.pi * (np.arange(p) + .5) / p
    t = 2 * np.arccos(b * np.cos(th))
    d = np.sin(th) / (p * np.sin(t / 2))
    return b, t, np.exp(1j * t), d

class Layer:
    def __init__(self, p, P0, al=None, mult=8):
        al = 2 / np.sqrt(p) if al is None else al
        self.p = p
        self.b, self.t, self.z, self.d = nodes(p, al)
        D = np.abs(self.z[:, None] - self.z[None, :]); np.fill_diagonal(D, 1)
        self.L = np.log(D)
        ang = np.concatenate([self.t, np.linspace(0, 2 * np.pi, mult * p, endpoint=False)])
        self.V = np.log(np.abs((1 + P0 / p) * np.exp(1j * ang)[:, None] - self.z[None, :]))
        self.totV = self.V.sum(1); self.totL = self.L.sum(1)
    def gain(self, S):
        lu = self.L[:, S].sum(1)
        lv = self.totV - self.V[:, S].sum(1)
        return lu[~S].max() + lv.min()
    def ratio12(self, S):
        if not S.any(): return 0.
        lu = self.L[:, S].sum(1)         # for c in S this is log|u_S^{(c)}(c)| because the diagonal is 0
        return np.exp((np.log(self.d[S]) + lu[S]).max() - lu[~S].max())

def structured(p):
    out = [np.zeros(p, bool)]
    for m in (2, 3, 4, 5, 8):                    # periodic patterns
        for r in range(m):
            S = np.zeros(p, bool); S[r::m] = True; out += [S, ~S]
    for f in np.linspace(0.05, 0.95, 10):        # arcs in three positions
        l = max(1, int(f * p))
        for a in (0, p // 4, (p - l) // 2, p - l):
            S = np.zeros(p, bool); S[(a + np.arange(l)) % p] = True; out += [S, ~S]
    for j in range(p):                           # all but one, all but two neighbours, all but opposite points
        S = np.ones(p, bool); S[j] = False; out.append(S.copy()); S[(j + 1) % p] = False; out.append(S.copy())
        S = np.ones(p, bool); S[j] = False; S[(j + p // 2) % p] = False; out.append(S)
    for k in range(60):                          # smooth random densities
        x = np.arange(p) / p; q = .5 + .5 * np.sin(2 * np.pi * (rng.integers(1, 6) * x + rng.random())) * rng.random()
        out.append(rng.random(p) < q)
    for k in range(60):
        out.append(rng.random(p) < rng.random())
    return [S for S in out if not S.all()]

def descend(f, S, sign):
    cur = f(S); p = len(S); imp = True
    while imp:
        imp = False
        for j in rng.permutation(p):
            S[j] ^= True
            if S.all(): S[j] ^= True; continue
            v = f(S)
            if sign * v < sign * cur - 1e-10: cur = v; imp = True
            else: S[j] ^= True
        A = np.flatnonzero(S); B = np.flatnonzero(~S)
        for _ in range(4 * p):                   # random swaps
            if len(A) == 0 or len(B) == 0: break
            i = rng.choice(A); j = rng.choice(B)
            if not S[i] or S[j]: continue
            S[i] = False; S[j] = True; v = f(S)
            if sign * v < sign * cur - 1e-10: cur = v; imp = True
            else: S[i] = True; S[j] = False
    return cur, S

if __name__ == "__main__":
    ps = [int(x) for x in sys.argv[1].split(",")]; P0s = [float(x) for x in sys.argv[2].split(",")]
    for p in ps:
        b, t, z, d = nodes(p, 2 / np.sqrt(p))
        D = np.abs(z[:, None] - z[None, :]); np.fill_diagonal(D, np.inf)
        print(f"p={p}: b^p={b**p:.4f}, min |c-c'|/max(d,d')={(D/np.maximum(d[:,None],d[None,:])).min():.4f}, p*max d={p*d.max():.4f}, p^2*min d={p*p*d.min():.4f}")
        for P0 in P0s:
            G = Layer(p, P0); C = structured(p)
            vals = sorted([(G.gain(S), i) for i, S in enumerate(C)])
            best = np.inf; bS = None
            for _, i in vals[:8]:
                v, S = descend(G.gain, C[i].copy(), 1)
                if v < best: best = v; bS = S.copy()
            w = max(G.ratio12(S) for S in C)
            r = sorted([(-G.ratio12(S), i) for i, S in enumerate(C)])
            for _, i in r[:4]:
                v, S = descend(G.ratio12, C[i].copy(), -1); w = max(w, v)
            print(f"  P0={P0:g}: gain(empty)={G.gain(np.zeros(p,bool)):.3f}, min gain structured={vals[0][0]:.3f}, after descent={best:.3f} (|S|={bS.sum()}), exponent (min gain)/log(P0)={best/np.log(P0) if P0>1 else float('nan'):.3f}; max of (1.2) ratio={w:.3f}", flush=True)
