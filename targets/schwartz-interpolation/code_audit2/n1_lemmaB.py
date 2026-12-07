"""N1: Lemma B evidence. For p=q=2 (and p=3, q=3/2), on V_N = span{h_0..h_{N-1}}:
   ratio(tau) = sup_{u in V_N} K_2(tau,u; V_N-restricted couple)^2 / N_tau(u)^2,
where K_2^2 = inf_{u=u0+u1, u_j in V_N} ||u0||_(0)^2 + tau^2 ||u1||_(1)^2 (>= true K_2^2, so an upper bound for the
true ratio on V_N). Lemma B predicts sup_tau ratio(tau) bounded independently of N. Sanity: the reverse ratio must be <= 2.
"""
import sys
import numpy as np
from common import hermite_matrix, grid_for, weight_gram, fourier_side, parallel_sum, gen_eig_extremes


def run(p, q, k0, m, Ns, taus):
    out = []
    for N in Ns:
        x, dx = grid_for(N)
        H = hermite_matrix(N, x)
        ax = 1 + x * x
        W0, W1 = ax ** (p * k0), ax ** (p * m)
        V0, V1 = ax ** (q * k0), ax ** (q * m)
        G0 = weight_gram(H, W0, dx) + fourier_side(weight_gram(H, V0, dx), N)
        G1 = weight_gram(H, W1, dx) + fourier_side(weight_gram(H, V1, dx), N)
        row = []
        for t in taus:
            Wt = np.minimum(W0, t * t * W1)
            Vt = np.minimum(V0, t * t * V1)
            Gn = weight_gram(H, Wt, dx) + fourier_side(weight_gram(H, Vt, dx), N)
            P = parallel_sum(G0, t * t * G1)
            lo, hi = gen_eig_extremes(P, Gn)
            lo2, hi2 = gen_eig_extremes(Gn, P)
            row.append((t, hi, hi2))
        out.append((N, row))
    return out


if __name__ == "__main__":
    taus = np.logspace(-7, 0.5, 16)
    for (p, q, k0, m) in [(2, 2, 0.5, 1.0), (2, 2, 0.5, 2.0), (3, 1.5, 1 / 1.5, 2.0)]:
        res = run(p, q, k0, m, [60, 120, 200], taus)
        print(f"p={p} q={q} k0={k0:.3f} m={m}")
        for N, row in res:
            hs = [r[1] for r in row]
            rv = [r[2] for r in row]
            print(f"  N={N:4d} max_tau sup K2^2/N^2 = {max(hs):.3f} (at tau={row[int(np.argmax(hs))][0]:.2e});"
                  f" max reverse sup N^2/K2^2 = {max(rv):.3f}")
            print("     per tau:", " ".join(f"{h:.2f}" for h in hs))
        sys.stdout.flush()
