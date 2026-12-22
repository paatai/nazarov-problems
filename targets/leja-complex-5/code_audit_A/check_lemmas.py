# Curated by Paata Ivanisvili
"""Numerical check of Lemma 3, Lemma 4 and Steps 2, 3 of the main proof on real Leja sequences, with G_j = union of the discs B(x_l, delta), j < l <= m, l != k (no sets Z).
Discs of radius delta << separation: Green functions are sums of point charges, error O(delta/separation).  For y outside G_j let c^(j) be the masses of the harmonic measure nu_j, c0 = g_{G_j}(y,inf).
(a) identity  M_m - V_m^(k)(y) = [M_m - int V_m dnu_m] + sum_{j != k} (gamma_j - g_{G_j}(y,inf)) + int log|z-x_k| dnu_k + sum J_j,
    J_j = int V_j dnu_j - int V_j dnu_{j-1} ;   (b) J_j <= p_j (1 + log(2/tau)) ;
(c) gamma_j/L_+ <= p_j <= gamma_j/L_- ;  (d) gamma(G_j) - gamma(G_{j-1}) >= p_j gamma_j/2 ;  (e) sum gamma_j^2 <= 4 L_+^2 (j >= 1).   d1 = separation/200 plays the role of delta_1."""
import sys
from polymap import *
from leja_num import leja
def test(name, P, m, tau, rule, G=8000, seed=3):
    z, X, idx, out = leja(P, m+1, 0, tau, rule, seed); D = np.abs(X[:, None]-X[None]); np.fill_diagonal(D, 1); LD = np.log(D); sep = (D+9*np.eye(m+1)).min(); d1 = sep/200; dl = tau*d1**2/20; diam = max(abs(a-b) for a in P.V for b in P.V); Dst = diam+1; Lp = np.log(4*Dst**2/dl**2); Lm = np.log(d1/dl)
    Vj = np.zeros((m+1, m+1))                       # Vj[j,l] = log|w_j(x_l)|, l >= j
    for j in range(1, m+1): Vj[j] = Vj[j-1]+LD[j-1]
    V = lambda y: np.log(np.abs(y-X[:m])); L = np.zeros(len(z))
    with np.errstate(divide='ignore'):
        for x in X[:m]: L += np.log(np.abs(z-x))
    M = L.max(); rng = np.random.default_rng(seed); res = []
    near = P.V[0]+P.D[0]*1e-3
    ys = [(z[rng.integers(len(z))]+(rng.normal()+1j*rng.normal())*d1, None) for _ in range(6)]+[(X[k], k) for k in (0, 1, m//3, m//2, m-2, m-1)]+[(z[rng.integers(len(z))], int(rng.integers(m))) for _ in range(3)]
    for y, k in ys:
        def solve(S):
            n = len(S); A = np.zeros((n+1, n+1)); A[:n, :n] = LD[np.ix_(S, S)]; A[range(n), range(n)] = np.log(dl); A[:n, n] = 1; A[n, :n] = 1; b = np.append(np.log(np.abs(X[S]-y)), 1.0); return np.linalg.solve(A, b)
        S = [m]; sol = solve(S); robin = lambda S, s: (s[:-1]*np.log(np.abs(y-X[S]))).sum()+s[-1]; cur = robin(S, sol); start = cur; W = M-Vj[m, m]; tot = W; sq = 0; sm = 0; worst = [0, 9, 0, 9]
        lhs = M-sum(np.log(abs(y-X[i])) for i in range(m) if i != k); g0 = 0
        for j in range(m-1, -1, -1):
            c = sol[:-1]
            if j == k: tot += (c*LD[j, S]).sum()    # int log|z-x_k| dnu_k
            else:
                gam = -np.log(abs(y-X[j]))+(c*LD[j, S]).sum()+sol[-1]; tot += gam-sol[-1]
                if j == 0: g0 = gam
                else: sq += gam**2; sm += gam
            if j >= 1:
                Ij = (c*Vj[j, S]).sum()             # int V_j dnu_j
                if j != k:
                    S2 = S+[j]; s2 = solve(S2); p = s2[-2]; r2 = robin(S2, s2); J = Ij-(s2[:-1]*Vj[j, S2]).sum(); tot += J
                    worst[0] = max(worst[0], J/(p*(1+np.log(2/tau)))); worst[1] = min(worst[1], p*Lp/gam); worst[2] = max(worst[2], p*Lm/gam); worst[3] = min(worst[3], (cur-r2)/(p*gam/2)); S, sol, cur = S2, s2, r2
        res.append((abs(lhs-tot), lhs, sm, sq/(4*Lp**2), g0/Lp, (start-cur)/(2*Lp), *worst))
    R = np.array(res)
    print("%-10s m=%3d tau %.1f %-4s L_-=%.1f L_+=%.1f | (a) max error %.1e, M-V(y) in [%.1f,%.1f], sum gamma_j <= %.1f | (b) max %.2f<=1 | (c) %.2f>=1, %.2f<=1 | (d) min %.2f>=1 | (e) sum gamma^2/(4L_+^2) <= %.3f, gamma_0/L_+ <= %.2f, Robin fall/(2L_+) <= %.2f"
          % (name, m, tau, rule, Lm, Lp, R[:, 0].max(), R[:, 1].min(), R[:, 1].max(), R[:, 2].max(), R[:, 6].max(), R[:, 7].min(), R[:, 8].max(), R[:, 9].min(), R[:, 3].max(), R[:, 4].max(), R[:, 5].max()), flush=True)
for name, P in (("square", square(8000)), ("rhombus", star(2, .97, 8000)), ("star", star(4, .9, 8000)), ("bent", bent(.5, 8000))):
    for m, tau, rule in ((60, 1.0, 'max'), (60, .3, 'near'), (120, 1.0, 'max')): test(name, P, m, tau, rule)
