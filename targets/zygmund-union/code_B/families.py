"""Test-case families A u B, B = {a + i(a)}, A Sidon, R(B) <= 2, B disjoint from A (Question 9.1)."""
from collections import Counter, defaultdict
import numpy as np
from zyg import erdos_turan, R_of


class BBuilder:
    """Incremental construction of B with R(B) <= Rmax, B disjoint from A, elements distinct."""

    def __init__(self, A, Rmax=2):
        self.Aset = set(int(a) for a in A)
        self.B = {}
        self.Bset = set()
        self.cnt = Counter()
        self.Rmax = Rmax

    def ok(self, b):
        if b in self.Aset or b in self.Bset:
            return False
        new = Counter()
        for b2 in self.Bset:
            new[b - b2] += 1
            new[b2 - b] += 1
        return all(self.cnt[r] + c <= self.Rmax for r, c in new.items())

    def add(self, a, b):
        for b2 in self.Bset:
            self.cnt[b - b2] += 1
            self.cnt[b2 - b] += 1
        self.Bset.add(b)
        self.B[a] = b


def unanchored_mult(A, B):
    """rho_un(r) = #{(a, a') : a != a', b_a - a' = r} for B given as list aligned with A."""
    cnt = Counter()
    for j, b in enumerate(B):
        for l, a in enumerate(A):
            if l != j:
                cnt[int(b - a)] += 1
    return cnt


def random_displacements(A, q, rng, Rmax=2, tries=200):
    bb = BBuilder(A, Rmax)
    order = list(range(len(A)))
    rng.shuffle(order)
    for j in order:
        a = int(A[j])
        for _ in range(tries):
            d = int(rng.integers(1, q + 1))
            if bb.ok(a + d):
                bb.add(a, a + d)
                break
        else:
            for d in range(1, 50 * q + 1):
                if bb.ok(a + d):
                    bb.add(a, a + d)
                    break
            else:
                raise RuntimeError("no displacement")
    return np.array([bb.B[int(a)] for a in A], dtype=np.int64)


def adversarial_displacements(A, q, H, rng, Rmax=2):
    """Greedy: choose i(a) in [1, q] to maximize the number of unanchored pairs (a', b_a) with b_a - a' in H."""
    A = [int(a) for a in A]
    Aset = set(A)
    Hset = set(int(h) for h in H)
    # score[(a, d)] = #{a' in A, a' != a : a + d - a' in H}
    cand = []
    for a in A:
        for d in range(1, q + 1):
            s = 0
            for a2 in A:
                if a2 != a and (a + d - a2) in Hset:
                    s += 1
            if s > 0:
                cand.append((s, rng.random(), a, d))
    cand.sort(reverse=True)
    bb = BBuilder(A, Rmax)
    for s, _, a, d in cand:
        if a in bb.B:
            continue
        if bb.ok(a + d):
            bb.add(a, a + d)
    rest = [a for a in A if a not in bb.B]
    rng.shuffle(rest)
    for a in rest:
        for _ in range(500):
            d = int(rng.integers(1, q + 1))
            if bb.ok(a + d):
                bb.add(a, a + d)
                break
        else:
            for d in range(1, 50 * q + 1):
                if bb.ok(a + d):
                    bb.add(a, a + d)
                    break
            else:
                raise RuntimeError("no displacement")
    return np.array([bb.B[a] for a in A], dtype=np.int64)


def describe(A, B):
    S = np.concatenate([A, B])
    un = unanchored_mult(A, B)
    disp = B - A
    return dict(N=len(A), RA=R_of(A), RB=R_of(B), RS=R_of(S), nI=len(set(disp.tolist())),
                Kun=max(un.values()) if un else 0, qmax=int(disp.max()))


def heavy_targets(A, q, T):
    A = np.asarray(A)
    Adiff = set((A[:, None] - A[None, :]).ravel().tolist()) - {0}
    pot = Counter()
    for r0 in Adiff:
        for d in range(1, q + 1):
            pot[r0 + d] += 1
    return [r for r, _ in pot.most_common(T)]


