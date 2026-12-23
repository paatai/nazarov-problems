# Curated by Paata Ivanisvili
# Independent checks (evidence only) for Sections 4 and 5 of constructor_A.md: Lemma 5, the exact coupling of 5.3, the error bound (5.2),
# unique representations in the glued set, Lemma 6, and the distribution of glued functions.
import itertools, math
from fractions import Fraction
import numpy as np

rng = np.random.default_rng(1271)


def field(n, l):
    """Multiplication in F_{n^l} (coordinate vectors), irreducible polynomial found by exhaustive search for proper divisors."""
    def polymod(a, m):
        a = list(a)
        while len(a) >= len(m):
            c = a[-1]
            if c:
                for i in range(len(m)):
                    a[len(a) - len(m) + i] = (a[len(a) - len(m) + i] - c * m[i]) % n
            a.pop()
        return a
    for co in itertools.product(range(n), repeat=l):
        m = list(co) + [1]
        if all(any(polymod(m, list(d) + [1])) for e in range(1, l // 2 + 1) for d in itertools.product(range(n), repeat=e)):
            break

    def mul(a, b):
        p = [0] * (2 * l - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                p[i + j] = (p[i + j] + x * y) % n
        q = polymod(p, m)
        return tuple(q + [0] * (l - len(q)))
    return mul


def graph(n, l):
    mul = field(n, l)
    return [x + mul(x, x) for x in itertools.product(range(n), repeat=l)]


def lemma5():
    print("Lemma 5: S = graph of x -> x^2; B_2 in Z^r; greedy maximal subset F with distance >= kappa r; |F| against n^{r/2}(2 n^kappa)^{-r}")
    for n, l in ((3, 1), (3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2), (7, 3), (11, 2)):
        S, r = graph(n, l), 2 * l
        assert len(set(S)) == n ** l
        seen = set()
        for i in range(len(S)):
            for j in range(i, len(S)):
                s = tuple(a + b for a, b in zip(S[i], S[j]))
                assert s not in seen
                seen.add(s)
        A = np.array(S)
        row = []
        for kap in (0.2, 0.25, 0.4, 0.6):
            F = []
            for u in A:
                if not F or (np.count_nonzero(np.array(F) != u, axis=1) >= kap * r - 1e-12).all():
                    F.append(u)
            F = np.array(F)
            low = n ** (r / 2) * (2 * n ** kap) ** (-r)
            ball = sum(math.comb(r, i) * (n - 1) ** i for i in range(r + 1) if i < kap * r - 1e-12)
            assert len(F) >= low and len(F) * ball >= len(S) and ball <= 2 ** r * n ** (kap * r) + 1e-9
            row.append("%d" % len(F))
        print("  n=%2d r=%d |S|=%4d  B_2 ok   |F| for kappa=0.2, 0.25, 0.4, 0.6: %s" % (n, r, len(S), ", ".join(row)))


def coupling_fourier():
    """E[e^{i a xhat} prod zhat_l^{h_l}] = 1[a + sum h_l Q_l = 0] * phi(a/Q_L) * prod phi(h_l/q_l), phi(t) = (e^{2 pi i t}-1)/(2 pi i t); phi vanishes at
    nonzero integers. Exact test that the product is 0 unless a = 0 and h = 0 (this is equivalent to uniformity and joint independence)."""
    cnt = 0
    for q in ([4, 6], [6, 4, 3], [5, 5, 5], [2, 9, 4]):
        for L0 in (1, 2, 6):
            Q = [L0]
            for x in q:
                Q.append(Q[-1] * x)
            K = len(q)                                                        # variables z_0..z_K; q_K = 7 for the last one
            qq = q + [7]
            rng_h = [range(-2 * qq[l], 2 * qq[l] + 1) if l < K else range(-15, 16) for l in range(K + 1)]
            for h in itertools.product(*rng_h[1:]):
                rest = sum(x * y for x, y in zip(h, Q[1:]))
                # a + h_0 Q_0 = -rest: all solutions with |h_0| <= 2 q_0
                for h0 in rng_h[0]:
                    a = -rest - h0 * Q[0]
                    hh = (h0,) + h
                    if a == 0 and not any(hh):
                        continue
                    vanish = (a != 0 and a % Q[0] == 0 and L0 >= 1) or any(x != 0 and x % y == 0 for x, y in zip(hh, qq))
                    assert vanish, (q, L0, a, hh)
                    cnt += 1
    print("Coupling: %d nontrivial characters with a+sum h_l Q_l = 0 checked, every expectation is exactly 0" % cnt)


def make_sets():
    n = 3
    return n, [graph(3, 1), graph(3, 2)]


def glued(n, sets, growth):
    """Mixed radix base with ratios q_l (list), blocks: one marker digit, then the digits of h."""
    pos, blocks = 0, []
    for E in sets:
        blocks.append((pos, len(E[0])))
        pos += 1 + len(E[0])
    q = [growth] * pos
    Q = [1]
    for x in q:
        Q.append(Q[-1] * x)
    lam = [[Q[p] + sum(h[i] * Q[p + 1 + i] for i in range(r)) for h in E] for (p, r), E in zip(blocks, sets)]
    return q, Q, blocks, lam


def b2_glued():
    n, sets = make_sets()
    for g in (6, 7, 10):
        q, Q, blocks, lam = glued(n, sets, g)
        L = sorted(sum(lam, []))
        seen = {}
        for i in range(len(L)):
            for j in range(i, len(L)):
                assert L[i] + L[j] not in seen
                seen[L[i] + L[j]] = 1
        diffs = [a - b for a in L for b in L if a != b]
        assert len(diffs) == len(set(diffs))
        print("Glued set, all ratios q_l = %d (>= 2n = 6): %d elements, unique sums, R = 1" % (g, len(L)))
    q, Q, blocks, lam = glued(n, sets, 4)
    L = sorted(sum(lam, []))
    s = [L[i] + L[j] for i in range(len(L)) for j in range(i, len(L))]
    print("  (for comparison, q_l = 4 < 2n-1: %d coinciding sums)" % (len(s) - len(set(s))))


def distribution():
    """x/(2 pi) = sum K_l/Q_{l+1} with independent digits; e^{i Q_l x} = exp(2 pi i t_l), t_l = (K_l+t_{l+1})/q_l. The variable t_{l+1} is replaced
    by an independent uniform U_l. Compare f(x) with the independent model, for several ratios q; also the sure error bound."""
    n, sets = make_sets()
    N = 400000
    for g in (6, 30, 1000, 10 ** 6):
        q, Q, blocks, lam = glued(n, sets, g)
        T = len(q)
        K = [rng.integers(0, g, N) for _ in range(T)]
        t = [None] * (T + 1)
        t[T] = rng.uniform(size=N)
        for l in range(T - 1, -1, -1):
            t[l] = (K[l] + t[l + 1]) / g
        that = [(K[l] + rng.uniform(size=N)) / g for l in range(T)]
        cs = []
        for w, E in zip((0.02, 1.0), sets):
            c = rng.normal(size=len(E)) + 1j * rng.normal(size=len(E))
            cs.append(w * c / np.linalg.norm(c))
        nn = math.sqrt(sum(np.linalg.norm(c) ** 2 for c in cs))
        cs = [c / nn for c in cs]

        def ev(tt):
            out = np.zeros(N, complex)
            for (p, r), E, c in zip(blocks, sets, cs):
                for h, x in zip(E, c):
                    ph = tt[p] + sum(h[i] * tt[p + 1 + i] for i in range(r))
                    out += x * np.exp(2j * math.pi * ph)
            return out
        f, fh = ev(t), ev(that)
        bound = sum(np.abs(c).sum() * n * (1 + r) * 2 * math.pi / g for (p, r), c in zip(blocks, cs))
        err = np.abs(f - fh).max()
        assert err <= bound
        row = ["%.4f/%.4f" % ((np.abs(f) <= math.exp(-u)).mean(), (np.abs(fh) <= math.exp(-u)).mean()) for u in (0.5, 1, 2, 3, 4)]
        print("Glued f against the independent model, q_l = %7d: max error %.2e <= %.2e; P(|f|<=e^-u), u=0.5,1,2,3,4: %s" % (g, err, bound, "  ".join(row)))


def lemma6():
    print("Lemma 6: sup over omega (grid) of P(|omega+sum b_i w_i|<=eps)/(eps/G)^{1/2}")
    N = 400000
    for name, b in (("one term", [1.0]), ("two equal", [1, 1]), ("1 and 0.03", [1, 0.03]), ("ten equal", [1] * 10), ("geometric", [2.0 ** -i for i in range(12)]),
                    ("200 equal", [1] * 200)):
        b = np.array(b, float)
        b /= np.linalg.norm(b)
        X = np.zeros(N, complex)
        for x in b:
            X += x * np.exp(1j * rng.uniform(0, 2 * math.pi, N))
        best = 0
        for eps in (1, 0.3, 0.1, 0.03, 0.01):
            for om in np.linspace(0, 1.7, 69):
                best = max(best, (np.abs(X - om) <= eps).mean() / math.sqrt(eps))
        print("  %-12s %.3f" % (name, best))


if __name__ == "__main__":
    lemma5()
    coupling_fourier()
    b2_glued()
    distribution()
    lemma6()
