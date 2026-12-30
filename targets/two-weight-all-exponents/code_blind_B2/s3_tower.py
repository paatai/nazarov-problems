# Curated by Paata Ivanisvili
# S3: the tower with n levels.  Everything is computed from the definitions in the statement (kappa, X_l(P) = A_P(t_l-tau_P), averages f_P).
import sys
from mpmath import mp, mpf
mp.dps = 160
def tower(ms, beta, delta=mpf(1)/32):
    """ms = [m_1,...,m_n] (even), rank n on top.  Returns the cubes and the leaves."""
    n = len(ms); b = mpf(2)**(beta+1); C = []; L = []                          # cube: [parent, sigma, A, tau, gen];  leaf: [cube, r, t]
    def cube(par, s): C.append([par, s, mpf(0), mpf(0), 0 if par < 0 else C[par][4]+1]); return len(C)-1
    def node(D, l, s, c, tau, e, lam_par, slopes, As, f):
        # D = index of the cube, c = E_D(tau) = +-1, e = slope of E_D, slopes / As = max of |slope E_S| (S above or equal D), max |A_P| b^m
        if l == 0: L.append([D, s, tau, f]); return
        m = ms[l-1]; lam = min(lam_par/2, delta/(1+slopes), 1/(1+As)); phi = c/mp.sqrt(n); P = D; prev = mpf(0); sl = slopes; A_ = As
        for i in range(1, m+1):
            a = -2*c*b**i/lam-e if i <= m//2 else prev
            C[P][2] = a-prev; C[P][3] = tau; prev = a; sl = max(sl, abs(e+a)); A_ = max(A_, abs(C[P][2])*b**m)
            Ci = cube(P, s/m); act = i <= m//2
            node(Ci, l-1, s/m, -c if act else c, tau+lam*b**(-i) if act else tau, e+a, lam, sl, A_, f+(phi if act else -phi))
            if i < m: P = cube(P, s*(m-i)/m)
    top = cube(-1, mpf(1)); node(top, n, mpf(1), 1, mpf(0), mpf(0), mpf(1), mpf(0), mpf(0), mpf(0)); return C, L
def check(ms, beta):
    C, L = tower(ms, beta); N = len(C); sf = [mpf(0)]*N; a = [mpf(0)]*N; bb = [mpf(0)]*N; norm = V = mpf(0); lowest = None
    chains = []
    for q, r, t, f in L:
        ch = [q]
        while C[ch[-1]][0] >= 0: ch.append(C[ch[-1]][0])
        chains.append(ch); norm += r*f*f
        for S in ch: sf[S] += r*f
    for (q, r, t, f), ch in zip(L, chains):
        X = [C[P][2]*(t-C[P][3]) for P in ch[1:]]; kap = -(1+sum(X)); y = kap; a[q] += r*y*y; v = kap*sf[q]/C[q][1]
        for P, x in zip(ch[1:], X):
            y += x; a[P] += r*y*y; bb[P] += mpf(2)**(beta*(C[q][4]-C[P][4]))*r*x*x; v += sf[P]/C[P][1]*x
        V += r*v*v; lowest = v if lowest is None else min(lowest, v)
    ra = max(x/c[1] for x, c in zip(a, C)); rb = max(x/c[1] for x, c in zip(bb, C)); W = mpf(1)
    for m in ms: W = W*sum(mpf(2)**(beta*i) for i in range(1, m+1))/m
    print("beta=%.2f n=%d m=%s: %5d leaves, %5d cubes; (a) %.3f, (b) %.3f; int f^2 = %.4f; sum r|Vf|^2 = %.4f (/n: %.3f), min Vf = %.4f, sqrt(n)/2 = %.4f; W_n = %.1f" % (float(beta), len(ms), ms, len(L), N, ra, rb, norm, V, V/len(ms), lowest, mp.sqrt(len(ms))/2, W), flush=True)
if __name__ == "__main__":
    q = mpf(1)/4
    for ms in ([4], [4, 4], [4, 4, 6], [4, 4, 6, 10], [4, 4, 6, 10, 14], [32], [32, 52]): check(ms, q)
    for ms in ([4], [4, 8], [32]): check(ms, mpf(1))
    for ms in ([4], [4, 32], [4, 60], [6, 60]): check(ms, mpf(19)/10)
    for ms in ([4], [4, 40]): check(ms, mpf(3))
