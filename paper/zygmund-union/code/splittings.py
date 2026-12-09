"""Proposition 10.3(a): splittings of {0,...,l-1} into a Sidon set (R <= 1) and a set with R <= 2.

R(S) = max_{r != 0} #{(x, y) in S x S : x - y = r}  (ordered pairs, as in (1.1) of the paper).
Two independent implementations:
  (1) brute force over all 2^l subsets S1 (Sidon part), complement S2;
  (2) depth-first assignment of 0, 1, ..., l-1 to part 1 or 2 with incremental
      difference counters and pruning.
Both must give the same number of splittings for every l.
Usage: python3 splittings.py > splittings.txt   (about 1 s)
"""
from itertools import combinations
from collections import Counter


def R(S):
    c = Counter(y - x for x, y in combinations(sorted(S), 2))  # r > 0: pairs (y, x) with y - x = r
    return max(c.values(), default=0)  # N(-r) = N(r)


def splits_bruteforce(l):
    out = []
    for mask in range(1 << l):
        S1 = [j for j in range(l) if mask >> j & 1]
        S2 = [j for j in range(l) if not mask >> j & 1]
        if R(S1) <= 1 and R(S2) <= 2:
            out.append((tuple(S1), tuple(S2)))
    return out


def splits_dfs(l):
    out = []
    parts = ([], [])
    cnt = ({}, {})
    bound = (1, 2)

    def rec(j):
        if j == l:
            out.append((tuple(parts[0]), tuple(parts[1])))
            return
        for p in (0, 1):
            ok = True
            added = []
            for y in parts[p]:
                r = j - y
                cnt[p][r] = cnt[p].get(r, 0) + 1
                added.append(r)
                if cnt[p][r] > bound[p]:
                    ok = False
            if ok:
                parts[p].append(j)
                rec(j + 1)
                parts[p].pop()
            for r in added:
                cnt[p][r] -= 1

    rec(0)
    return out


if __name__ == "__main__":
    for l in range(1, 13):
        a = sorted(splits_bruteforce(l))
        b = sorted(splits_dfs(l))
        assert a == b, l
        print(f"l={l:2d}: number of splittings = {len(a)}")
    print()
    sp9 = splits_bruteforce(9)
    print("all splittings of {0..8} (Sidon part, R<=2 part):")
    for S1, S2 in sp9:
        print("  S1 =", S1, " R(S1) =", R(S1), "  S2 =", S2, " R(S2) =", R(S2))
    assert len(splits_bruteforce(10)) == 0 and len(splits_dfs(10)) == 0
    print("\n{0..9} has no splitting (both implementations).")
