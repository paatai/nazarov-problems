# Curated by Paata Ivanisvili
# Independent exact checks of Lemmas 1-3 (audit of the B_2 example for Havin's question).
# Written from the statements only; does not import or reuse the constructor's script.
import random, itertools, math, sys
from fractions import Fraction as Fr

random.seed(12345)


def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\0\0"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i:: i] = bytearray(len(s[i * i:: i]))
    return [i for i in range(n + 1) if s[i]]


PR = sieve(5000)


def odd_nodes(M):
    return list(range(-(2 * M - 1), 2 * M, 2))


def lag0(F, n):
    num = den = 1
    for l in F:
        if l != n:
            num *= -l
            den *= n - l
    return Fr(num, den)


def lemma1c():
    """|l_n(0)| <= 2M for Q >= 2, integers 0 <= r_k < Q/2: random, extreme (0 / max) and greedy-adversarial choices."""
    worst = 0.0
    for M in list(range(1, 13)) + [20, 35, 60]:
        for Q in (3, 4, 5, 8, 31, 1000, 10 ** 6):
            rmax = (Q - 1) // 2
            K = odd_nodes(M)
            fams = []
            for _ in range(6):
                fams.append([Q * k + random.randint(0, rmax) for k in K])
                fams.append([Q * k + random.choice((0, rmax)) for k in K])
            for piv in {K[len(K) // 2], K[0], K[-1], K[len(K) // 2 - 1], K[3 * len(K) // 4]}:
                # adversary: pull the other nodes away from 0 and towards the pivot as far as allowed
                fams.append([Q * k + (rmax if (k < piv) else 0) for k in K])
                fams.append([Q * k + (0 if (k < piv) else rmax) for k in K])
                fams.append([Q * k + (rmax if k > 0 else 0) for k in K])
            for F in fams:
                assert len(set(F)) == 2 * M
                for k, n in zip(K, F):
                    assert Q * (abs(k) - Fr(1, 2)) < abs(n) < Q * (abs(k) + Fr(1, 2))
                S = sum(Fr(1, abs(n)) for n in F)
                assert float(S) <= (5 + math.log(M)) / Q
                for n in F:
                    v = abs(lag0(F, n))
                    assert v <= 2 * M, (M, Q, F, n, float(v))
                    worst = max(worst, float(v / (2 * M)))
    print("Lemma 1(a),(b),(c): ok on all families; max |l_n(0)|/(2M) =", round(worst, 4))


def gamma_identity():
    """The product bound of 1(c): exact rational identity against the Gamma formula, and <= 2(M+1/4)/(k+1/2)."""
    for M in range(1, 40):
        K = odd_nodes(M)
        for k in [x for x in K if x > 0]:
            pr = Fr(1)
            for l in K:
                if l != k:
                    pr *= Fr(2 * abs(l) + 1, 2 * abs(l - k) - 1)
            a, b = (2 * M - 1 - k) // 2, (2 * M - 1 + k) // 2
            assert a + b == 2 * M - 1 and a >= 0
            lg = math.log(2) + 2 * math.lgamma(M + .75) - math.log(k + .5) - math.lgamma(a + .75) - math.lgamma(b + .75)
            assert abs(math.log(pr) - lg) < 1e-8 * max(1, abs(lg)) + 1e-9
            assert pr <= Fr(2 * (4 * M + 1), 2 * (2 * k + 1)) , (M, k, float(pr))
            assert pr <= 2 * M
    print("Lemma 1(c): Gamma-function formula and the bound 2(M+1/4)/(k+1/2) <= 2M checked for M < 40, all k")


def is_B2(S):
    S = sorted(set(S))
    seen = set()
    for i in range(len(S)):
        for j in range(i):
            d = S[i] - S[j]
            if d in seen:
                return False
            seen.add(d)
    return True


def block(p, D):
    M = (p + 1) // 4
    return M, [4 * p * k + (k * k) % p + D + 1 for k in odd_nodes(M)]


def random_B2(D):
    """greedy random B_2 set inside [-D, D] containing -D or D"""
    S = [random.choice((-D, D))]
    pts = list(range(-D, D + 1))
    random.shuffle(pts)
    diffs = set()
    for x in pts:
        if x in S:
            continue
        nd = {abs(x - y) for y in S}
        if len(nd) == len(S) and not (nd & diffs):
            S.append(x)
            diffs |= nd
    return S


def lemma3():
    cnt = 0
    for D in range(6, 40):
        ps = [p for p in PR if p > 4 * D][:4] + [random.choice([p for p in PR if 4 * D < p < 700])]
        for p in ps:
            for _ in range(3):
                L = random_B2(D)
                assert is_B2(L) and max(map(abs, L)) == D
                M, F = block(p, D)
                assert len(set(F)) == 2 * M and not set(F) & set(L)
                assert all(2 * p < abs(n) <= 2 * p * p for n in F)
                assert all(0 < n - 4 * p * k < 2 * p for k, n in zip(odd_nodes(M), F))
                assert is_B2(L + F), (D, p, L)
                cnt += 1
    print("Lemma 3: union is B_2 in all", cnt, "random cases (extremal D/p included)")
    # is the shift D+1 needed?  is oddness of k needed?
    bad = 0
    for D in range(6, 30):
        for p in [q for q in PR if q > 4 * D][:6]:
            L = random_B2(D)
            M = (p + 1) // 4
            F = [4 * p * k + (k * k) % p for k in odd_nodes(M)]
            bad += not is_B2(L + F)
    print("   without the shift D+1 the property fails in", bad, "of 144 cases (so the shift matters)")


def moments():
    c = {0: 5, 1: -8, 4: 5, 6: -2}
    assert all(sum(v * t ** j for t, v in c.items()) == 0 for j in range(3))
    assert sum(v * t ** 3 for t, v in c.items()) != 0
    assert is_B2(list(c)) and sum(map(abs, c.values())) == 20
    print("f_0: zero of order exactly 3 at 0, B_2 spectrum, A-norm 20")


def Bs():
    for s, plist in ((2, (29, 31, 101)), (3, (29, 31, 61)), (4, (29, 31))):
        for p in plist:
            M = (p + 1) // 4
            b = 4 * s * p
            Q = b ** (s - 1)
            K = odd_nodes(M)
            r = {k: sum((pow(k, j, p)) * b ** (s - j) for j in range(2, s + 1)) for k in K}
            assert all(0 <= x and 4 * s * x < Q for x in r.values())
            F = [Q * k + r[k] for k in K]
            sums = set()
            n = 0
            for c in itertools.combinations_with_replacement(F, s):
                sums.add(sum(c))
                n += 1
            assert n == len(sums), (s, p)
    print("Theorem 3: r_k < Q/(4s) and the B_s property ok for s = 2, 3, 4")


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    moments()
    gamma_identity()
    lemma1c()
    lemma3()
    Bs()
    print("ALL OK")
