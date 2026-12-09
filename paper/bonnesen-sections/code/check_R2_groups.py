#!/usr/bin/env python3
"""Sanity check of the group-theoretic step in R2.

A finite subgroup G of O(3) with G not in SO(3) and -I not in G has the form
    G = G+  u  { -h : h in H \\ G+ },   G+ = G cap SO(3),  [H : G+] = 2,  H finite in SO(3).
For every finite rotation group H in {C_n, D_n (n <= 12), T, O, I} we enumerate all index-2 subgroups G+,
build G, and test whether G contains a plane reflection (det -1, trace +1) or -I.  Expected: the only
reflection-free, -I-free mixed groups come from (H, G+) = (C_{2n}, C_n) with n even, i.e. G = S_{2n} = S_{4m}.
Run:  nice -n 10 python3 check_R2_groups.py
"""
import itertools
import numpy as np


def key(M):
    return tuple(np.round(M, 6).ravel() + 0.0)


def rot(axis, ang):
    a = np.asarray(axis, float)
    a /= np.linalg.norm(a)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K


def closure(gens):
    elems = {key(np.eye(3)): np.eye(3)}
    frontier = [np.eye(3)]
    while frontier:
        new = []
        for A in frontier:
            for g in gens:
                B = A @ g
                k = key(B)
                if k not in elems:
                    elems[k] = B
                    new.append(B)
        frontier = new
    return elems


def C(n):
    return closure([rot([0, 0, 1], 2 * np.pi / n)])


def D(n):
    return closure([rot([0, 0, 1], 2 * np.pi / n), rot([1, 0, 0], np.pi)])


T = closure([rot([0, 0, 1], np.pi), rot([1, 1, 1], 2 * np.pi / 3)])
O = closure([rot([0, 0, 1], np.pi / 2), rot([1, 1, 1], 2 * np.pi / 3)])
phi = (1 + 5 ** 0.5) / 2
I = closure([rot([0, 0, 1], np.pi), rot([1, 1, 1], 2 * np.pi / 3), rot([0, 1, phi], 2 * np.pi / 5)])


def index2_subgroups(H):
    S = closure([A @ A for A in H.values()])
    r = int(round(np.log2(len(H) / len(S))))
    if r == 0:
        return []
    if r == 1:
        return [S]
    subs, seen = [], set()
    for k, x in H.items():
        if k in S:
            continue
        G = closure(list(S.values()) + [x])
        if len(G) * 2 == len(H):
            fk = frozenset(G)
            if fk not in seen:
                seen.add(fk)
                subs.append(G)
    return subs


def classify(G):
    refl = any(abs(np.linalg.det(M) + 1) < 1e-6 and abs(np.trace(M) - 1) < 1e-6 for M in G.values())
    minusI = key(-np.eye(3)) in G
    return refl, minusI


def main():
    groups = [(f"C{n}", C(n)) for n in range(1, 25)] + [(f"D{n}", D(n)) for n in range(1, 13)]
    groups += [("T", T), ("O", O), ("I", I)]
    print("orders:", {nm: len(G) for nm, G in groups if nm in ("T", "O", "I")})
    free = []
    for nm, H in groups:
        for Gp in index2_subgroups(H):
            G = dict(Gp)
            for k, h in H.items():
                if k not in Gp:
                    G[key(-h)] = -h
            refl, mI = classify(G)
            if not refl and not mI:
                free.append((nm, len(Gp), len(G)))
    print("mixed groups with no reflection and no -I  (H, |G+|, |G|):")
    for f in free:
        print("   ", f)
    ok = all(nm.startswith("C") and int(nm[1:]) % 4 == 0 for nm, _, _ in free)
    print("all of the form (C_{2n}, C_n) with n even (G = S_{4m}):", ok)
    # centrosymmetric groups G+ x {+-I} trivially contain -I; rotoreflection S_{2n} contains -I iff n odd
    for n in range(1, 9):
        g = rot([0, 0, 1], 2 * np.pi / (2 * n)) @ np.diag([1, 1, -1])
        S = closure([g])
        print(f"S_{2*n}: order {len(S)}, reflection/minus-I = {classify(S)}")


if __name__ == "__main__":
    main()
