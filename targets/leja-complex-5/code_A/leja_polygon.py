# Curated by Paata Ivanisvili
"""Leja sequence (tau = 1) on the boundary of a polygon given by its vertices (counterclockwise); grid graded towards all vertices.
Output at dyadic n: max_k A_{n,k}, A_{n,k} = log(||w_n||/|w_n'(x_k)|), the node where it is attained, its distance to the nearest
re-entrant vertex, and the running maximum.  Evidence only."""
import numpy as np, sys
def grid(verts, M):
    out = []
    for a, b in zip(verts, np.roll(verts, -1)):
        u = (np.arange(M)+0.5)/M; s = np.where(u < .5, (2*u)**1.5/2, 1-(2*(1-u))**1.5/2); out.append(a+(b-a)*np.concatenate([[0.0], s]))
    return np.concatenate(out)
def reentrant(v):
    e = np.roll(v, -1)-v; f = v-np.roll(v, 1); return v[np.imag(np.conj(f)*e) < 0]
def run(verts, N, M, start):
    z = grid(verts, M); r = reentrant(verts); L = np.zeros(len(z)); X = []; d = np.zeros(N+1); i = start % len(z); best = -9; lines = []
    for n in range(N):
        x = z[i]
        if X:
            q = np.log(np.abs(np.array(X)-x)); d[:n] += q; d[n] = q.sum()
        X.append(x)
        with np.errstate(divide='ignore'): L += np.log(np.abs(z-x))
        i = int(np.argmax(L)); m = n+1; k = int(d[:m].argmin()); A = L[i]-d[k]; best = max(best, A)
        if m in (16, 32, 64, 128, 256, 512, 1000, 2000) or m == N:
            dist = np.abs(X[k]-r).min() if len(r) else np.nan
            lines.append("n=%4d  max_k A=%6.2f  (k=%d, x_k=%.4f%+.4fi, distance to the nearest re-entrant vertex %.4f)  running max %.2f" % (m, A, k, X[k].real, X[k].imag, dist, best))
    return lines
if __name__ == '__main__':
    polys = {'L-shaped polygon (re-entrant corner at 1+i, interior angle 3pi/2)': np.array([0, 2, 2+1j, 1+1j, 1+2j, 2j]),
             'comb-like polygon (two re-entrant corners, interior angles 3pi/2)': np.array([0, 3, 3+1j, 2+1j, 2+.3j, 1+.3j, 1+1j, 1j])}
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    for name, v in polys.items():
        for start in (0, 4321):
            print(name, "start index", start); print("\n".join(run(v, N, 2000, start)), flush=True)
