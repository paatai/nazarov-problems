"""Hamiltonian path made of diagonal staircases (strips {x-y in {2k,2k+1}}), joined at their ends. No unit cell has two
opposite sides on the path in the bulk, so 2-opt and split-merge (Lemma 5.2) are unavailable there. We count re-linkable
boxes of side <= KMAX lying in the deep part of the region. Usage: python3 staircase.py J M KMAX"""
import sys
from local_moves import count_relinks, is_saw, greedy_disjoint

def strip_site(k, s):
    """Site of strip k on anti-diagonal level s (x+y = s)."""
    dlt = 2 * k + (s % 2)  # x - y
    return ((s + dlt) // 2, (s - dlt) // 2)

def staircase_path(J, M):
    pi = []
    for k in range(2 * J + 1):
        if k % 2 == 0:
            pi += [strip_site(k, s) for s in range(0, 2 * M + 2)]
        else:
            pi += [strip_site(k, s) for s in range(2 * M + 2, 0, -1)]
    return pi

if __name__ == "__main__":
    J, M, KMAX = map(int, sys.argv[1:4])
    pi = staircase_path(J, M)
    assert is_saw(pi), "not a SAW"
    V = set(pi)
    depth = 2
    deep = {v for v in V if all((v[0] + i, v[1] + j) in V
                                for i in range(-depth, depth + 1) for j in range(-depth, depth + 1))}
    deep -= {pi[0], pi[-1]}
    xs = [v[0] for v in V]; ys = [v[1] for v in V]
    wins, tested = [], 0
    for a in range(2, KMAX + 1):
        for b in range(2, KMAX + 1):
            for x0 in range(min(xs), max(xs) + 1):
                for y0 in range(min(ys), max(ys) + 1):
                    B = [(x0 + i, y0 + j) for i in range(a) for j in range(b)]
                    if not all(v in deep for v in B):
                        continue
                    tested += 1
                    c = count_relinks(pi, B)
                    if c is not None and c >= 2:
                        wins.append((x0, y0, a, b, c))
    by = {}
    for w in wins:
        by[(w[2], w[3])] = by.get((w[2], w[3]), 0) + 1
    print(f"staircase J={J} M={M}: {len(pi)} sites, deep sites {len(deep)}, boxes tested (side 2..{KMAX}) {tested}, "
          f"re-linkable {len(wins)} {by}, greedy disjoint {len(greedy_disjoint(wins))}")
