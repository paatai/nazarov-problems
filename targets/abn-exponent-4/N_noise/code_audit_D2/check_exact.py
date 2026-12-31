# Curated by Paata Ivanisvili
# Exact values at finite t against Theorem 1 and Corollary 2.  F in PW_{T Sigma}, int off S |F|^2 <= 1, |S| = 1:  sup_x log|F_i(x)| (parts), sup log|F(x)| (admissible pair (c)), sup log|f^(T eta)| (pointwise exponent on K_i).
import math, sys, time, numpy as np
from flint import arb, acb, acb_mat, ctx
from exact import gl
from martin import Martin
from bound import *
ctx.prec = 130
def nodes(I, H):
    X = []
    for a, b in I:
        c = (b-a)*H; n = int(1.65*c+13+3*math.sqrt(c)); A, B = arb(a), arb(b)
        for x, w in gl(n): X.append(((A+B)/2+(B-A)/2*x, ((B-A)/2*w).sqrt()))
    return X
span = lambda I: max(b for a, b in I)-min(a for a, b in I)
def prepare(S, Ks):                                 # Ks: list of lists of frequency intervals; returns solver for vectors k
    al = [q for K in Ks for q in K]; Hs, Hq = span(S), span(al); X = nodes(S, Hq); Yk = [nodes(K, Hs) for K in Ks]; Y = [p for y in Yk for p in y]; off = np.cumsum([0]+[len(y) for y in Yk]); n, m = len(X), len(Y); two = arb.pi()*2
    K = acb_mat(n, m, [acb(0, -two*x*y).exp()*(u*v) for x, u in X for y, v in Y]); G = K.conjugate().transpose()*K; A = acb_mat(m, m, [((acb(1) if i == j else acb(0))-G[i, j]).mid() for i in range(m) for j in range(m)]); return Y, off, A
def values(S, Ks, xs, sel):                         # sel: list of (set of cluster indices or None = all, list of positions in xs)
    Y, off, A = prepare(S, Ks); m = len(Y); two = arb.pi()*2; E = [[(acb(0, two*arb(x)*y).exp()*v).mid() for x in xs] for y, v in Y]; cols = []; own = []
    for q, (I, pos) in enumerate(sel):
        ok = [any(off[i] <= r < off[i+1] for i in (I if I is not None else range(len(Ks)))) for r in range(m)]
        for p in pos: cols.append([E[r][p] if ok[r] else acb(0) for r in range(m)]); own.append((q, p))
    k = acb_mat(m, len(cols), [cols[c][r] for r in range(m) for c in range(len(cols))]); z = A.solve(k); out = [dict() for _ in sel]
    for c, (q, p) in enumerate(own): out[q][p] = math.log(abs(float(sum((k[r, c].conjugate()*z[r, c] for r in range(m)), acb(0)).real)))/2
    return out
def grid(S, k=4, kg=2): return [float(x) for x in np.concatenate([a+(b-a)*(.5-.5*np.cos(np.pi*(np.arange(k)+.5)/k)) for a, b in S]+[np.linspace(S[i][1], S[i+1][0], kg+2)[1:-1] for i in range(len(S)-1)])]
def parts(S, C, T, k=4):                            # max over x of log|F_i| for i >= 2 (list), all x on a grid
    Ks = [[(a*T, b*T) for a, b in K] for K in C]; xs = grid(S, k); r = values(S, Ks, xs, [({i}, range(len(xs))) for i in range(1, len(C))]); return [max(d.values()) for d in r]
def mk(l, g): l = np.array(l, float); l = l/l.sum(); S = []; y = 0.; [S.append((y+(float(g[i-1]) if i else 0.), (y := y+(float(g[i-1]) if i else 0.)+float(l[i])))) for i in range(len(l))]; return S
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); lim = float(sys.argv[2]); T1, T2 = 7., 13.; t0 = time.time()
    for h2, g in ((.2, .05), (.35, .1), (.5, .1), (.1, .1)):
        C = [[(0., 1-h2)], [(1-h2+g, 1.+g)]]; B, D, _ = cor2(C); best = (-9,); cur = -9; l, ga = np.ones(3), np.full(2, .3); cnt = 0; tl = time.time()
        while time.time()-tl < lim:
            if cnt < 6: S = [(0., 1.)] if cnt == 0 else mk(np.ones(cnt), np.full(max(cnt-1, 1), (1.6-1)/cnt)); l2 = None
            else:
                l2, g2 = l*np.exp(rng.normal(0, .3, len(l))), ga*np.exp(rng.normal(0, .4, len(ga)))
                if rng.random() < .15 and len(l2) < 5: l2 = np.append(l2, l2.mean()); g2 = np.append(g2, .2)
                S = mk(l2, g2)
            cnt += 1
            if S[-1][1] > 3.2: continue
            v1 = parts(S, C, T1)[0]; v2 = parts(S, C, T2)[0]; sl = (v2-v1)/(math.pi*(T2-T1))
            if sl > best[0]: best = (sl, v2/(math.pi*T2), v2-math.pi*T2*B, [(round(a, 3), round(b, 3)) for a, b in S])
            if l2 is not None and sl > cur: cur, l, ga = sl, l2, g2
        print(f'h1={1-h2} h2={h2} g={g}: B+ = {B:.4f}; {cnt} sets S: largest slope of log|F_2|/(pi t) between t=7 and 13 = {best[0]:.4f} (quotient {best[0]/B:.3f}), value/(pi t) at 13 = {best[1]:.4f}, excess log|F_2|-pi t B+ = {best[2]:.1f}; S = {best[3]}', flush=True)
