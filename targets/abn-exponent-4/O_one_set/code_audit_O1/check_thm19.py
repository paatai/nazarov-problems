# Curated by Paata Ivanisvili
# Attack on Theorem 19: exact sup over F of |F_(j)(x)| (part of F with frequencies in the j-th component), int off S |F|^2 <= 1, spec F in T*Sigma; S = combs with period ratio rho, and a local search over S.
import math, sys, numpy as np
from flint import arb, acb, acb_mat, ctx
from exact import nodes, hull
from rfun import B, R0
ctx.prec = 150
def parts(S, Q, T, xs, js):                         # max over xs of log|F_part| for the components with indices js (positions in Q)
    TQ = [(a*T, b*T) for a, b in Q]; X = nodes(S, hull(TQ)); Yj = [nodes([q], hull(S)) for q in TQ]; Y = [p for y in Yj for p in y]; off = np.cumsum([0]+[len(y) for y in Yj]); n, m = len(X), len(Y); two = arb.pi()*2
    K = acb_mat(n, m, [acb(0, -two*x*y).exp()*(u*v) for x, u in X for y, v in Y]); G = K.conjugate().transpose()*K; A = acb_mat(m, m, [((acb(1) if i == j else acb(0))-G[i, j]).mid() for i in range(m) for j in range(m)]); res = {}
    for j in js:
        k = acb_mat(m, len(xs), [((acb(0, two*arb(x)*y).exp()*v).mid() if off[j] <= i < off[j+1] else acb(0)) for i, (y, v) in enumerate(Y) for x in xs]); z = A.solve(k); res[j] = max(math.log(abs(float(sum((k[i, c].conjugate()*z[i, c] for i in range(off[j], off[j+1])), acb(0)).real)))/2 for c in range(len(xs)))
    return res
def comb(n, rho): s = 1/n; return [(i*s*rho, i*s*rho+s) for i in range(n)]
def grid(S, k=5): h = hull(S); g = np.concatenate([np.linspace(a, b, k+2)[1:-1] for a, b in S]+[np.linspace(S[i][1], S[i+1][0], 5)[1:-1] for i in range(len(S)-1)]); return [float(x) for x in g]
if __name__ == '__main__':
    T = float(sys.argv[1])
    for s2, g in ((.2, .05), (.2, .15), (.1, .1), (.35, .1)):
        Q = [(0., 1-s2), (1-s2+g, 1+g)]; L, b = B(Q); B2, B2old = b[2]; out = []; best = (-9,)
        for n in (1, 2, 4, 7):
            for rho in ((1,) if n == 1 else (1.15, 1.5, 2., 2.8, 4.)):
                S = comb(n, rho); 
                if hull(S) > 4.2: continue
                v = parts(S, Q, T, grid(S), [1])[1]/(math.pi*T); best = max(best, (v, n, rho))
        print(f'sigma2={s2} g={g}: B_2 = {B2:.4f} (old bound (15.2): {B2old:.4f}, sigma2/2 = {s2/2}, sigma2/2*R(g/sbar) = {s2/2*R0(2*g):.4f}); largest log|F_2|/(pi T) at T={T}: {best[0]:.4f} for comb n={best[1]}, rho={best[2]};  quotient {best[0]/B2:.3f}, excess log|F_2|-pi T B_2 = {(best[0]-B2)*math.pi*T:.2f}', flush=True)
