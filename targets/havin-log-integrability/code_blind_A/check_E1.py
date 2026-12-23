"""Checks for the addition E1 (real p > 2).  Evidence only, not part of any proof.

Part 1 (Lemma E.5 of the report): exact interpolation at the nodes l_k = Q k + r_k, k odd, |k| <= 2M-1, 0 <= r_k < Q/2.
        Sum_k |l_k(t)| for |t| <= D against (2M)^(25/24) log(2M), and the size of u+g at |x| = 1/(e Q)
        for u = (1 - e^{ix})^q against 3 (2M)^(3/8) e^(-2M) |u|_A.
Part 2 (Lemma E.1): a random affine image mod q of an arbitrary (here: badly clustered) set S0 of size about q^alpha
        misses at most a proportion about 1/E|X| of the intervals of length w.
Part 3 (Lemma E.4): sup |P(x)|, |x| <= N, for deg P <= n and |P| <= 1 on a set that misses a proportion eps of the
        intervals, by linear programming, against exp(3 sqrt(sigma) n).
"""
import random
from math import exp, log, sqrt, comb
import numpy as np
from mpmath import mp, mpf, mpc, expj
from scipy.optimize import linprog
from check_arithmetic import next_prime

mp.dps = 120


def part1():
    print("Part 1:   M    Q   D  q   max_t sum|l_k(t)|   (2M)^(25/24)log(2M)   ln|u+g|(1/(eQ))   bound     sum|b_k|")
    rng = random.Random(3)
    for M, Q, D, q in ((10, 200, 5, 5), (20, 200, 6, 6), (40, 400, 6, 6), (80, 400, 6, 6), (80, 60, 4, 4)):
        nodes = [Q * k + rng.randrange(0, Q // 2) for k in range(-(2 * M - 1), 2 * M, 2)]
        w = []
        for a in nodes:
            z = mpf(1)
            for b in nodes:
                if b != a:
                    z *= (a - b)
            w.append(z)

        def ell(t):
            om = mpf(1)
            for b in nodes:
                om *= (t - b)
            return [om / ((t - a) * z) for a, z in zip(nodes, w)]
        ls = max(sum(abs(v) for v in ell(mpf(t))) for t in (-D, -D / 2, 0, D / 2, D))
        uh = [(-1) ** j * comb(q, j) for j in range(q + 1)]          # (1-e^{ix})^q, frequencies 0..q <= 2M
        L = [ell(mpf(j)) for j in range(q + 1)]
        bk = [-sum(uh[j] * L[j][i] for j in range(q + 1)) for i in range(2 * M)]
        x = 1 / (mp.e * Q)
        val = sum(uh[j] * expj(j * x) for j in range(q + 1)) + sum(b * expj(l * x) for b, l in zip(bk, nodes))
        uA = 2 ** q
        print(f"       {M:4d} {Q:4d} {D:3d} {q:2d}   {float(ls):10.3f}        {(2*M)**(25/24)*log(2*M):10.1f}"
              f"         {float(mp.log(abs(val))):10.2f}   {log(3*(2*M)**0.375*uA)-2*M:8.2f}   {float(sum(abs(b) for b in bk)):.2e}")


def part2():
    print("Part 2:     q   |S0|     w   E|X|   missed proportion before / after a random affine map (mean of 40)")
    rng = random.Random(5)
    for q0, alpha in ((3001, 0.5), (3001, 0.8), (20011, 2 / 3)):
        q = next_prime(q0)
        m = int(q ** alpha) + 1
        S0 = list(range(m))                         # one single cluster: worst possible position
        for c in (4, 10):
            w = int(c * q / m)
            J = q // w

            def missed(S):
                return 1 - len({s // w for s in S if s // w < J}) / J
            r = []
            for _ in range(40):
                u, v = rng.randrange(1, q), rng.randrange(q)
                r.append(missed([(u * s + v) % q for s in S0]))
            print(f"        {q:6d} {m:5d} {w:5d} {m*w/q:6.2f}      {missed(S0):.3f} / {np.mean(r):.3f}   (bound 1/E|X| = {q/(m*w):.3f})")


def part3():
    print("Part 3:   J  missed   n    sup|P| (LP)    exp(3 sqrt(sigma) n),  sigma = missed proportion + (2n+1)/J")
    rng = random.Random(7)
    for J, eps, n in ((60, 0.1, 3), (120, 0.1, 6), (240, 0.1, 12), (240, 0.2, 12), (240, 0.1, 24)):
        cells = [j for j in range(J) if rng.random() > eps]
        pts = np.array([-1 + 2 * (j + rng.random()) / J for j in cells])
        V = np.polynomial.chebyshev.chebvander(pts, n)
        A = np.vstack([V, -V])
        best = 0
        for x in np.linspace(-1, 1, 41):
            c = -np.polynomial.chebyshev.chebvander(np.array([x]), n)[0]
            r = linprog(c, A_ub=A, b_ub=np.ones(2 * len(pts)), bounds=[(None, None)] * (n + 1), method="highs")
            best = max(best, -r.fun if r.status == 0 else float("inf"))
        sig = 1 - len(cells) / J + (2 * n + 1) / J
        print(f"        {J:4d}  {1-len(cells)/J:.3f}  {n:3d}   {best:10.3f}     {exp(3*sqrt(sig)*n):12.3e}   sigma={sig:.3f}")


if __name__ == "__main__":
    part1()
    part2()
    part3()
