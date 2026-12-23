# Curated by Paata Ivanisvili
# Extremal value K*(N) of Proposition A for larger N (semidefinite programme with the reflection symmetry k -> N-1-k imposed; numerical evidence only).
# K*(N) = max 1'G1 / tr G over Gram matrices with |<a,b>| <= rho ||a|| ||b|| across every cut.  By averaging over the reflection a symmetric maximiser exists.
import numpy as np, cvxpy as cp, sys, time
def Kstar(N, rho):
    G = cp.Variable((N, N), symmetric=True); J = np.fliplr(np.eye(N)); cons = [cp.trace(G) == 1, J@G@J == G]
    for m in range(1, N//2+1):
        S = np.ones((N, N)); S[:m, :m] = rho; S[m:, m:] = rho; cons.append(cp.multiply(S, G) >> 0)
    pr = cp.Problem(cp.Maximize(cp.sum(G)), cons); pr.solve(solver=cp.CLARABEL); return pr.value
def toep(beta, N):       # value on the exponentials in L^2(|cot(s/2)|^beta): (G1,1)/(N g_0)
    a = np.array([1.]+[0.]*(N-1)); b = a.copy()
    for n in range(1, N): a[n] = a[n-1]*(beta-n+1)/n; b[n] = b[n-1]*(beta+n-1)/n
    g = np.convolve(a, b)[:N]/2; g[0] = 1; return (N+2*sum((N-n)*g[n] for n in range(1, N)))/N
for rho in (0.5, np.sqrt(.5), 0.9):
    beta = 2/np.pi*np.arcsin(rho); xs = []; vs = []; print(f"rho={rho:.4f}, beta={beta:.4f}, doubling exponent log2(1+rho)={np.log2(1+rho):.4f}")
    for N in (4, 8, 12, 16, 24, 32):
        t = time.time(); v = Kstar(N, rho); xs.append(N); vs.append(v)
        print(f"   N={N:3d}  K*={v:.5f}  K*/N^beta={v/N**beta:.4f}   exponentials: {toep(beta, N):.5f}   ({time.time()-t:.0f}s)", flush=True)
    A = np.array([[x**beta, 1.] for x in xs]); c, r, *_ = np.linalg.lstsq(A, np.array(vs), rcond=None)
    A2 = np.array([[x**np.log2(1+rho), 1.] for x in xs]); c2, r2, *_ = np.linalg.lstsq(A2, np.array(vs), rcond=None)
    print(f"   fit a N^beta + b: a={c[0]:.3f} b={c[1]:.3f}, max residual {np.abs(A@c-vs).max():.4f};  with the doubling exponent: max residual {np.abs(A2@c2-vs).max():.4f}", flush=True)
