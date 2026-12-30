# Curated by Paata Ivanisvili
# Hostile audit of n131_R: genuinely separated shapes for Corollary 7d.  Rate r = (Phi(T2)-Phi(T1))/(pi (T2-T1)), compared with the rate of two intervals.
# Climb on D = Phi - Phi_interval at T1 with lower bounds for gaps and lengths, then rates up to 1-lambda = 1e-40.
import random, math, sys, json
from abn_hp import delta
from search import ref, norm, scaled
def build(par, case, nS, nG, gm):
    p = list(par); S = [(0., 1.)]
    if case == 2:
        g = gm + (.5 - 2 * gm) * p[0]; q = gm + (.5 - g - gm) * p[1]; S.append((1 + g, 1 + g + q)); p = p[2:]
    else:
        for i in range(nS):
            u, v, w = p[:3]; p = p[3:]; e = 1 / 3; g = gm + (e - 2 * gm) * v; q = gm + (e - g - gm) * w
            S.append((1 + g, 1 + g + q) if u > .5 else (-g - q, -g))
    S = norm(S); L = [0.05 + x for x in p[:nG]]; s = sum(L); L = [x / s for x in L]; G = []; x = 0.
    for i in range(nG): G.append((x, x + L[i])); x += L[i] + (0.05 + 2 * p[nG + i] ** 2 if i < nG - 1 else 0)
    return S, G
def main(seed, T, runs, ev):
    rng = random.Random(seed)
    for r in range(runs):
        case = rng.choice([1, 2]); nS = rng.choice([1, 2]); nG = rng.choice([2, 3]); gm = rng.choice([.03, .06, .1]); k = (2 if case == 2 else 3 * nS) + 2 * nG - 1; best = None; step = .3
        def ev1(par): S, G = build(par, case, nS, nG, gm); return delta(S, scaled(S, G, T))[0] - ref(T)
        for i in range(ev):
            par = [rng.random() for _ in range(k)] if best is None or i < ev // 5 else [min(1, max(0, x + (rng.gauss(0, step) if rng.random() < .5 else 0))) for x in best[1]]
            v = ev1(par)
            if best is None or v > best[0]: best = (v, par)
            elif i >= ev // 5: step = max(.01, step * .98)
        S, G = build(best[1], case, nS, nG, gm); ph = {TT: delta(S, scaled(S, G, TT))[0] for TT in (15., 22., 29.6)}
        rate = (ph[29.6] - ph[22.]) / (math.pi * 7.6); rr = (ref(29.6) - ref(22.)) / (math.pi * 7.6)
        print(json.dumps({"case": case, "gmin": gm, "S": [[round(a, 3), round(b, 3)] for a, b in S], "Sigma": [[round(a, 3), round(b, 3)] for a, b in G], "D(T1)": round(best[0], 3), "D(15,22,29.6)": [round(ph[x] - ref(x), 3) for x in ph], "log10(1-lambda) at 29.6": round(-ph[29.6] / math.log(10), 2), "rate": round(rate, 4), "rate of intervals": round(rr, 4)}), flush=True)
if __name__ == "__main__": main(int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
