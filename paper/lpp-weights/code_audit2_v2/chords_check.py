"""Independent machine check of Lemmas 9.2, 9.3, 9.5 and 9.7 (paper audit 2, version 2).

Written from the statements in main.tex only.  For every directed path pi from 0 with N steps
(exhaustive for d = 2, N <= NMAX2; random for d = 3, 4) and every direction i:
  - chords by brute force from Definition 9.1;
  - Lemma 9.2 (a) distinct right ends, (b) same type and height => disjoint inner indices,
    (c) number = N - (max g - min g) >= min(a, b);
  - Lemma 9.3: #chords of length < m  <=  floor((m-1)/2) * #turns, for all m >= 2;
  - Definition 9.4 / Lemma 9.5: all 2^|J| members of each zigzag family are directed paths
    from pi_s to pi_t, the spliced sequence is a directed path, |Z| = 3L/2 - 2 distinct sites,
    Z avoids pi, and Z(s,t), Z(s',t') are disjoint when the heights are congruent mod 3;
    also records intersecting pairs with heights NOT congruent mod 3 (necessity of mod 3);
  - Definition 9.6 / Lemma 9.7 (when g(N) >= 1, every j != i): g > w after s_w, L_w >= g(N) - w,
    w -> s_w injective, members directed, |Z_w| = L_w + |J_w| <= 1.5 L_w distinct sites,
    Z_w avoids pi, Z_w, Z_w' disjoint for w != w' congruent mod 3.
"""
import itertools
import random
import sys


def unit(d, l):
    v = [0] * d
    v[l] = 1
    return tuple(v)


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def is_directed(seq, d):
    for p, q in zip(seq, seq[1:]):
        diff = [b - a for a, b in zip(p, q)]
        if sorted(diff) != [0] * (d - 1) + [1]:
            return False
    return True


def check_path(steps, d, stats):
    N = len(steps)
    pts = [tuple([0] * d)]
    for l in steps:
        pts.append(add(pts[-1], unit(d, l)))
    pi_set = set(pts)
    turns = sum(1 for h in range(1, N) if steps[h] != steps[h - 1])
    for i in range(d):
        phi = lambda z: 2 * z[i] - sum(z)
        g = [phi(z) for z in pts]
        a = sum(1 for l in steps if l == i)
        b = N - a
        chords = []
        for s in range(N + 1):
            for t in range(s + 1, N + 1):
                if g[s] != g[t]:
                    continue
                inner = g[s + 1:t]
                if inner and all(v > g[s] for v in inner):
                    chords.append((s, t, 'L', g[s]))
                elif inner and all(v < g[s] for v in inner):
                    chords.append((s, t, 'U', g[s]))
        stats['paths_dirs'] += 1
        # Lemma 9.2
        ends = [c[1] for c in chords]
        if len(set(ends)) != len(ends):
            stats['fail_92a'] += 1
        for c1, c2 in itertools.combinations(chords, 2):
            if c1[2] == c2[2] and c1[3] == c2[3]:
                if set(range(c1[0] + 1, c1[1])) & set(range(c2[0] + 1, c2[1])):
                    stats['fail_92b'] += 1
        if len(chords) != N - (max(g) - min(g)) or len(chords) < min(a, b):
            stats['fail_92c'] += 1
        # Lemma 9.3
        for m in range(2, N + 3):
            short = sum(1 for c in chords if c[1] - c[0] < m)
            if short > ((m - 1) // 2) * turns:
                stats['fail_93'] += 1
        # Definition 9.4 / Lemma 9.5
        Zs = []
        for (s, t, typ, w) in chords:
            L = t - s
            gam = [unit(d, steps[h - 1]) for h in range(s + 1, t + 1) if steps[h - 1] != i]
            ei = unit(d, i)
            if len(gam) != L // 2:
                stats['fail_95'] += 1
            sig = [pts[s]]
            for k in range(1, L + 1):
                if typ == 'L':
                    stp = gam[(k + 1) // 2 - 1] if k % 2 == 1 else ei
                else:
                    stp = ei if k % 2 == 1 else gam[k // 2 - 1]
                sig.append(add(sig[-1], stp))
            if sig[-1] != pts[t]:
                stats['fail_95'] += 1
            J = list(range(2, L - 1, 2))
            star = {k: tuple(p + q - r for p, q, r in zip(sig[k - 1], sig[k + 1], sig[k])) for k in J}
            Z = set(sig[1:L]) | set(star.values())
            if len(Z) != 3 * L // 2 - 2 or (Z & pi_set):
                stats['fail_95'] += 1
            for k in J:
                ph = phi(star[k])
                if ph != (w - 2 if typ == 'L' else w + 2):
                    stats['fail_95'] += 1
            # all members (cap the enumeration for long chords)
            subsets = itertools.product([0, 1], repeat=len(J)) if len(J) <= 10 else \
                [tuple(random.randint(0, 1) for _ in J) for _ in range(256)]
            for choice in subsets:
                mem = list(sig)
                for k, c in zip(J, choice):
                    if c:
                        mem[k] = star[k]
                spliced = pts[:s] + mem + pts[t + 1:]
                if not is_directed(mem, d) or not is_directed(spliced, d) or len(spliced) != N + 1:
                    stats['fail_95'] += 1
            Zs.append((w, typ, Z))
        for (w1, t1, Z1), (w2, t2, Z2) in itertools.combinations(Zs, 2):
            inter = bool(Z1 & Z2)
            if (w1 - w2) % 3 == 0:
                stats['pairs_mod3'] += 1
                if inter:
                    stats['fail_95c'] += 1
            elif inter:
                stats['intersect_not_mod3'] += 1
        # Definition 9.6 / Lemma 9.7
        if g[N] >= 1:
            for j in range(d):
                if j == i:
                    continue
                sws = []
                Zw = []
                for w in range(0, g[N]):
                    sw = max(h for h in range(N + 1) if g[h] == w)
                    Lw = N - sw
                    sws.append(sw)
                    if any(g[h] <= w for h in range(sw + 1, N + 1)) or Lw < g[N] - w:
                        stats['fail_97'] += 1
                    sig = [pts[sw]]
                    for k in range(1, Lw + 1):
                        sig.append(add(sig[-1], unit(d, j) if k % 2 == 1 else unit(d, i)))
                    Jw = [k for k in range(2, Lw) if k % 2 == 0]
                    star = {k: add(sig[k - 1], unit(d, j)) for k in Jw}
                    Z = set(sig[1:]) | set(star.values())
                    if len(Z) != Lw + len(Jw) or len(Z) > 1.5 * Lw or (Z & pi_set):
                        stats['fail_97'] += 1
                    subsets = itertools.product([0, 1], repeat=len(Jw)) if len(Jw) <= 10 else \
                        [tuple(random.randint(0, 1) for _ in Jw) for _ in range(256)]
                    for choice in subsets:
                        mem = list(sig)
                        for k, c in zip(Jw, choice):
                            if c:
                                mem[k] = star[k]
                        spliced = pts[:sw] + mem
                        if not is_directed(spliced, d) or len(spliced) != N + 1:
                            stats['fail_97'] += 1
                    Zw.append((w, Z))
                if len(set(sws)) != len(sws):
                    stats['fail_97'] += 1
                for (w1, Z1), (w2, Z2) in itertools.combinations(Zw, 2):
                    if (w1 - w2) % 3 == 0:
                        stats['final_pairs_mod3'] += 1
                        if Z1 & Z2:
                            stats['fail_97'] += 1


def main():
    random.seed(20261208)
    NMAX2 = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    keys = ['paths_dirs', 'fail_92a', 'fail_92b', 'fail_92c', 'fail_93', 'fail_95', 'fail_95c', 'pairs_mod3',
            'intersect_not_mod3', 'fail_97', 'final_pairs_mod3']
    for d, Ns, mode in [(2, range(1, NMAX2 + 1), 'all'), (3, [8, 12, 16], 'random'), (4, [10, 14], 'random')]:
        stats = dict.fromkeys(keys, 0)
        for N in Ns:
            if mode == 'all':
                it = itertools.product(range(d), repeat=N)
            else:
                it = (tuple(random.randrange(d) for _ in range(N)) for _ in range(1500))
            for steps in it:
                check_path(list(steps), d, stats)
        print('d=%d N=%s mode=%s ' % (d, list(Ns), mode) + ' '.join('%s=%d' % (k, stats[k]) for k in keys))


if __name__ == '__main__':
    main()
