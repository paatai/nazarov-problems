# Curated by Paata Ivanisvili
"""Floating-point checks for paper/zygmund-union-large-sets, draft 1.

F  the form (4.2) of Turan's lemma and the integral (5.4)
G  Lemma 4.2: the bound P(A(g)^2 <= u) <= e*u for sums of exponential variables
H  Proposition 4.5: only the sets S with |S|=s that meet every group survive in Delta,
   and E|Delta|^2 = 2^s * (sum of ||F_S||^2 over these S)
I  Lemma 7.2: identity f = nu_omega * g_omega, and the ratio ||f||_4/(K_d ||f||)
K  Proposition 5.2 with J=0 and J=3: mu{|f|<=eps} <= (mu x P){|F_x|<=2eps} + error term
L  Theorem 5 for N_j=10^j: size of mu{|f|<=eps} for random f (illustration, no test)
No proof depends on these checks; F, G, I are tests of inequalities on random samples.
"""
import itertools
import math

import numpy as np

rng = np.random.default_rng(20261222)


def dist_fun(freq, c, M):
    """|f| at the M points (m+t)/M with one random t (so that exact zeros are not hit),
    f = sum c e(freq x); the frequencies are reduced mod M exactly."""
    a = np.zeros(M, complex)
    t = rng.random()
    for k, v in zip(freq, c):
        a[int(k) % M] += v * np.exp(2j * np.pi * int(k) * t / M)
    return np.abs(np.fft.ifft(a) * M)


def part_F():
    worst = wint = 0.0
    M = 1 << 16
    for n in range(2, 9):
        for t in range(40):
            if t % 2:
                fr = rng.choice(4000, n, replace=False)
                c = rng.normal(size=n) + 1j * rng.normal(size=n)
                v = dist_fun(fr, c / np.linalg.norm(c), M)
            else:                                        # a zero of order n-1: (1-z^q)^(n-1)
                q = int(rng.integers(1, 50))
                nrm = math.sqrt(sum(math.comb(n - 1, k)**2 for k in range(n)))
                x = (np.arange(M) + rng.random()) / M
                v = np.abs(2 * np.sin(np.pi * q * x))**(n - 1) / nrm
            for e in range(1, 25):
                d = 10.0**(-e / 3)
                b = 14 * d**(1 / (n - 1))
                if b >= 2e-2:                            # above the resolution of the grid
                    worst = max(worst, np.mean(v <= d) / b)
            wint = max(wint, np.mean(v**(-1 / (2 * n))))
    assert worst <= 1 and wint <= 15
    print("F  (4.2): largest left/right = %.3f;  (5.4): largest integral = %.3f (bound 15), n=2..8"
          % (worst, wint))


def part_G():
    worst = 0.0
    for _ in range(60):
        k = rng.integers(1, 9)
        s = rng.dirichlet(np.full(k, 0.4))
        T = rng.exponential(size=(200000, k)) @ s
        for u in (0.3, 0.1, 0.03, 0.01):
            worst = max(worst, np.mean(T <= u) / (math.e * u))
    print("G  P(A^2<=u)/(e u): largest value on 60 random laws = %.3f" % worst)
    assert 2 * math.e <= 6 and 2 * math.sqrt(2) <= 3 and 1 - math.exp(-4) >= 0.5


def part_H():
    """n=6 variables, each on the 5-point group (exact expectation of polynomials of degree <=2 in
    every variable), s=2, F with terms |S|<=2, groups B1,B2."""
    n, q, s = 6, 5, 2
    w = np.exp(2j * np.pi / q)
    B = [(0, 1, 2), (3, 4, 5)]
    terms = {}
    for S in [()] + [(i,) for i in range(n)] + list(itertools.combinations(range(n), 2)):
        for k in itertools.product((-2, -1, 1, 2), repeat=len(S)):
            terms[(S, k)] = rng.normal() + 1j * rng.normal()

    def ev(z):
        r = np.zeros(z.shape[0], complex)
        for (S, k), c in terms.items():
            p = np.full(z.shape[0], c)
            for i, e in zip(S, k):
                p = p * z[:, i]**e
            r += p
        return r

    X = rng.integers(0, q, size=(4000, n))
    Y = rng.integers(0, q, size=(4000, n))
    zx, zy = w**X, w**Y
    D = np.zeros(4000, complex)
    for T in itertools.product((0, 1), repeat=s):
        z = zx.copy()
        for i in range(s):
            if T[i]:
                z[:, B[i]] = zy[:, B[i]]
        D += (-1)**sum(T) * ev(z)
    R = np.zeros(4000, complex)
    mass = 0.0
    for (S, k), c in terms.items():
        if len(S) == 2 and S[0] in B[0] and S[1] in B[1]:
            R += c * (zx[:, S[0]]**k[0] - zy[:, S[0]]**k[0]) * (zx[:, S[1]]**k[1] - zy[:, S[1]]**k[1])
            mass += abs(c)**2
    err = np.max(np.abs(D - R))
    print("H  Delta = sum over transversal S: max error %.1e;  E|Delta|^2/(2^s*mass) = %.3f (sample of 4000)"
          % (err, np.mean(np.abs(D)**2) / (2**s * mass)))
    for s in range(1, 8):
        cnt = sum(1 for a in itertools.product(range(s), repeat=s) if len(set(a)) == s)
        assert cnt == math.factorial(s)


def part_I():
    worst = 0.0
    err = 0.0
    for D, d, n in ((1, 1, 6), (1, 2, 6), (2, 1, 5), (2, 2, 5), (1, 3, 6), (3, 2, 4)):
        N = [1]
        for _ in range(n - 1):
            N.append(N[-1] * (2 * D + 2))
        vec = [k for k in itertools.product(range(-D, D + 1), repeat=n) if sum(x != 0 for x in k) <= d]
        fr = [sum(a * b for a, b in zip(k, N)) for k in vec]
        assert len(set(fr)) == len(fr)
        Kd = 3**(d * D / 2) * (2 * D)**d
        M = 1
        while M < 8 * max(map(abs, fr)) + 8:
            M *= 2
        for t in range(12):
            c = rng.normal(size=len(vec)) + 1j * rng.normal(size=len(vec))
            if t % 3 == 1:
                c = np.ones(len(vec), complex)
            if t % 3 == 2:
                c = c * (rng.random(len(vec)) < 0.1)
                c[rng.integers(len(vec))] = 1
            c = c / np.linalg.norm(c)
            v = dist_fun(fr, c, M)
            worst = max(worst, np.mean(v**4)**0.25 / Kd)
        # identity f = nu_omega * g_omega through the coefficients of nu_omega
        om = rng.random(n)
        x = np.arange(M) / M
        nu = np.ones(M)
        for j in range(n):
            nu = nu * (1 + sum(np.cos(2 * np.pi * kk * ((N[j] * np.arange(M)) % M / M + om[j]))
                               for kk in range(1, D + 1)) / D)
        assert nu.min() > -1e-9 and abs(nu.mean() - 1) < 1e-9
        h = np.fft.fft(nu) / M
        for k, r in zip(vec, fr):
            supp = sum(a != 0 for a in k)
            g = (2 * D)**supp * np.exp(-2j * np.pi * sum(a * b for a, b in zip(k, om)))
            err = max(err, abs(h[r % M] * g - 1))
    print("I  Lemma 7.2: largest ||f||_4/(K_d||f||) = %.3f;  coefficient identity: max error %.1e"
          % (worst, err))


def part_K():
    """mu{|f|<=eps} <= (mu x P){|F_x(theta)|<=2 eps} + error term, the first step in Prop. 5.2."""
    M = 1 << 22
    for N, J, rho in (((1, 1000, 1000000), 0, 1000), ((1, 200, 40000, 8000000), 0, 200),
                      ((3, 4, 7, 7000, 7000000), 3, 1000)):
        n = len(N)
        vec = [k for k in itertools.product((-1, 0, 1), repeat=n) if sum(map(abs, k)) <= 2]
        fr = [sum(a * b for a, b in zip(k, N)) for k in vec]
        first = {}
        for k, r in zip(vec, fr):                        # one digit vector for every frequency
            first.setdefault(r, k)
        fr, vec = list(first), list(first.values())
        c = rng.normal(size=len(vec)) + 1j * rng.normal(size=len(vec))
        c /= np.linalg.norm(c)
        v = dist_fun(fr, c, M)
        T = 400000
        x = rng.random(T)
        th = rng.random((T, n))
        F = np.zeros(T, complex)
        for k, r, a in zip(vec, fr, c):
            F += a * np.exp(2j * np.pi * (r * x + sum(k[j] * th[:, j] for j in range(J, n))))
        G = np.abs(F)
        row = []
        for e in (0.5, 0.3, 0.1):
            lhs = np.mean(v <= e)
            rhs = np.mean(G <= 2 * e) + (math.pi * 2 / ((rho - 1) * e))**2
            assert lhs <= rhs
            row.append("eps=%.1f: %.4f <= %.4f" % (e, lhs, rhs))
        print("K  Prop. 5.2, N=%s, J=%d, rho=%d: " % (N, J, rho) + "; ".join(row))


def part_L():
    M = 1 << 22
    N = [10**j for j in range(1, 7)]
    out = []
    for d, D in ((1, 1), (2, 1), (2, 2), (1, 4)):
        vec = [k for k in itertools.product(range(-D, D + 1), repeat=6) if sum(x != 0 for x in k) <= d]
        fr = [sum(a * b for a, b in zip(k, N)) for k in vec]
        w = {e: 0.0 for e in (0.1, 0.01)}
        for _ in range(4):
            c = rng.normal(size=len(vec)) + 1j * rng.normal(size=len(vec))
            c = c * (rng.random(len(vec)) < 0.3)
            c /= np.linalg.norm(c)
            v = dist_fun(fr, c, M)
            for e in w:
                w[e] = max(w[e], float(np.mean(v <= e)))
        out.append("(d,D)=(%d,%d): %.4f, %.5f" % (d, D, w[0.1], w[0.01]))
    print("L  N_j=10^j, largest mu{|f|<=0.1}, mu{|f|<=0.01} in 4 random samples: " + "; ".join(out))


if __name__ == "__main__":
    part_F()
    part_G()
    part_H()
    part_I()
    part_K()
    part_L()
