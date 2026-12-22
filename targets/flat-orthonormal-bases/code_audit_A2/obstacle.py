# Curated by Paata Ivanisvili
# Hostile audit A2 of N187, Proposition 2.1: independent numerical solution of the obstacle problem on the line.
# V = Psi - s_* satisfies on R:  V >= 0,  g >= 0,  V g = 0,  (-Delta)^{1/2} V = pi*sum delta_xi - a + pi*g.
# Discretisation: spectral half-Laplacian on a grid (diagonal pi/(2h), off-diagonal ((-1)^k-1)/(pi k^2 h)), an M-matrix; policy iteration.
import numpy as np
def solve(Xi, a, h=None, pad=None):
    """Xi: list of (xi, multiplicity). Returns grid t, V, g."""
    N = sum(m for _, m in Xi); xs = [x for x, _ in Xi]; h = h or 0.1/a; pad = pad or 3.0*N/a+4/a
    n0 = int(np.floor((min(xs)-pad)/h)); n1 = int(np.ceil((max(xs)+pad)/h)); t = h*np.arange(n0, n1+1); n = len(t)
    k = np.arange(n); c = np.where(k == 0, np.pi/(2*h), 0.0); c[1:] = ((-1.0)**k[1:]-1)/(np.pi*k[1:]**2*h)
    T = c[abs(np.subtract.outer(k, k))]; b = np.full(n, -a)
    for x, m in Xi:                                          # split the point mass linearly between two grid points
        s = (x-t[0])/h; j = int(np.floor(s)); w = s-j; b[j] += np.pi*m*(1-w)/h; b[min(j+1, n-1)] += np.pi*m*w/h
    pos = b > 0; V = np.zeros(n)
    for it in range(200):
        idx = np.where(pos)[0]; V[:] = 0; V[idx] = np.linalg.solve(T[np.ix_(idx, idx)], b[idx]); r = T@V-b   # r = pi g
        new = np.where(V > 0, True, r < -1e-9*a)
        if (new == pos).all(): break
        pos = new
    return t, V, r/np.pi, h
if __name__ == '__main__':
    a = 0.5
    print('one cluster of multiplicity n at 0: |R\\E| should be 2n/a, int q = N, and V has a closed form')
    for n in (1, 3, 10):
        t, V, g, h = solve([(0.0, n)], a, h=0.02 if n < 5 else 0.05); om = (V > 1e-9).sum()*h; q = a/np.pi-g
        i = abs(abs(t)-0.5*n/a).argmin(); s = abs(t[i]); w = np.sqrt(n*n-(a*s)**2); ex = n*np.log((n+w)/(a*s))-w
        print('n=%2d |R-E|=%.3f (2n/a=%.3f, pi n/a=%.3f)  int q over the window=%.3f  V(n/2a)=%.4f exact %.4f' % (n, om, 2*n/a, np.pi*n/a, q.sum()*h, V[i], ex))
