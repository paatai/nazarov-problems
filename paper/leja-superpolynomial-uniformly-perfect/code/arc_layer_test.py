# Curated by Paata Ivanisvili
# Tests of Section 2 of the paper: the nodes of a layer (Lemma 2.3) and the gain of a layer for arbitrary sets S (Lemma 2.4, Remark 2.5).
# gain(S,X) = log max_{c not in S}|u_S(c)| + min_zeta log|v_S(X zeta)|, X = 1 + P0/p; P0 in this program is B_0 in the paper.
import numpy as np
rng = np.random.default_rng(1)
def nodes(p, al):
    b = np.cos(al / 2); th = np.pi * (np.arange(p) + .5) / p; t = 2 * np.arccos(b * np.cos(th)); return b, th, t, np.exp(1j * t)
def lemma3(p):
    b, th, t, z = nodes(p, 2 / np.sqrt(p)); d = np.sin(th) / (p * np.sin(t / 2)); D = np.abs(z[:, None] - z[None, :]); np.fill_diagonal(D, 1)
    dP = np.exp(np.log(D).sum(1)); np.fill_diagonal(D, np.inf)
    print(f"p={p}: d_r|P'| / b^(p-1) in [{(d*dP/b**(p-1)).min():.6f},{(d*dP/b**(p-1)).max():.6f}], b^p={b**p:.3f}, min |c-c'|/max(d,d') = {(D/np.maximum(d[:,None],d[None,:])).min():.3f}")
class Gain:
    def __init__(s, p, P0):
        b, th, t, z = nodes(p, 2 / np.sqrt(p)); s.p = p; D = np.abs(z[:, None] - z[None, :]); np.fill_diagonal(D, 1); s.L = np.log(D)
        om = np.exp(1j * np.concatenate([t, np.linspace(0, 2 * np.pi, 4 * p, endpoint=False)])); s.V = np.log(np.abs((1 + P0 / p) * om[:, None] - z[None, :]))
    def __call__(s, S):   # S boolean vector
        R = ~S; return (s.L[R][:, S].sum(1)).max() + (s.V[:, R].sum(1)).min()
for p in [16, 64, 256]: lemma3(p)
for p in [32, 64, 128]:
    for P0 in [2, 4, 8, 16]:
        G = Gain(p, P0); best = np.inf; cand = []
        for k in range(300):
            q = rng.random(); S = rng.random(p) < q; cand.append(S)
        for a in range(0, p, max(1, p // 16)):          # complements of arcs, arcs
            for l in range(1, p, max(1, p // 24)):
                S = np.ones(p, bool); S[np.arange(a, a + l) % p] = False; cand.append(S); cand.append(~S)
        vals = [(G(S), i) for i, S in enumerate(cand) if not S.all()]
        vals.sort(); starts = [cand[i].copy() for _, i in vals[:6]]
        for S in starts:                                 # local search: flip single points as long as the gain decreases
            cur = G(S); imp = True
            while imp:
                imp = False
                for j in rng.permutation(p):
                    S[j] ^= True
                    if S.all(): S[j] ^= True; continue
                    v = G(S)
                    if v < cur - 1e-9: cur = v; imp = True
                    else: S[j] ^= True
            best = min(best, cur)
        print(f"p={p} P0={P0}: minimal gain found {best:.3f}, log P0 = {np.log(P0):.3f}", flush=True)
