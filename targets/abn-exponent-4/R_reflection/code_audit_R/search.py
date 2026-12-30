# Curated by Paata Ivanisvili
# Hostile audit of n131_R: search for a counterexample to Corollary 7d.  S = [0,1] with satellites (case 1: inside [-1/3,4/3]; case 2: one satellite,
# gap+length <= 1/2), Sigma = 2 or 3 intervals.  Objective D = Phi(S,t Sigma) - Phi_interval(T) at fixed T = t|S||Sigma|; hill climbing at several T,
# then the growth of D along t for the best shapes.
import random, math, sys, json
from abn_hp import delta, phi_int
_pi = {}
def ref(T):
    k = round(T, 9)
    if k not in _pi: _pi[k] = delta([(0, 1)], [(0, T)])[0]
    return _pi[k]
def norm(iv):
    iv = sorted(iv); out = [list(iv[0])]
    for a, b in iv[1:]:
        if a <= out[-1][1] + 1e-9: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return [tuple(x) for x in out]
def build(par, case, nS, nG):
    # par in (0,1)^k -> shapes
    p = list(par); S = [(0., 1.)]
    if case == 2:
        g = .5 * p[0] * (1 - .02) + .002; q = (0.5 - g) * p[1]; S.append((1 + g, 1 + g + max(q, 1e-4))); p = p[2:]
    else:
        for i in range(nS):
            u, v, w = p[0], p[1], p[2]; p = p[3:]; e = 1 / 3; l = e * (0.002 + 0.996 * v) * 1.0; pos = (e - l) * w
            if u < .5: S.append((-e + pos, -e + pos + l))
            else: S.append((1 + pos, 1 + pos + l))
    S = norm(S); lens = [0.03 + x for x in p[:nG]]; gaps = [0.005 + 3 * x * x for x in p[nG:2 * nG - 1]]; s = sum(lens); lens = [x / s for x in lens]
    G = []; x = 0.
    for i in range(nG): G.append((x, x + lens[i])); x += lens[i] + (gaps[i] if i < nG - 1 else 0)
    return S, G
def dim(case, nS, nG): return (2 if case == 2 else 3 * nS) + 2 * nG - 1
def scaled(S, G, T):
    lS = sum(b - a for a, b in S); lG = sum(b - a for a, b in G); t = T / (lS * lG); return [(a * t, b * t) for a, b in G]
def D(S, G, T):
    v, TT, N, side = delta(S, scaled(S, G, T)); return v - ref(T)
def climb(case, nS, nG, T, rng, evals):
    k = dim(case, nS, nG); best = None
    for _ in range(max(6, evals // 8)):
        par = [rng.random() for _ in range(k)]; S, G = build(par, case, nS, nG); v = D(S, G, T)
        if best is None or v > best[0]: best = (v, par)
    step = .25; left = evals
    while left > 0 and step > .004:
        par = [min(1, max(0, x + (rng.gauss(0, step) if rng.random() < .5 else 0))) for x in best[1]]; S, G = build(par, case, nS, nG); v = D(S, G, T); left -= 1
        if v > best[0]: best = (v, par); step = min(.3, step * 1.3)
        else: step *= .97
    S, G = build(best[1], case, nS, nG); return best[0], S, G
if __name__ == "__main__":
    seed = int(sys.argv[1]); T = float(sys.argv[2]); runs = int(sys.argv[3]); ev = int(sys.argv[4]); rng = random.Random(seed)
    for r in range(runs):
        case = rng.choice([1, 1, 2]); nS = rng.choice([1, 2, 2, 3]); nG = rng.choice([2, 2, 3])
        v, S, G = climb(case, nS, nG, T, rng, ev)
        fam = [(TT, round(D(S, G, TT), 4)) for TT in (T / 2, T, 1.5 * T, 2 * T)]
        print(json.dumps({"case": case, "T": T, "D": round(v, 4), "S": [[round(a, 4), round(b, 4)] for a, b in S], "Sigma": [[round(a, 4), round(b, 4)] for a, b in G], "D(T')": fam}), flush=True)
