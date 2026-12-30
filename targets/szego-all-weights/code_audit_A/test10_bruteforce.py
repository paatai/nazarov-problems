# Curated by Paata Ivanisvili
# Test 10: Psi_A and V against brute force: for A(2)A(-2)!=0 and s near the free state the minimizer of F^0 has no
# eigenvalues, so it also minimizes Lambda_A=sum t(w_n) over all continuations.  Minimize this sum (a convex-looking
# smooth finite problem in the 2M next coefficients, free afterwards) with exact gradient (dH = tr Phi'(J)dJ - a sum dp/p,
# half-line version) and extrapolate M -> infinity.
import numpy as np
from scipy.optimize import minimize
from krein_min import *
rng = np.random.default_rng(31)

def setup(W, M):
    N = W.k + M + W.d + 6
    Phi = Pl.polyint(W.dPhi)
    J0 = np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)
    return N, Phi, J0
def powers(J, n):
    P = [np.eye(len(J))]
    for _ in range(n): P.append(P[-1] @ J)
    return P
def energy_grad(W, q0, p0, v, M, st):
    # Lambda_A(J) = sum_n ( -a log p_{n+1} + <(Phi(J)-Phi(J_0))e_n,e_n> ), half line
    N, Phi, J0 = st
    k = W.k
    q = np.zeros(N); p = np.ones(N)        # p[n]=p_{n+1} couples n,n+1
    q[:k] = q0; p[:k] = p0; q[k:k + M] = v[:M]; p[k:k + M] = 1 + v[M:]
    J = np.diag(q) + np.diag(p[:-1], 1) + np.diag(p[:-1], -1)
    Pw = powers(J, len(Phi) - 1); Pw0 = powers(J0, len(Phi) - 1)
    m = N - W.d - 3
    val = sum(c * np.sum(np.diag(Pw[j])[:m] - np.diag(Pw0[j])[:m]) for j, c in enumerate(Phi)) - 2 * W.nubar * np.sum(np.log(p[:m]))
    D = sum(c * Pw[j] for j, c in enumerate(W.dPhi))
    gq = np.diag(D); gp = np.append(2 * np.diag(D, 1), 0) - 2 * W.nubar / p
    return val, np.concatenate([gq[k:k + M], gp[k:k + M]])
for name, z, eps in (('x^2', [0, 0], .2), ('(x-1)^2', [1, 1], .2), ('x^2(x-1)^2', [0, 0, 1, 1], .1), ('x^4', [0] * 4, .02), ('(x-1)^4', [1] * 4, .02)):
    W = Weight(z); k = W.k
    for trial in range(2):
        q = eps * rng.uniform(-1, 1, k); p = 1 + 0.5 * eps * rng.uniform(-1, 1, k)
        o = minimizer(W, q, p)
        # consistency of the energy with the window sum
        out = []
        for M in (20, 40, 80):
            st = setup(W, M)
            f = lambda v: energy_grad(W, q, p, v, M, st)
            r = minimize(f, np.zeros(2 * M), jac=True, method='BFGS', options={'maxiter': 3000, 'gtol': 1e-11})
            out.append((M, r.x[0], 1 + r.x[M], r.fun))
        chk = abs(Lambda_halfline(W, np.concatenate([q, r.x[:M]]), np.concatenate([p, 1 + r.x[M:]])) - r.fun)
        print(f"{name:11s} Krein: Psi=({o.Psi[0]:+.8f},{o.Psi[1]:.8f}) V={o.V:+.10f}; brute force: " +
              "; ".join(f"M={M}: ({a:+.8f},{b:.8f}) {e:+.10f}" for M, a, b, e in out) + f"  [energy check {chk:.0e}]", flush=True)
