"""Summarize random_min.txt: per (p, n, m) the min over seeds of the best value,
the ratio best / v_lmax, the d=1 best value and the small-eigenvalue counts."""
import collections

rows = collections.defaultdict(list)
with open("random_min.txt") as fh:
    for line in fh:
        if not line[:1].isdigit():
            continue
        left, mid = line.split("|")[0], line.split("|")[1]
        t = left.split()
        p, n, N, seed, m = float(t[0]), int(t[1]), int(t[2]), int(t[3]), float(t[4])
        best, start, lmax, dl, vl = float(t[5]), t[6], int(t[7]), int(t[8]), float(t[9])
        u = mid.split()
        d1, part, k99, span = float(u[0]), float(u[1]), int(u[2]), int(u[3])
        cnt = mid[mid.index("(") + 1: mid.index(")")]
        rows[(p, m, n)].append((seed, N, best, start, lmax, vl, d1, part, cnt))

print("p     m    n      N    seed  best       start      lmax v_lmax     best/v   d1best     part  counts(<m/10,<m/100,<m/1000)")
for key in sorted(rows):
    p, m, n = key
    for (seed, N, best, start, lmax, vl, d1, part, cnt) in sorted(rows[key]):
        print(f"{p:<5} {m:<4} {n:<6} {N:<4} {seed:<5} {best:<10.3e} {start:<10} {lmax:<4} {vl:<10.3e} "
              f"{best / vl:<8.3f} {d1:<10.3e} {part:<5.1f} ({cnt})")
