# Exact tests (integer/rational arithmetic) of the combinatorial part of Section 3 and of Section 6.  Evidence only; the proofs were checked by hand.
# (A) Lemma 3.2, "At most one word contains many places": for random weights mu on increasing vectors a and random g, the identity/inequality chain
#     D_A(z+,z-) = sum of steps,  and after replacing the signs c' != c by +:  sigma_c E_c.  Here the induction hypothesis is replaced by its exact content:
#     we choose g that does not see the sign of a word W_j when fewer than 2^j letters lie in it (then eps_j = 0) and test  D_A(z+,z-) = sum sigma_c E_c.
# (B) the motion (3.13) on random configurations;  (C) (4.3): Moebius decomposition;  (D) (6.1): rho_{m+1} = n iff length = m and xi_n = 1, and the 2^k leaves.
import itertools, random
from fractions import Fraction as Fr
random.seed(7)

def words(b, K, sigma):
    P, M = [0], [1]; S = [1]
    for _ in range(b):
        L, s = len(sigma), len(P)
        def mk(t):
            mid = []
            for c in sigma: mid += P if c == 0 else (P if c * t > 0 else M)
            return P * (K * s) + mid + P * (K * s)
        P, M = mk(1), mk(-1); S.append(len(P))
    return P, M, S

# --- (0) lengths and (2.7)
for b, K, sg in ((1, 3, (1, -1)), (2, 2, (1, -1)), (2, 3, (1, -1, 0)), (3, 1, (1,)) ):
    P, M, S = words(b, K, sg)
    for j in range(b): assert S[j + 1] == (2 * K * S[j] + len(sg)) * S[j]
    if len(sg) <= K: assert S[b] <= (3 * K) ** (2 ** b - 1)
    assert P != M

# --- (A) exact bilinear test of the reduction for j -> j+1, j = 1 (so 2^j = 2, 2^{j+1} = 4), statistics with k <= 3 letters.
# E f(Y(x)) = sum mu(a) g(x_{a_1},...).  We take mu(a) with a product structure as in (2.1) and arbitrary g; instead of assuming eps_1 = 0 we verify
#     | D_A(z+,z-) - sum sigma_c E_c | <= L(2L-1) * eps,   eps = the largest one-sign effect with < 2^j letters in the changed word (computed exactly).
def nu(m, d, q):                                             # negative binomial, exact
    from math import comb
    return Fr(0) if d < m else comb(d - 1, m - 1) * (1 - q) ** m * q ** (d - m)

def testA(K, sigma, s, q, trials):
    P1, M1, S = words(1, K, sigma); S1 = S[1]; L = len(sigma); n = (2 * K * S1 + L) * S1
    k = len(s); B = [range((K * S1 + c) * S1, (K * S1 + c + 1) * S1) for c in range(L)]
    def text(theta):
        z = P1 * (2 * K * S1 + L)
        for c in range(L):
            if theta[c] < 0: z[B[c][0]:B[c][-1] + 1] = M1
        return z
    inB = [-1] * n
    for c in range(L):
        for a in B[c]: inB[a] = c
    vec = [a for a in itertools.combinations(range(n), k)]
    s0 = (0,) + s
    mu = {}
    for a in vec:
        w = Fr(1); prev = -1
        for i in range(k):
            w *= nu(s0[i + 1] - s0[i], a[i] - prev, q); prev = a[i]
            if w == 0: break
        if w: mu[a] = w
    worst = Fr(0)
    for _ in range(trials):
        g = {}
        def G(lets):
            if lets not in g: g[lets] = Fr(random.randint(-6, 6), 6)
            return g[lets]
        val = lambda z, a: G(tuple(z[i] for i in a))
        cnt = {a: [sum(inB[i] == c for i in a) for c in range(L)] for a in mu}
        zp, zm = text([1 if c >= 0 else -1 for c in sigma]), text([1 if c == 0 else -c for c in sigma])
        D = sum(w * (val(zp, a) - val(zm, a)) for a, w in mu.items())
        zs = text([1] * L); E = []
        for c in range(L):
            zc = text([-1 if d == c else 1 for d in range(L)])
            E.append(sum(w * (val(zs, a) - val(zc, a)) for a, w in mu.items() if cnt[a][c] >= 2))
        main = sum(sg * e for sg, e in zip(sigma, E))
        # eps: largest effect of one sign on {a: fewer than 2 letters in the changed word}, over all other signs and over the sets {all a}, {count_d >= 2}
        eps = Fr(0)
        for theta in itertools.product((1, -1), repeat=L):
            for c in range(L):
                if theta[c] < 0: continue
                t2 = list(theta); t2[c] = -1; z1, z2 = text(theta), text(t2)
                for cond in range(L + 1):
                    e = abs(sum(w * (val(z1, a) - val(z2, a)) for a, w in mu.items() if cnt[a][c] < 2 and (cond == L or cnt[a][cond] >= 2)))
                    eps = max(eps, e)
        assert abs(D - main) <= L * (2 * L - 1) * eps, (D, main, eps)
        if eps: worst = max(worst, abs(D - main) / (L * (2 * L - 1) * eps))
    return n, len(mu), float(worst)
print('(A) reduction to one word, exact: (length, vectors, worst quotient <= 1):', testA(1, (1, -1), (1, 3), Fr(1, 2), 6), testA(1, (1, -1), (2, 3, 6), Fr(1, 3), 2), testA(1, (1, 0, -1), (1, 2), Fr(2, 5), 4))

# --- (B) the motion, random configurations for j = 0, 1, 2
def testB(b, K, sigma, k, p, N):
    P, M, S = words(b, K, sigma); L = len(sigma); done = 0; vac = 0
    j = b - 1; Sj = S[j]; Wm = words(j, K, sigma)[1]; Wp = words(j, K, sigma)[0]
    off = random.randint(0, 3 * Sj); U0 = off; U1 = off + S[b]
    outside = {}
    def out(a): return outside.setdefault(a, random.randint(0, 2))
    def zstar(a): return Wp[(a - U0) % Sj] if U0 <= a < U1 else out(a)
    Bs = lambda c: U0 + (K * Sj + c) * Sj
    def zc(c, a): return Wm[a - Bs(c)] if Bs(c) <= a < Bs(c) + Sj else zstar(a)
    m0 = p * K * Sj ** 2 / (10 * k)
    assert p * K >= 10 * k * L
    for _ in range(N):
        c = random.randrange(L); a0 = Bs(c) + random.randrange(Sj)
        i0 = random.randint(1, k); a = [None] * (k + 1); a[i0] = a0
        ok = True
        for i in range(i0 + 1, k + 1): a[i] = a[i - 1] + random.choice((1, random.randint(1, max(1, Sj)), random.randint(1, max(1, int(3 * m0)))))
        for i in range(i0 - 1, 0, -1): a[i] = a[i + 1] - random.choice((1, random.randint(1, max(1, Sj)), random.randint(1, max(1, int(3 * m0)))))
        if a[1] < 0: continue
        a[0] = -1; s = [0] * (k + 1)
        for i in range(1, k + 1): s[i] = s[i - 1] + random.randint(1, a[i] - a[i - 1])   # any places with mu(a) > 0
        I = {i for i in range(1, k + 1) if Bs(c) <= a[i] < Bs(c) + Sj}
        i1 = min(I); lo = hi = i1
        while lo > 0 and s[lo] - s[lo - 1] < m0: lo -= 1
        while hi < k and s[hi + 1] - s[hi] < m0: hi += 1
        assert I <= set(range(lo, hi + 1))
        if a[hi] - a[lo] > K * Sj ** 2 / 2: vac += 1; continue
        assert lo >= 1
        c2 = random.randrange(L); b2 = [x + (c2 - c) * Sj if lo <= i <= hi else x for i, x in enumerate(a)]
        if any(b2[i] - b2[i - 1] < s[i] - s[i - 1] for i in range(1, k + 1)): vac += 1; continue        # mu(a') = 0
        assert {i for i in range(1, k + 1) if Bs(c2) <= b2[i] < Bs(c2) + Sj} == I
        assert {i for i in range(1, k + 1) if U0 <= b2[i] < U1} == {i for i in range(1, k + 1) if U0 <= a[i] < U1}
        assert all(zstar(a[i]) == zstar(b2[i]) and zc(c, a[i]) == zc(c2, b2[i]) for i in range(1, k + 1))
        done += 1
    return done, vac
print('(B) motion (configurations tested, exceptional or of measure 0):', testB(1, 70, (1, -1), 3, .9, 20000), testB(2, 70, (1, 0, -1), 2, .95, 6000), testB(2, 100, (1, -1, 0), 3, .99, 6000))

# --- (C) Moebius decomposition (4.3) for n = 4, k = 2, letters {0,1,2}
n, k = 4, 2; allY = list(itertools.product(range(3), repeat=n))
parts = [(R, {}) for R in itertools.combinations(range(n), k)]
f = {Y: Fr(0) for Y in allY}
for R, h in parts:
    for Y in allY: f[Y] += h.setdefault(tuple(Y[i] for i in R), Fr(random.randint(-5, 5), 30))
sup = max(abs(v) for v in f.values())
def fR(R, Y):
    t = Fr(0)
    for h in range(len(R) + 1):
        for Rp in itertools.combinations(R, h): t += (-1) ** (len(R) - h) * f[tuple(Y[i] if i in Rp else 0 for i in range(n))]
    return t
for Y in random.sample(allY, 40):
    v = [(R, fR(R, Y)) for h in range(n + 1) for R in itertools.combinations(range(n), h)]
    assert sum(x for _, x in v) == f[Y] and all(x == 0 for R, x in v if len(R) > k) and all(abs(x) <= 2 ** len(R) * sup for R, x in v)
print('(C) f = sum f_R, f_R = 0 for |R| > k, |f_R| <= 2^|R|: ok')

# --- (D) Section 6: p E(1_{len=m} g(Y_s)) = E(1_{rho_{m+1}=n} g), exact for n = 7
q = Fr(2, 5); p = 1 - q; n = 7; x = [1, 0, 0, 1, 1, 0, 1]
for m in range(n + 1):
    for s in itertools.combinations(range(1, m + 1), min(2, m)):
        g = lambda t: Fr(sum((3 * i + 1) * v for i, v in enumerate(t)), 7)
        lhs = rhs = Fr(0)
        for xi in itertools.product((0, 1), repeat=n + 1):
            w = Fr(1)
            for e in xi: w *= p if e else q
            rho = [i for i in range(n + 1) if xi[i]]; ell = sum(xi[:n])
            if ell == m: lhs += w * g([x[rho[i - 1]] for i in s])
            if len(rho) >= m + 1 and rho[m] == n: rhs += w * g([x[rho[i - 1]] for i in s])
        assert p * lhs == rhs
print('(D) identity (6.1) for all m and all pairs of places, n = 7: ok')
