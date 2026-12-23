# Curated by Paata Ivanisvili
"""tau-Leja sequences on the boundary Gamma of polygons, on polygonal arcs and on the letter T (capacity 1), n <= N.
Printed at dyadic n: M_n = log ||w_n||, A_n = max_k log(||w_n||/|w_n'(x_k)|), log Lambda_n (Lebesgue function on the grid), running maximum of A over all n so far, and the smallest distance of two nodes.
Choice of x_j, j >= 1, among the grid points with |w_j| >= tau max|w_j|: 'max' (tau = 1), 'rand' (uniform), 'near' (nearest to the previous nodes), 'vert' (nearest to a vertex), 'left' (smallest real part)."""
import sys
from polymap import *
def leja(P, N, start=0, tau=1.0, rule='max', seed=1, stride=1, x0=None):
    z, th = P.points(); z = z[::stride]; rng = np.random.default_rng(seed); G = len(z); L = np.zeros(G); X = []; d = np.zeros(N+1); i = start % G; near = np.full(G, 9.0); dv = np.min(np.abs(z[:, None]-P.V[None]), axis=1); out = []; run = -9; idx = []; ms = 9.0
    for n in range(N):
        x = z[i] if (n or x0 is None) else x0; a = np.abs(z-x); idx.append(i)
        if X: r = np.abs(np.array(X)-x); ms = min(ms, r.min()); r = np.log(r); d[:n] += r; d[n] = r.sum()
        X.append(x)
        with np.errstate(divide='ignore'): L += np.log(a)
        near = np.minimum(near, a); m = L.max(); nn = n+1; A = m-d[:nn].min(); run = max(run, A)
        if tau == 1.0: i = int(np.argmax(L))
        else:
            c = np.flatnonzero(L >= m+np.log(tau)); i = int({'rand': lambda: rng.choice(c), 'near': lambda: c[np.argmin(near[c])], 'vert': lambda: c[np.argmin(dv[c])], 'left': lambda: c[np.argmin(z[c].real)]}[rule]())
        if nn in (25, 50, 100, 200, 400, 800, 1000): out.append((nn, m, A, run, ms, L.copy(), d[:nn].copy()))
    return z, np.array(X), np.array(idx), out
def lebesgue(z, X, L, d):
    s = np.zeros(len(z)); n = len(d)
    with np.errstate(divide='ignore', invalid='ignore'):
        for k in range(n): s += np.nan_to_num(np.exp(L-np.log(np.abs(z-X[k]))-d[k]), nan=0.0, posinf=0.0)
    return s.max()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "inside":     # starting point x_0 inside the hull (closed square), tau = 1 and tau = 0.1; n <= 1000
    P = square(40000); c = P.V.mean(); e = P.V[0]
    for nm, x0, tau, rule in (("centre", c, 1.0, 'max'), ("(centre+corner)/2", (c+e)/2, 1.0, 'max'), ("1e-3 from the corner", e+1e-3*(c-e)/abs(c-e), 1.0, 'max'), ("1e-3 from a side", (P.V[0]+P.V[1])/2+1e-3*P.D[0]*1j, 1.0, 'max'), ("corner", None, 1.0, 'max'), ("centre", c, .1, 'left')):
        z, X, idx, out = leja(P, 1000, 0, tau, rule, x0=x0)
        print("closed square, x_0 = %-22s tau %.1f %-4s |" % (nm, tau, rule), " | ".join("n=%d M %.2f A %.2f (%.2f) logLam %.2f" % (n, m, A, r, np.log(lebesgue(z, X, L, d))) for n, m, A, r, ms, L, d in out if n >= 100), flush=True)
elif __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 400; G = int(sys.argv[2]) if len(sys.argv) > 2 else 24000
    S = [("square", square(G)), ("star 4 tips, 18 deg", star(4, .9, G)), ("rhombus, tip 5.4 deg", star(2, .97, G)), ("bent segment, 90 deg", bent(.5, G)), ("letter T", tee(.6, G))]
    for name, P in S:
        for st, tau, rule in [(0, 1.0, 'max'), (G//8, 1.0, 'max'), (G//8+137, 1.0, 'max'), (0, .5, 'rand'), (0, .5, 'near'), (0, .5, 'vert'), (0, .5, 'left'), (0, .1, 'near'), (0, .1, 'left')]:
            z, X, idx, out = leja(P, N, st, tau, rule)
            print("%-22s start %5d tau %.1f %-4s |" % (name, st, tau, rule), " | ".join("n=%d M %.2f A %.2f (%.2f) logLam %.2f sep %.1e" % (n, m, A, r, np.log(lebesgue(z, X, L, d)), ms) for n, m, A, r, ms, L, d in out), flush=True)
