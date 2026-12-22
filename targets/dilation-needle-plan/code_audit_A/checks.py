# Sanity checks for the hostile audit of constructor_A.md (N105).  No proof depends on them.
import numpy as np
rng = np.random.default_rng(7)
def M(al, a, b, t):
    if np.isinf(al): return np.maximum(a, b)
    if al == 0: return a**t*b**(1-t)
    return (t*a**al+(1-t)*b**al)**(1/al)
# (1) section 4.4: M_alpha(a,b;t) M_q(c,d;t) >= M_beta(ac,bd;t), beta = kappa/(1-kappa), alpha = kappa/(1-n kappa), q = 1/(n-1)
print('(1) exponents and the inequality of section 4.4')
worst = 0
for n in range(2, 9):
    for kap in list(-np.logspace(-3, 3, 25))+[0.0]+list(np.linspace(1e-3, 1/n, 12)):
        al = np.inf if abs(1-n*kap) < 1e-14 else kap/(1-n*kap); q = 1/(n-1); be = kap/(1-kap)
        if al != 0 and not np.isinf(al): assert abs(1/be-(1/al+1/q)) < 1e-9*max(1, abs(1/be))
        if al < 0: assert -1/n < al < 0 and -1 < be < 0 and be/al > 1 and -q/al > 1
        a, b, c, d = np.exp(rng.normal(0, 2, (4, 4000))); t = rng.uniform(0, 1, 4000)
        L, R = M(al, a, b, t)*M(q, c, d, t), M(be, a*c, b*d, t)
        with np.errstate(invalid='ignore', over='ignore'): worst = max(worst, np.nanmax((R-L)/np.maximum(L, R)))
print('    largest relative violation over n=2..8, kappa in [-1000,1/n]: %.1e (rounding level)' % worst)
# (2) radial sets in the disc: mu uniform on the unit disc (kappa=1/2), C an annulus r1<|x|<r2.  The Monge map is radial; on each ray the
# measure 2s ds on (0,1) is kappa-concave.  Adversary: greedily remove from K\C as much of A as condition (I_T) allows.
print('(2) radial example in the disc: mu(A) against phi(mu(C)), A = greedily minimal set with (I_T)')
N = 20000; s = (np.arange(N)+.5)/N; w = 2*s/N
F = np.concatenate([[0], np.cumsum(w)]); edges = np.arange(N+1)/N
for r1, r2 in ((0.3, 0.6), (0.0, 0.5), (0.7, 0.9), (0.45, 0.55)):
    inC = (s > r1) & (s < r2); th = w[inC].sum(); G = np.concatenate([[0], np.cumsum(w*inC)])/th
    T = np.interp(G[:-1]+w*inC/th/2, F, edges)                              # monotone map on rays, at cell centres of C
    for dl in (0.2, 0.5, 0.8):
        inA = np.ones(N, bool); kap = .5
        cells = np.where(~inC)[0]
        # remove cells outside C one by one (outermost first in random order) as long as (I_T) holds for all x in C
        Tc = T[inC]; xc = s[inC]
        def ok(mask):
            S = np.concatenate([[0], np.cumsum(mask)])/N                    # length of A in [0, edges]
            up = np.where(Tc > xc)[0]; dn = np.where(Tc < xc)[0]; val = 0.0
            for idx, sgn in ((up, 1), (dn, -1)):
                x = xc[idx]; Tx = Tc[idx]
                i0 = np.clip((x*N).astype(int), 0, N-1); i1 = np.clip((Tx*N).astype(int), 0, N-1)
                # worst initial piece: compare at every cell edge between x and T(x)
                for k in range(0, len(idx), max(1, len(idx)//400)):
                    lo, hi = sorted((i0[k], i1[k])); e = np.arange(lo, hi+1); 
                    if len(e) < 2: continue
                    y = (e+.5)/N; pos = x[k]
                    len_ = np.abs(y-pos); a_len = np.abs(np.interp(y, edges, S)-np.interp(pos, edges, S))
                    val = max(val, np.max((1-dl)*len_-a_len))
            return val <= 2.0/N
        step = max(1, len(cells)//60)
        for blk in range(0, len(cells), step):
            trial = inA.copy(); trial[cells[blk:blk+step]] = False
            if ok(trial): inA = trial
        muA = w[inA].sum(); phi = (dl*th**kap+1-dl)**(1/kap)
        print('    C: %.2f<|x|<%.2f, theta=%.4f, delta=%.1f: mu(A)=%.4f >= phi=%.4f  %s' % (r1, r2, th, dl, muA, phi, 'ok' if muA >= phi-3e-3 else 'VIOLATION'))
# (3) test example of the report: ball, C = rK, A = RK, equality
print('(3) ball example: R^n - phi for n=1..6:', ' '.join('%.1e' % ((1-dl+dl*r)**n-(dl*(r**n)**(1/n)+1-dl)**n) for n in range(1, 7) for dl, r in ((.3, .6),)))
