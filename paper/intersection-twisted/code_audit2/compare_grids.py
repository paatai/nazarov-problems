"""Paper audit 2: relative changes of the Section 8.2 orbit tables between grids of 6000, 12000 and 24000 colatitudes.

Reads the outputs of code/orbit_dbm.py (6000) and code_audit2/orbit_dbm_refined.py (NGRID=12000, 24000) from the paths given
on the command line: python3 compare_grids.py out6000 out12000 out24000
"""
import sys


def parse(path):
    runs, cur = [], None
    for line in open(path):
        if line.startswith("# ball + cylinder"):
            cur = []
            runs.append(cur)
        elif cur is not None and line.strip() and line.split()[0].isdigit():
            j, b, d, q = line.split()
            cur.append((int(j), float(b), float(d), float(q)))
    return runs


def main():
    grids = [parse(p) for p in sys.argv[1:4]]
    for k in range(len(grids[0])):
        a, b, c = (g[k] for g in grids)
        print(f"run {k}:  j   beta6000  beta24000  rel   |  d6000   d12000  d24000   rel(6000 vs 24000)")
        mb = md = 0.0
        for (j, b0, d0, q0), (_, b1, d1, q1), (_, b2, d2, q2) in zip(a, b, c):
            rb, rd = abs(b0 - b2) / b2, abs(d0 - d2) / d2
            print(f"       {j:2d}  {b0:.6f}  {b2:.6f}  {rb:.1e} | {d0:7.3f} {d1:7.3f} {d2:7.3f}  {rd:.1e}   ratio {q0:.1f} {q2:.1f}")
        for lo, hi in [(0, 6), (7, 13)]:
            mb = max(abs(x[1] - z[1]) / z[1] for x, z in zip(a, c) if lo <= x[0] <= hi)
            md = max(abs(x[2] - z[2]) / z[2] for x, z in zip(a, c) if lo <= x[0] <= hi)
            print(f"   j in [{lo},{hi}]: max rel change beta {mb:.2e}, d_BM {md:.2e}")


if __name__ == "__main__":
    main()
