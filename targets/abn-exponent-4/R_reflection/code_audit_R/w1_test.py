# Curated by Paata Ivanisvili
# Hostile audits of n131_R (Corollary 7d) and n131_O (Corollary W1): sharp form A(S,Sigma) <= |Sigma| m(S).
# For Sigma an interval I, A(S,I) = |I| m(S).  So for the SAME S the difference  E(t) = Phi(S,t Sigma) - Phi(S,t I), |I| = |Sigma| = 1, must be <= o(t)
# if S satisfies the reach conditions.  Hill climbing over Sigma (2-4 intervals) at fixed T0 = t|S|, then E along t for the best Sigma.
# Control: shapes S that violate the reach conditions; there E may grow linearly.
import random, math, sys, json
from abn_hp import delta
SH = {
 # reach conditions satisfied (l = 1); eR, eL, gR, gL at or near the boundary of (W1), (W2)
 "ok1: eR=.5 gR=.25": [(0, 1), (1.25, 1.5)],
 "ok2: eR=eL=1/3 g=.05": [(-1/3, -.05), (0, 1), (1.05, 4/3)],
 "ok3: eR=eL=1/3 g=.2": [(-1/3, -.2), (0, 1), (1.2, 4/3)],
 "ok4: eR=.45 eL=.1 gR=.175": [(-.1, -.02), (0, 1), (1.175, 1.45)],
 "ok5: eR=.4 eL=.2 gR=.1": [(-.2, -.05), (0, 1), (1.1, 1.4)],
 # violated
 "bad1: eR=1.5 (equal gap .5, length 1)": [(0, 1), (1.5, 2.5)],
 "bad2: eR=.9 gR=.1": [(0, 1), (1.1, 1.9)],
 "bad3: eR=2 gR=1": [(0, 1), (2, 3)],
 "bad4: eR=.5 gR=.02 (W2 violated only)": [(0, 1), (1.02, 1.5)],
}
def sig(par, n):
    L = [.02 + x for x in par[:n]]; s = sum(L); G = []; x = 0.
    for i in range(n): G.append((x, x + L[i] / s)); x += L[i] / s + (.01 + 2.5 * par[n + i] ** 2 if i < n - 1 else 0)
    return G
def sc(G, t): return [(a * t, b * t) for a, b in G]
def run(name, T0, rng, evals, Ts):
    S = SH[name]; lS = sum(b - a for a, b in S); t0 = T0 / lS; ref = delta(S, [(0, t0)])[0]; best = None; cnt = 0; pos = 0
    for n in (2, 3, 4):
        loc = None; step = .3
        for i in range(evals):
            par = [rng.random() for _ in range(2 * n - 1)] if i < evals // 3 else [min(1, max(0, x + (rng.gauss(0, step) if rng.random() < .6 else 0))) for x in loc[1]]
            v = delta(S, sc(sig(par, n), t0))[0] - ref; cnt += 1; pos += v > 0
            if loc is None or v > loc[0]: loc = (v, par)
            elif i >= evals // 3: step = max(.01, step * .98)
        if best is None or loc[0] > best[0]: best = (loc[0], sig(loc[1], n))
    G = best[1]; line = []
    for T in Ts:
        t = T / lS; line.append((T, round(delta(S, sc(G, t))[0] - delta(S, [(0, t)])[0], 3)))
    sl = (line[-1][1] - line[-2][1]) / (2 * math.pi * (line[-1][0] - line[-2][0]) / lS)
    print(json.dumps({"S": name, "T0": T0, "evaluations": cnt, "of them E>0": pos, "best E(T0)": round(best[0], 3), "Sigma": [[round(a, 3), round(b, 3)] for a, b in G], "E along T": line, "slope of E/(2 pi t) at the end": round(sl, 4)}), flush=True)
if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1])); T0 = float(sys.argv[2]); ev = int(sys.argv[3]); names = [k for k in SH if any(k.startswith(p) for p in sys.argv[4].split(","))]
    for nm in names: run(nm, T0, rng, ev, (T0, 1.5 * T0, 2 * T0, 3 * T0))
