# Curated by Paata Ivanisvili
# Hostile audit of constructor_A.md (target leja-complex-3).  Evidence only.   usage: python3 check_DEF.py [N]     (one process, a few minutes)
# For tau-Leja sequences on grids of several compact sets (infinitely many components, corners, interior nodes, two circles) and several admissible choices:
#  (i)   c-free form of (4.2), two-sided:   -log diam K <= a_n - R_n <= max_k log(||L_{k,n}|| |w_n'(x_k)| / ||w_n||),   R_n = log||w_n|| - (2/n) sum_{1<=j<n} log|w_j(x_j)|
#  (ii)  Lemma 1: the right side of (i) divided by log n (should stay below 1/b + A/log n)
#  (iii) a_n - M_n divided by log n for the sets with known capacity (the auditor's remark: a_n = M_n + O(log n)), averages of a_n over n
#  (iv)  the share of pairs k < n <= N with ||L_{k,n}|| > N^t, and the largest ||L_{k,n}||, in powers of N
#  (v)   Theorem E.1 in the form of Siciak: 0 <= n g(z) + log||w_n|| - log|w_n(z)| <= H(z) M_n for the disc, H(z) = (|z|+1)/(|z|-1)
import sys
import numpy as np
rng = np.random.default_rng(11); N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
def cantor(r, lev, corners):
    P = np.zeros(1, complex); s = 1.0
    for _ in range(lev): s *= r; P = (P[:, None]+(1-r)/r*s*np.array(corners)[None, :]).ravel()
    return P
G = 8192; T = np.exp(2j*np.pi*(np.arange(G)+.5)/G); t = (np.arange(2048)+.5)/2048*2-1
sq = np.concatenate([t-1j, 1+1j*t, -t+1j, -1-1j*t]); I = np.cos(np.pi*(np.arange(G)+.5)/G)+0j
ring = np.concatenate([T]+[q*np.exp(2j*np.pi*np.arange(max(8, int(400*(1-q)**-.5)))/max(8, int(400*(1-q)**-.5))) for q in (0.3, .6, .8, .9, .95, .98, .99)])
ch = (1+np.cos(np.pi*(np.arange(256)+.5)/256))/2; acc = np.concatenate([[0j]]+[2.0**-k+4.0**-k/2*ch for k in range(13)])          # {0} and the intervals [2^-k, 2^-k + 4^-k/2]: not uniformly perfect
sets = {'accumulating intervals': (acc, None), 'ternary Cantor set': (cantor(1/3, 12, (0, 1)), None), 'planar Cantor 1/3': (cantor(1/3, 6, (0, 1, 1j, 1+1j)), None), 'planar Cantor 1/5': (cantor(1/5, 6, (0, 1, 1j, 1+1j)), None),
        'square boundary': (sq, np.log(0.5901702995*2)), 'interval': (I, np.log(.5)), 'disc, inner nodes': (ring, 0.0), 'cross': (np.concatenate([I, 1j*I]), np.log(np.sqrt(2)/2))}
def run(P, tau, mode):
    L = np.zeros(len(P)); X = []; free = np.ones(len(P), bool); W = [0.0]; D = []; l0 = np.log(1/tau); wp = np.zeros(0)
    for m in range(N):
        if m == 0: j = int(rng.integers(len(P)))
        else:
            adm = np.flatnonzero(free & (L >= L[free].max()-l0))
            if tau == 1: j = adm[np.argmax(L[adm])]
            elif mode == 'low': j = adm[np.argmin(L[adm])]
            elif mode == 'crowd': j = adm[np.argmin(np.abs(P[adm]-P[X[int(np.argmin(wp))]]))]
            elif mode == 'inner': j = adm[np.argmin(np.abs(P[adm]))]
            elif mode == 'norm':
                C = rng.choice(adm, min(48, len(adm)), replace=False); j = C[int(np.argmax([(L+np.log(np.abs(P-P[c])+1e-300)).max() for c in C]))]
            else: j = int(rng.choice(adm))
        j = int(j); D.append(L[j]); d = np.log(np.abs(P-P[j])+1e-300); wp = np.append(wp+(d[X] if X else np.zeros(0)), L[j]); L = L+d; free[j] = False; X.append(j); W.append(L[free].max())
    return np.array(X), np.array(W), np.array(D)
print("N = %d;  columns: set, tau, choice | min(a_n-R_n)+log diam (>=0) | max of a_n-R_n-(Lemma 1 max) (<=0) | max_n Lemma-1 term/log n | range of (a_n-M_n)/log n | sum a_n/(N log N) | share of pairs above N^.5, N^1, N^1.5 | log max||L||/log N" % N)
for name, (P, lc) in sets.items():
    dia = np.abs(P[:, None][::max(1, len(P)//600)]-P[None, :]).max()
    for tau, mode in ((1.0, 'max'), (.5, 'low'), (.5, 'crowd'), (.2, 'crowd'), (.1, 'norm'), (.1, 'inner' if 'disc' in name else 'random')):
        X, W, D = run(P, tau, mode); x = P[X]; A = np.log(np.abs(x[:, None]-x[None, :])+np.eye(N)); lo = 9e9; hi = -9e9; l1 = -9; rng1 = [9e9, -9e9]; s = 0; cnt = np.zeros(3); tot = 0; big = 0
        LG = np.zeros(len(P))
        step = 1 if N <= 120 else 5
        for n in range(1, N+1):
            LG = LG+np.log(np.abs(P-x[n-1])+1e-300)
            if n < 2 or (n % step and n > 20): continue
            wp = A[:n, :n].sum(1); nm = LG.max(); lL = np.empty(n)
            for k in range(n): lL[k] = max(0.0, (LG-np.log(np.abs(P-x[k])+1e-300)).max()-wp[k])
            a = lL.mean(); R = nm-2/n*D[1:n].sum(); term = (lL-(nm-wp)).max()
            lo = min(lo, a-R+np.log(dia)); hi = max(hi, a-R-term); l1 = max(l1, term/np.log(n))
            if lc is not None: q = (a-(nm-n*lc))/np.log(n); rng1 = [min(rng1[0], q), max(rng1[1], q)]
            w = step if n > 20 else 1; s += w*a; cnt += w*np.array([(lL > u*np.log(N)).sum() for u in (.5, 1, 1.5)]); tot += w*n; big = max(big, lL.max())
        r = "[%.2f, %.2f]" % tuple(rng1) if lc is not None else "      -      "
        print("%-22s %.1f %-6s | %6.2f | %7.2f | %5.2f | %s | %.3f | %.4f %.4f %.4f | %.2f" % (name, tau, mode, lo, hi, l1, r, s/(N*np.log(N)), *(cnt/tot), big/np.log(N)), flush=True)
print("Theorem E.1, disc with nodes in the open disc:  smallest and largest value of [n log|z| + log||w_n|| - log|w_n(z)|]/(H M_n), n <= N, |z| = 1.05, 1.5, 3")
for tau, mode in ((1.0, 'max'), (.3, 'inner'), (.1, 'low'), (.1, 'norm')):
    X, W, D = run(ring, tau, mode); x = ring[X]; out = []
    for rad in (1.05, 1.5, 3.0):
        z = rad*np.exp(2j*np.pi*np.arange(64)/64); S = np.cumsum(np.log(np.abs(z[:, None]-x[None, :])), 1); n = np.arange(1, N+1); q = (n*np.log(rad)+W[1:]-S)/((rad+1)/(rad-1)*W[1:]); out.append("%.2f: [%.3f, %.3f]" % (rad, q.min(), q.max()))
    print("  tau %.1f %-5s nodes inside: %3d ; " % (tau, mode, (np.abs(x) < .9999).sum()), " ; ".join(out), " max |sum x_j^m|, m = 1, 2, 3: ", np.round([np.abs(np.cumsum(x**m)).max() for m in (1, 2, 3)], 2), "max M_n = %.2f" % W.max(), flush=True)
