"""Lemma 1 (arithmetic lemma): brute-force checks.  Evidence only, not part of the proof.

Block:  Lambda(p) = { L a + h + sum_{j=2}^s [a^j]_p Q^(s-j) : |a| <= (p-1)/2 },
        Q = 8 s p,  L = s Q^(s-1),  h = Q^(s-1)/4.
Claim:  if A in [-D, D] is a B_s-set and p > max(s, 2D) is prime, then A u Lambda(p) is a B_s-set.
"""
import itertools
import random


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def next_prime(n):
    n += 1
    while not is_prime(n):
        n += 1
    return n


def block(p, s):
    Q = 8 * s * p
    L = s * Q ** (s - 1)
    h = Q ** (s - 1) // 4
    assert 4 * h == Q ** (s - 1)
    lam = []
    for a in range(-(p - 1) // 2, (p - 1) // 2 + 1):
        rho = sum(pow(a % p, j, p) * Q ** (s - j) for j in range(2, s + 1))
        assert 0 <= rho * 8 * s <= Q ** (s - 1)
        x = L * a + h + rho
        assert L * a <= x < L * a + L          # (2.1)
        assert 2 * abs(x) <= L * p             # |lambda_a| <= N = Lp/2
        lam.append(x)
    assert len(lam) == p == len(set(lam))
    return lam


def is_Bs(S, s):
    S = sorted(set(S))
    seen = set()
    for t in itertools.combinations_with_replacement(S, s):
        v = sum(t)
        if v in seen:
            return False
        seen.add(v)
    return True


def random_Bs_in(D, s, rng):
    """greedy B_s-set in [-D, D], random order"""
    cand = list(range(-D, D + 1))
    rng.shuffle(cand)
    A = []
    for x in cand[: 6 * D]:
        if is_Bs(A + [x], s):
            A.append(x)
        if len(A) >= 7:
            break
    return A


def main():
    rng = random.Random(1)
    # two genuine consecutive blocks for s = 2 (condition p_2 > 2 D_1)
    for p1 in (5, 7):
        L1 = block(p1, 2)
        D = max(map(abs, L1))
        p2 = next_prime(2 * D)
        S = L1 + block(p2, 2)
        print(f"s=2  p1={p1} D1={D} p2={p2}  |union|={len(S)}  B_2: {is_Bs(S, 2)}")
    # random old sets A
    for s, primes_upto, trials in ((2, 60, 200), (3, 60, 60), (4, 30, 12)):
        ok = 0
        for _ in range(trials):
            D = rng.randint(1, max(2, (primes_upto // 2) - 2))
            A = random_Bs_in(D, s, rng)
            p = next_prime(max(s, 2 * D))
            good = is_Bs(A + block(p, s), s) and not set(A) & set(block(p, s))
            ok += good
            if not good:
                print("FAIL", s, D, p, A)
        print(f"s={s}: {ok}/{trials} random (A, p) with p = least prime > max(s, 2D): union is B_{s}")
    # the role of the shift h: without it (h = 0) the lemma fails
    bad = 0
    tot = 0
    for p in (11, 13, 17, 19, 23, 29, 31, 37, 41):
        B = [x - (16 * p) // 4 for x in block(p, 2)]
        for al in range(1, 6):
            tot += 1
            bad += not is_Bs(sorted(set(B + [0, al])), 2)
    print(f"s=2 without the shift h: union with {{0, alpha}} is NOT B_2 in {bad}/{tot} cases")


if __name__ == "__main__":
    main()
