# Curated by Paata Ivanisvili
# Hostile audit A, direct test of (1.1), (1.2) and Corollary 4 of constructor_A.md.  Independent of code_A.
# (1) for random Lambda (Im lambda of both signs), J = [c,d] in I = [0,1] and EVERY t0 of a grid of I:
#     |J| K_{Lambda,J}(t0,t0) <= e^{2B} sum_{k<n}(2k+1)P_k(2r-1)^2   (K = sup over all p of |p(t0)|^2/int_J|p|^2)
# (2) real frequencies, I = J: |J| K(t0,t0) <= n^2 at every point, and the largest values
# (3) sup norms: random p and Chebyshev-like p (frequencies k*eps): sup_I|p| / sup_J|p| against (49/60)^{1/2}(4r)^{n-1} e^{B|I|} and n rho^{n-1}
# (4) Corollary 4(c) for a = 0.01 ... 50: extremal polynomial T_{n-1}(1+2a) <= n e^{2(n-1) arsinh sqrt a} <= n e^{2(n-1) sqrt a}
# usage: t7_theorem3.py trials seed
import sys, random, cmath
from math import sqrt, asinh, exp, cosh, acosh
from flint import acb, arb, acb_mat, ctx, fmpq
import numpy as np
ctx.dps = 80
J = acb(0, 1)


def rat(x, d=2**20): return fmpq(int(round(x * d)), d)


def S(n, R):
    P = [arb(1), R]
    for k in range(1, n): P.append(((2 * k + 1) * R * P[k] - k * P[k - 1]) / (k + 1))
    return sum(((2 * k + 1) * P[k]**2 for k in range(n)), arb(0))


def gram(lam, c, d):
    n = len(lam); G = acb_mat(n, n); c = arb(c); d = arb(d)
    for i in range(n):
        for j in range(n):
            z = J * (lam[j] - lam[i].conjugate())
            G[i, j] = acb(d - c) if (z.real == 0 and z.imag == 0) else ((z * d).exp() - (z * c).exp()) / z
    return G.inv()


def Kval(Gi, lam, t):
    v = [(J * l * arb(t)).exp() for l in lam]; n = len(lam)
    return sum((v[i] * Gi[i, j] * v[j].conjugate() for i in range(n) for j in range(n)), acb(0)).real


if __name__ == '__main__':
    tr = int(sys.argv[1]); rng = random.Random(int(sys.argv[2]))
    worst = {}
    for t in range(tr):
        n = rng.randint(2, 6); c, d = sorted(rng.sample(range(0, 41), 2)); c = fmpq(c, 40); d = fmpq(d, 40)
        if rng.random() < 0.15: c, d = fmpq(0), fmpq(1)
        typ = rng.choice(['real', 'complex']); sc = rng.choice([0.2, 1, 5, 20])
        re = rng.sample(range(-5000, 5001), n)
        lam = [acb(arb(rat(x / 5000 * sc)), arb(rat(rng.uniform(-1, 1) * rng.choice([0.1, 1]) * min(sc, 5))) if typ == 'complex' else arb(0)) for x in re]
        B = max(float(abs(l.imag).mid()) for l in lam); r = 1 / arb(d - c)
        rhs = S(n, 2 * r - 1) * (2 * arb(rat(B + 1e-5))).exp()
        Gi = gram(lam, c, d); m = None
        for i in range(0, 41):
            q = Kval(Gi, lam, fmpq(i, 40)) * arb(d - c) / rhs
            if m is None or float(q.mid()) > float(m.mid()): m = q
        key = (typ, 'I=J' if (c == 0 and d == 1) else 'J<I')
        if key not in worst or float(m.mid()) > float(worst[key].mid()): worst[key] = m
    print('(1),(2) max over Lambda, J, t0 of |J|K(t0,t0)/(e^{2B|I|} S_n(2r-1)):', {k: round(float(v.mid()), 6) for k, v in sorted(worst.items())}, 'all < 1:', all(v < 1 for v in worst.values()))
    # (3)
    mx = [0, 0]; x = np.linspace(0, 1, 2001)
    for t in range(tr):
        n = rng.randint(2, 7); L = rng.choice([0.02, 0.05, 0.1, 0.3, 0.7]); s = rng.random() * (1 - L); kind = rng.random()
        if kind < 0.5:       # Chebyshev polynomial of (e^{i eps t}-1)/(i eps), J at the right end
            s = 1 - L; eps = rng.choice([1e-3, 0.05, 0.5]) * rng.random()
            w = (np.exp(1j * eps * x) - 1) / (1j * eps); a = (np.exp(1j * eps * s) - 1) / (1j * eps); b = (np.exp(1j * eps) - 1) / (1j * eps)
            u = (2 * w - a - b) / (b - a); p = np.polynomial.chebyshev.chebval(u, [0] * (n - 1) + [1]); B = 0
        else:
            lam = np.array([rng.uniform(-1, 1) for _ in range(n)]) * rng.choice([1, 5, 30]) + 1j * np.array([rng.uniform(-1, 1) for _ in range(n)]) * rng.choice([0, 0, 1])
            B = np.max(np.abs(lam.imag)); A = np.exp(1j * np.outer(x, lam)); ins = (x >= s) & (x <= s + L)
            i0 = 0 if s > 0.5 * (1 - L) else -1
            G = A[ins].conj().T @ A[ins] / ins.sum() + 1e-13 * np.eye(n); cf = np.linalg.solve(G, A[i0].conj()); p = A @ cf
        ins = (x >= s - 1e-12) & (x <= s + L + 1e-12); q = np.max(np.abs(p)) / np.max(np.abs(p[ins])); r = 1 / L; rho = 2 * r - 1 + 2 * sqrt(r * r - r)
        mx[0] = max(mx[0], q / (sqrt(49 / 60) * (4 * r)**(n - 1) * exp(B)))
        if B == 0: mx[1] = max(mx[1], q / (n * rho**(n - 1)))
    print('(3) max of sup_I|p|/sup_J|p| relative to (1.2): %.4f, relative to Corollary 4(b): %.4f (both must be <= 1)' % tuple(mx))
    ok = all(cosh((n - 1) * acosh(1 + 2 * a)) <= n * exp(2 * (n - 1) * asinh(sqrt(a))) <= n * exp(2 * (n - 1) * sqrt(a)) * (1 + 1e-12) for n in range(1, 12) for a in (0.0001, 0.01, 0.3, 1, 2, 7, 50))
    print('(4) Corollary 4(c), chain of inequalities for a = 1e-4 ... 50, n <= 11:', ok)
