# Curated by Paata Ivanisvili
# Tropical LP of entry 1.26 (S = two intervals s1 >= s2, |S| = 1, gap h; Sigma = [-1/2,1/2]) on a graded mesh.
# Lambda: collocation, rate i->j = (1/pi) int_{cell j} dy/(y-y_i)^2, plus the local second-order correction (w/2pi) f''.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys, time
from scipy.optimize import linprog
pi = np.pi
def mesh(n, Rmax, q=1.08, flat=1.0):
    dx = .5/n
    e = list(np.arange(0, int(round(flat/dx))+1)*dx)
    w = dx
    while e[-1] < Rmax:
        w *= q; e.append(e[-1]+w)
    return np.array(e)
def lam(e):
    # even functions, constant on the cells (e_i,e_{i+1}), zero beyond the last edge
    c = (e[1:]+e[:-1])/2; w = np.diff(e); N = len(c)
    def rate(x, a, b):
        return np.abs(1/(a-x)-1/(b-x))/pi
    K = np.zeros((N, N))
    for i in range(N):
        r = np.zeros(N); j = np.arange(N) != i
        r[j] = rate(c[i], e[:-1][j], e[1:][j])
        r += rate(-c[i], e[:-1], e[1:])
        K[i] = r
    diag = 2/(w/2)/pi
    L = np.diag(diag)-K
    for i in range(N):
        cl = c[i-1] if i > 0 else -c[0]
        cr = c[i+1] if i < N-1 else c[i]+w[i]
        hl, hr = c[i]-cl, cr-c[i]
        al, ar = 2/(hl*(hl+hr)), 2/(hr*(hl+hr))
        k = w[i]/2/pi
        L[i, i] += k*(al+ar)
        L[i, i-1 if i > 0 else 0] -= k*al
        if i < N-1: L[i, i+1] -= k*ar
    return L, c
def solve(s2, h, L, e, n, iR, hull=True, pair=True, W=True):
    # cells 0..n-1 = Sigma (half), cells n..iR-1 = ghost set D. Unknown: t1,t2 on Sigma, m on D (state 1 on top on Sigma).
    s1 = 1-s2; N = iR; A = L[:N, :N]; nm = N-n; nv = 2*n+nm
    T1 = np.zeros((N, nv)); T2 = np.zeros((N, nv)); T0 = np.zeros((N, nv))
    r = np.arange(n); d = np.arange(nm)
    T1[r, r] = 1; T2[r, n+r] = 1; T0[r, r] = 1; T1[n+d, 2*n+d] = 1; T2[n+d, 2*n+d] = 1
    G = [A @ T1, A @ T2, (A @ (T1+T2))[n:]]; b = [np.full(N, pi*s1), np.full(N, pi*s2), np.full(nm, -2*pi*h)]
    if hull: G.append((A @ T0)[:n]); b.append(np.full(n, pi*(1+h)))
    if W: G.append(A @ (T0+T2)); b.append(np.full(N, pi))
    if pair: G.append(A @ (T0+T1)); b.append(np.full(N, 2*pi*s1))
    O = np.zeros((n, nv)); O[r, n+r] = 1; O[r, r] = -1; G.append(O); b.append(np.zeros(n))
    c = np.zeros(nv); c[0] = -1
    res = linprog(c, A_ub=np.vstack(G), b_ub=np.concatenate(b), bounds=(0, None), method="highs")
    return (-res.fun/(pi/2) if res.status == 0 else float("nan")), res
if __name__ == "__main__":
    if sys.argv[1] == "check":
        for n in [20, 40, 80]:
            e = mesh(n, 3.); L, c = lam(e)
            u = np.linalg.solve(L[:n, :n], np.ones(n)); ex = np.sqrt(np.maximum(.25-c[:n]**2, 0))
            print("n", n, "u(0)", u[0], "exact", ex[0], "rel.err", (u[0]-ex[0])/ex[0])
    else:
        ns = [int(x) for x in sys.argv[1].split(",")]; t0 = time.time()
        for a in sys.argv[2].split(";"):
            s2, h = map(float, a.split(","))
            for n in ns:
                e = mesh(n, 60.); L, c = lam(e); best = (-1, 0); row = []
                for R in [.7, 1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48]:
                    iR = int(np.argmin(np.abs(e-R)))
                    v, res = solve(s2, h, L, e, n, iR); row.append((R, round(v, 4)))
                    if v == v and v > best[0]: best = (v, R)
                print("s2", s2, "h", h, "n", n, "max %.4f at R=%g" % best, "| value-1-h = %.4f" % (best[0]-1-h), "|", row, round(time.time()-t0), "s", flush=True)
