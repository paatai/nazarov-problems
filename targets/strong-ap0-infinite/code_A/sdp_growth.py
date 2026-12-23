# Curated by Paata Ivanisvili
# Exact extremal value in Proposition A for one-dimensional K_k (numerical SDP, evidence only):
#   K*(N,rho) = max ||sum x_k||^2 / sum ||x_k||^2 over all vectors x_0..x_{N-1} of a Hilbert space with
#   |<a,b>| <= rho ||a|| ||b|| for a in span{x_k: k<m}, b in span{x_k: k>=m}, m=1..N-1.
# In terms of the Gram matrix G: maximise 1'G1 subject to tr G = 1 and the linear matrix inequalities below.
# Proposition A predicts growth N^beta, beta = (2/pi) arcsin(rho).
import sys, time, numpy as np, cvxpy as cp
def K(N, rho, solver):
    G = cp.Variable((N, N), symmetric=True); cons = [cp.trace(G) == 1]
    for m in range(1, N):
        S = np.ones((N, N)); S[:m, :m] = rho; S[m:, m:] = rho
        cons.append(cp.multiply(S, G) >> 0)
    pr = cp.Problem(cp.Maximize(cp.sum(G)), cons); pr.solve(solver=solver); return pr.value
sizes = [2, 4, 8, 16] + ([32] if len(sys.argv) > 1 else [])
for rho in (0.5, np.sqrt(0.5), 0.9):
    beta = 2/np.pi*np.arcsin(rho); prev = None; print(f"rho={rho:.4f} beta={beta:.4f} log2(1+rho)={np.log2(1+rho):.4f}")
    for N in sizes:
        t = time.time(); v = K(N, rho, cp.CLARABEL if N <= 16 else cp.SCS)
        print(f"  N={N:3d} K*={v:.4f} K*/N^beta={v/N**beta:.4f}" + (f" local exponent={np.log2(v/prev):.4f}" if prev else "") + f" ({time.time()-t:.1f}s)", flush=True); prev = v
