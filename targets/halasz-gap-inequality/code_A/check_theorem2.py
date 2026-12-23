# Curated by Paata Ivanisvili
# Numerical check of the construction behind Theorem 2 (complex exponents, lattice with holes J).
# f(x) = sum_j b_j exp(l_j x), c(x) = (f(x)+f(-x))/2, tau = 1/K, D = 4n-1.
# Phi = projection of 1 onto {p in P_D : p(eta)=0 for eta in Y} in L^2 of the Chebyshev weight,
# Psi = |Phi|^2 on [-1,1], R = Psi*S with S in span{T_k : k in J u {0}}, [S,T_k]_Psi = delta_{k0}.
# Prints: ||Phi||^2 (should be >= 1/2), measure of {|Phi| >= 1/4}, residuals of the conditions on R,
# the lattice identity, and the bound |f(0)| <= sum |Rhat_k| * max over admissible lattice points.
import random
import sys

import mpmath as mp

mp.mp.dps = 50


def ortho_cheb(y, deg):
    out = [mp.mpc(1)]
    if deg >= 1:
        t0, t1 = mp.mpc(1), mp.mpc(y)
        out.append(mp.sqrt(2) * t1)
        for _ in range(2, deg + 1):
            t0, t1 = t1, 2 * y * t1 - t0
            out.append(mp.sqrt(2) * t1)
    return out


def build(etas, D, J, degR):
    d = len(etas)
    A = mp.matrix(d, D + 1)
    for i, e in enumerate(etas):
        v = ortho_cheb(e, D)
        for k in range(D + 1):
            A[i, k] = v[k]
    e0 = mp.matrix(D + 1, 1)
    e0[0] = 1
    AH = A.H
    lam = mp.lu_solve(A * AH, A * e0)
    phi = e0 - AH * lam
    norm2 = sum(abs(phi[k]) ** 2 for k in range(D + 1))
    Nq = degR + 3
    nodes = [mp.cos((2 * i + 1) * mp.pi / (2 * Nq)) for i in range(Nq)]
    psi = []
    for y in nodes:
        v = ortho_cheb(y, D)
        psi.append(abs(sum(phi[k] * v[k] for k in range(D + 1))) ** 2)
    J0 = [0] + sorted(J)
    kmax = max(J0)
    basis = [ortho_cheb(y, kmax) for y in nodes]
    G = mp.matrix(len(J0), len(J0))
    for i in range(Nq):
        for a, ka in enumerate(J0):
            for b, kb in enumerate(J0):
                G[a, b] += psi[i] / Nq * basis[i][ka].real * basis[i][kb].real
    rhs = mp.matrix(len(J0), 1)
    rhs[0] = 1
    s = mp.lu_solve(G, rhs)
    Rv = []
    for i, y in enumerate(nodes):
        Rv.append(psi[i] * sum(s[a] * basis[i][ka].real for a, ka in enumerate(J0)))
    Rhat = []
    for k in range(degR + 1):
        acc = sum(Rv[i] * mp.cos(k * (2 * i + 1) * mp.pi / (2 * Nq)) for i in range(Nq)) / Nq
        Rhat.append(acc if k == 0 else 2 * acc)
    return phi, norm2, Rhat, s[0]


def main():
    n = int(sys.argv[1])
    K = int(sys.argv[2])
    holes = int(sys.argv[3])
    seed = int(sys.argv[4])
    random.seed(seed)
    lams = [mp.mpc(random.gauss(0, 2), random.uniform(-3 * n, 3 * n)) for _ in range(n)]
    b = [mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)]
    tau = mp.mpf(1) / K
    etas = []
    for l in lams:
        e = mp.cosh(l * tau)
        if all(abs(e - z) > mp.mpf(10) ** (-30) for z in etas):
            etas.append(e)
    D = 4 * n - 1
    pool = list(range(1, K - 8 * n + 3))
    J = random.sample(pool, min(holes, len(pool)))
    degR = 2 * D + (max(J) if J else 0)
    phi, norm2, Rhat, lam_val = build(etas, D, J, degR)
    f = lambda x: sum(bj * mp.exp(l * x) for bj, l in zip(b, lams))
    c = lambda x: (f(x) + f(-x)) / 2
    resid_eta = max(abs(sum(Rhat[k] * mp.chebyt(k, e) for k in range(degR + 1))) for e in etas)
    resid_gap = max([abs(Rhat[k]) for k in J] + [mp.mpf(0)])
    rhs = -sum(Rhat[k] * c(k * tau) for k in range(1, degR + 1) if k not in J)
    cost = sum(abs(Rhat[k]) for k in range(1, degR + 1))
    mx = max(max(abs(f(k * tau)), abs(f(-k * tau))) for k in range(1, K + 1) if k not in J)
    print(f"n={n} K={K} |J|={len(J)} maxJ={max(J) if J else 0} degR={degR} (<=K: {degR <= K}) d={len(etas)}")
    print(f"  ||Phi||^2={mp.nstr(norm2, 6)} Im(Phi_0)={mp.nstr(phi[0].imag, 3)}")
    print(f"  Rhat_0-1={mp.nstr(Rhat[0] - 1, 3)} max|Rhat_J|={mp.nstr(resid_gap, 3)} max|R(eta)|={mp.nstr(resid_eta, 3)}")
    print(f"  identity error={mp.nstr(abs(c(0) - rhs), 3)}  Lambda={mp.nstr(lam_val, 5)}")
    print(f"  |f(0)|={mp.nstr(abs(f(0)), 6)}  cost={mp.nstr(cost, 6)}  bound={mp.nstr(cost * mx, 6)}  ok={abs(f(0)) <= cost * mx}")


if __name__ == "__main__":
    main()
