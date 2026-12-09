"""Summarize random_min.txt (output of random_min.py).

Part 1: one line per run (p, m, n, seed).
Part 2: the table of the paper: per (p, m, n) the range over the three seeds of the length l_max of
the longest arithmetic progression in A, the smallest value found (min over seeds), the range of
best / v_{l_max}, the number of seeds whose best set is a periodized set (difference d >= 2), and
the smallest value found among the starts with d = 1 (arc, random cells, sublevel sets).
Part 3: aggregate counts.

Usage: python3 summarize.py > summary.txt
"""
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
        d1, part = float(u[0]), float(u[1])
        cnt = mid[mid.index("(") + 1: mid.index(")")]
        per = start.startswith("per") and int(start.split("_d")[1]) >= 2
        rows[(p, m, n)].append(dict(p=p, m=m, seed=seed, N=N, best=best, start=start, lmax=lmax, dl=dl,
                                    vl=vl, d1=d1, part=part, cnt=cnt, per=per))

print("Part 1: all runs")
print("p     m    n      N    seed  best       start       lmax d_lmax v_lmax     best/v   d1best     part")
for key in sorted(rows):
    p, m, n = key
    for r in sorted(rows[key], key=lambda r: r["seed"]):
        print(f"{p:<5} {m:<4} {n:<6} {r['N']:<4} {r['seed']:<5} {r['best']:<10.3e} {r['start']:<11} "
              f"{r['lmax']:<4} {r['dl']:<6} {r['vl']:<10.3e} {r['best'] / r['vl']:<8.3f} "
              f"{r['d1']:<10.3e} {r['part']:<5.1f}")

print()
print("Part 2: table (three seeds per line)")
print("p     m    n      N    l_max  min best   best/v_lmax    #per  min d1best")
for key in sorted(rows):
    p, m, n = key
    rs = rows[key]
    ls = sorted(r["lmax"] for r in rs)
    rat = [r["best"] / r["vl"] for r in rs]
    lstr = f"{ls[0]}-{ls[-1]}" if ls[0] != ls[-1] else f"{ls[0]}"
    print(f"{p:<5} {m:<4} {n:<6} {rs[0]['N']:<4} {lstr:<6} {min(r['best'] for r in rs):<10.2e} "
          f"{min(rat):.3f}-{max(rat):.3f}   {sum(r['per'] for r in rs)}/{len(rs)}   "
          f"{min(r['d1'] for r in rs):.2e}")

print()
print("Part 3: aggregate counts")
for ps in ((0.55, 0.6), (0.75,)):
    rs = [r for (p, m, n), v in rows.items() if p in ps for r in v]
    rat = [r["best"] / r["vl"] for r in rs]
    print(f"p in {ps}: runs={len(rs)}, best set periodized (d>=2) in {sum(r['per'] for r in rs)}, "
          f"best/v_lmax in [{min(rat):.3f}, {max(rat):.3f}], best/v_lmax >= 0.99 in "
          f"{sum(x >= 0.99 for x in rat)}, best/v_lmax < 0.5 in {sum(x < 0.5 for x in rat)}")
rs = [r for v in rows.values() for r in v]
floor = [r for r in rs if r["best"] < 1e-10]
print(f"all: runs={len(rs)}, best < 1e-10 (double precision floor) in {len(floor)}, all with (p, m) in "
      + ", ".join(sorted({f"({r['p']}, {r['m']})" for r in floor})))
ok = [r for r in rs if r["best"] >= 1e-10]
print(f"runs with best >= 1e-10: {len(ok)}, d1best / best in [{min(r['d1'] / r['best'] for r in ok):.2f}, "
      f"{max(r['d1'] / r['best'] for r in ok):.3g}]")
for ps in ((0.55, 0.6),):
    rs2 = [r for (p, m, n), v in rows.items() if p in ps for r in v]
    print(f"p in {ps}: d1best / best in [{min(r['d1'] / r['best'] for r in rs2):.2f}, "
          f"{max(r['d1'] / r['best'] for r in rs2):.3g}], median "
          f"{sorted(r['d1'] / r['best'] for r in rs2)[len(rs2) // 2]:.3g}")


def tex(x):
    e = int(f"{x:.1e}".split("e")[1])
    return f"${x / 10 ** e:.1f}\\cdot10^{{{e}}}$"


print()
print("Part 4: rows of Table 1 of the paper (p in {0.55, 0.6})")
for p in (0.55, 0.6):
    for n in sorted({k[2] for k in rows if k[0] == p}):
        cells = []
        for m in (0.25, 0.5):
            rs = rows[(p, m, n)]
            rat = [r["best"] / r["vl"] for r in rs]
            cells.append(f"{tex(min(r['best'] for r in rs))} & ${min(rat):.2f}$--${max(rat):.2f}$")
        ls = sorted(r["lmax"] for r in rows[(p, 0.25, n)])
        lstr = f"${ls[0]}$--${ls[-1]}$" if ls[0] != ls[-1] else f"${ls[0]}$"
        print(f"${p}$ & ${n}$ & ${rows[(p, 0.25, n)][0]['N']}$ & {lstr} & {cells[0]} & {cells[1]} \\\\")
