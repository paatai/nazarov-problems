"""Audit 2, version 5: numbers behind the required fixes R1-R3 of AUDIT_paper_2_v5.md.

1. code/check_E.py with audit lines inserted that do not touch its random stream: the number of
   half-planes and of edges of the 200 polygons of part A, and the largest ratio of part C for each p.
   Every line of the stored output code/check_E.txt is reproduced unchanged (checked below).
2. code/r4_checks.py: replays the random stream of its polygon checks with the expensive steps skipped,
   and counts the polygons kept (the script draws 300 per seed and discards those with an edge within
   distance 0.05 of the origin).  The replay reproduces the printed counts 10000 and 10112 of one-sided
   derivatives exactly.
Single thread, a few seconds.  Nothing in code/ is modified.
"""
import os
import random
import subprocess
import sys
import tempfile

CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code')


def insert_after(src, anchor, text):
    assert src.count(anchor) == 1, anchor
    return src.replace(anchor, anchor + text, 1)


def check_E_audit():
    src = open(os.path.join(CODE, 'check_E.py')).read()
    src = insert_after(src, "def part_A(ntrials=200):\n", "    EDGES = []\n")
    src = insert_after(src, "        beta, c = P\n",
                       "        _vv = rho_poly(np.linspace(0, 2 * np.pi, 200001), beta, c)[1]\n"
                       "        EDGES.append((len(beta), len(set(_vv.argmin(axis=1).tolist()))))\n")
    src = insert_after(src, "    print(\"A. Lemma G1 on random polygons\")\n",
                       "    import collections\n"
                       "    print('   AUDIT polygons', len(EDGES), '; half-planes', min(e[0] for e in EDGES), 'to',\n"
                       "          max(e[0] for e in EDGES), '; edges', min(e[1] for e in EDGES), 'to', max(e[1] for e in EDGES),\n"
                       "          '; distribution of edges', dict(sorted(collections.Counter(e[1] for e in EDGES).items())))\n")
    src = insert_after(src, "    for p in [1.2, 1.5, 1.8, 2.5, 4.0]:\n", "        PERP[p] = 0.0\n")
    src = insert_after(src, "                worst = max(worst, gap / b2)\n",
                       "                PERP[p] = max(PERP[p], gap / b2)\n")
    src = insert_after(src, "    print(f\"   violations: {viol};  max (h-rho)/(l_e(y+delta_e)|h'|/h) = {worst:.3f}\")\n",
                       "    print('   AUDIT largest ratio for each p:', {k: round(float(v), 4) for k, v in PERP.items()})\n")
    src = insert_after(src, "def part_C():\n", "    PERP = {}\n")
    d = tempfile.mkdtemp(prefix='bp5v5_audit2_trace_')
    with open(os.path.join(d, 'check_E_audit.py'), 'w') as f:
        f.write(src)
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    out = subprocess.run([sys.executable, '-B', 'check_E_audit.py'], cwd=d, env=env,
                         capture_output=True, text=True, check=True).stdout
    stored = open(os.path.join(CODE, 'check_E.txt')).read()
    plain = ''.join(l for l in out.splitlines(True) if 'AUDIT' not in l)
    print('check_E.py with audit lines; the other lines equal check_E.txt:', plain == stored)
    for l in out.splitlines():
        if 'AUDIT' in l:
            print(l)


def r4_polygon_counts():
    import mpmath  # noqa: F401  (needed by r4_checks.py)
    src = open(os.path.join(CODE, 'r4_checks.py')).read().split("if __name__ == '__main__':")[0]
    ns = {}
    exec(src, ns)
    for seed in (5, 6):
        rng = random.Random(seed)
        kept = dropped = n_a = 0
        nv = []
        for _ in range(300):
            out = ns['random_polygon'](rng, rng.randint(5, 25))
            if out is None:
                dropped += 1
                continue
            kept += 1
            hull, edges = out
            nv.append(len(hull))
            for _k in range(8):
                rng.uniform(-3.14, 3.14)
            n_a += 2 * (len(hull) + 8)
            n_radial = 0
            for (n, d, p, q) in edges:
                foot = (d * n[0], d * n[1])
                t = ((foot[0] - p[0]) * (q[0] - p[0]) + (foot[1] - p[1]) * (q[1] - p[1])) / \
                    ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)
                if 0 < t < 1:
                    n_radial += 1
            for p in hull:
                psi0 = ns['ang'](p)
                bm, bp = ns['poly_B'](edges, psi0)
                if bm <= psi0 <= bp:
                    n_radial += 1
            for _r in range(n_radial):
                for _k in range(80):
                    rng.uniform(1e-6, 1.5707)
            for _k in range(10):
                rng.uniform(-3.14, 3.14)
        print(f"r4_checks.py seed {seed}: polygons kept {kept}, dropped {dropped}, "
              f"one-sided derivatives {n_a}, hull vertices {min(nv)} to {max(nv)}")


if __name__ == '__main__':
    check_E_audit()
    r4_polygon_counts()
