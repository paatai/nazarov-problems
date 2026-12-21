"""Constructor D: numerical audit of the explicit measure of Theorem 2.3 (constructor_D.md).

For given p in (2,6), eps, C it builds beta_tilde = B delta_{u0} + d (L/N) sum_l delta_{t_l} exactly as in the proof and checks
 (1) Lemma 2.2: for every j <= J, max_Q Q(1)^2 / int Q^2 d beta_tilde = K_j(1,1) <= 1/((2j+1) eps)
     (K_j = reproducing kernel; computed in mpmath with a Chebyshev basis on [0, 2V]);
 (2) admissibility (Definition 2.1) for random real polynomials P of degree m <= mmax and q in {2, 6, 10}, directly on the atoms;
 (3) the ratio int|a-b|^p d nu / (2^p int|a|^p d mu) >= 1/(1+2/C).
Usage: python3 verify_barrier.py p eps C [mmax] [ntrials]
"""
import sys
import random
import mpmath as mp

mp.mp.dps = 80


def params(p, eps, C):
    J = 0
    while (2 * (J + 1) + 1) * eps < 1:
        J += 1
    N = 8 * J * J + 8
    V = (mp.mpf(2) ** (p / 2) * 8 * C * eps ** (-6)) ** (1 / (3 - mp.mpf(p) / 2))
    L = 2 * V - 1
    d = (2 * V) ** (-mp.mpf(p) / 2) / C
    B = 4 / eps
    u0 = min(mp.mpf(1) / 2, (eps / (4 * C)) ** (2 / (mp.mpf(p) - 2)))
    t = [1 + (l - mp.mpf(1) / 2) * L / N for l in range(1, N + 1)]
    return J, N, V, L, d, B, u0, t


def kernel_at_1(pts, wts, j, scale):
    def basis(u):
        x = 2 * u / scale - 1
        b = [mp.mpf(1), x]
        for _ in range(2, j + 1):
            b.append(2 * x * b[-1] - b[-2])
        return b[: j + 1]
    G = mp.matrix(j + 1, j + 1)
    for u, w in zip(pts, wts):
        b = basis(u)
        for r in range(j + 1):
            for s in range(j + 1):
                G[r, s] += w * b[r] * b[s]
    v = mp.matrix(basis(mp.mpf(1)))
    return (v.T * mp.lu_solve(G, v))[0]


def main():
    p = float(sys.argv[1]); eps = mp.mpf(sys.argv[2]); C = mp.mpf(sys.argv[3])
    mmax = int(sys.argv[4]) if len(sys.argv) > 4 else 7
    ntr = int(sys.argv[5]) if len(sys.argv) > 5 else 200
    J, N, V, L, d, B, u0, t = params(p, eps, C)
    print(f"p={p} eps={eps} C={C}: J={J} N={N} V={mp.nstr(V,6)} d={mp.nstr(d,6)} B={mp.nstr(B,4)} u0={mp.nstr(u0,6)}  dV^3*eps^6/8={mp.nstr(d*V**3*eps**6/8,6)}")
    pts = [u0] + t
    wts = [B] + [d * L / N] * N
    worst = mp.mpf(0)
    for j in range(J + 1):
        K = kernel_at_1(pts, wts, j, 2 * V)
        r = K * (2 * j + 1) * eps
        worst = max(worst, r)
        print(f"  Lemma 2.2, j={j}: K_j(1,1)*(2j+1)*eps = {mp.nstr(r, 8)}  (must be <= 1)")
    print(f"  Lemma 2.2 worst = {mp.nstr(worst, 8)}")
    # atoms of mu (unnormalised): value a, mass
    atoms_alpha = [(mp.mpf(1), mp.mpf(1) / 2), (mp.mpf(-1), mp.mpf(1) / 2)]
    atoms_beta = [(mp.sqrt(u0), B / u0 / 2), (-mp.sqrt(u0), B / u0 / 2)]
    for tl in t:
        atoms_beta += [(mp.sqrt(tl), d * L / (N * tl) / 2), (-mp.sqrt(tl), d * L / (N * tl) / 2)]
    M = sum(w for _, w in atoms_alpha + atoms_beta)
    rnd = random.Random(1)
    worst_adm = mp.mpf(0)
    for trial in range(ntr):
        m = rnd.randint(1, mmax)
        coef = [mp.mpf(rnd.gauss(0, 1)) * mp.mpf(10) ** rnd.uniform(-3, 3) for _ in range(m + 1)]
        P = lambda a: sum(c * a ** i for i, c in enumerate(coef))
        for s in (1, 3, 5):
            q = 2 * s
            lhs = sum(w * (P(a) - P(-a)) ** q for a, w in atoms_alpha) / M  # diagonal part contributes 0
            rhs = 2 ** q * min(1, s * m * eps) * sum(w * P(a) ** q for a, w in atoms_alpha + atoms_beta) / M
            if rhs > 0:
                worst_adm = max(worst_adm, lhs / rhs)
    print(f"  admissibility: max LHS/RHS over {ntr} random P (deg<= {mmax}), q in {{2,6,10}} = {mp.nstr(worst_adm, 8)}  (must be <= 1)")
    num = 2 ** p * sum(w * abs(a) ** p for a, w in atoms_alpha) / M
    den = 2 ** p * sum(w * abs(a) ** p for a, w in atoms_alpha + atoms_beta) / M
    print(f"  ratio int|a-b|^p dnu/(2^p int|a|^p dmu) = {mp.nstr(num/den, 8)}  (bound 1/(1+2/C) = {mp.nstr(1/(1+2/C), 8)})")


if __name__ == "__main__":
    main()
