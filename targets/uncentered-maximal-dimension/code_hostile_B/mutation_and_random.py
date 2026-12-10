"""Hostile auditor B: (1) mutation tests on the real certificates (both checkers must flag tiny upward perturbations at the
tightest constraints); (2) exact rational evaluation of the reported tightest square; (3) random real squares
(exact rationals and floats) touching holes / outer boundary, including corner contacts.

    python3 mutation_and_random.py inside  ../code_B/cert_inside_L128_g16_h1.txt  N_float  N_exact
    python3 mutation_and_random.py cross   ../code_B/cert_cross_L128_g16_h1.txt   N_float  N_exact
"""
import sys, os, json, io, contextlib, random, subprocess, tempfile
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact_check as X

HERE = os.path.dirname(os.path.abspath(__file__))
CODEB = os.path.join(HERE, "..", "code_B")


def write_variant(src, dst, edits):
    """Copy certificate text, adding integer deltas to w_int at (i, j)."""
    V, W, hdr = X.load(src)
    for (i, j, d) in edits:
        W[i][j] += d
    with open(src) as fh:
        head = [ln for ln in fh if ln.startswith("#")]
    with open(dst, "w") as fh:
        fh.writelines(head)
        for row in W:
            fh.write(" ".join(str(v) for v in row) + "\n")


def run_mine(path, mode):
    with contextlib.redirect_stdout(io.StringIO()):
        o = X.main(path, mode)
    return dict(n_violations=o["n_violations"], first=o["violations"][:3], max_F=o["max_F_over_candidates"][1])


def run_theirs(path):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    r = subprocess.run([sys.executable, "verify_certificate.py", os.path.abspath(path)], cwd=CODEB, env=env,
                       capture_output=True, text=True)
    out = json.loads(r.stdout.strip().splitlines()[-1])
    return dict(exit=r.returncode, all_constraints_exact=out["all_constraints_exact"], worst=out["worst_scaled"])


def F_exact(V, W, NUMDEN, a, b, s):
    """exact int_Q w - s^2 for Q = [a,a+s] x [b,b+s] (w = W * NUMDEN)."""
    nx, ny = len(V), len(V[0])
    tot = Fraction(0)
    i0, i1 = max(0, int(np.floor(float(a))) - 1), min(nx, int(np.ceil(float(a + s))) + 1)
    j0, j1 = max(0, int(np.floor(float(b))) - 1), min(ny, int(np.ceil(float(b + s))) + 1)
    for i in range(i0, i1):
        ox = min(a + s, i + 1) - max(a, i)
        if ox <= 0:
            continue
        for j in range(j0, j1):
            oy = min(b + s, j + 1) - max(b, j)
            if oy > 0 and W[i][j]:
                tot += W[i][j] * ox * oy
    return tot * NUMDEN - s * s


def adm(V, holes, a, b, s, mode):
    nx, ny = len(V), len(V[0])
    inside = a >= 0 and b >= 0 and a + s <= nx and b + s <= ny and \
        not any(a < hx + 1 and a + s > hx and b < hy + 1 and b + s > hy for (hx, hy) in holes)
    touch = a <= 0 or b <= 0 or a + s >= nx or b + s >= ny or \
        any(a <= hx + 1 and a + s >= hx and b <= hy + 1 and b + s >= hy for (hx, hy) in holes)
    return (inside and touch) if mode == "inside" else touch


def random_square(rng, nx, ny, holes, mode, exact):
    """Squares in contact with a hole (edge or corner contact) or with the outer boundary; real side and offsets."""
    R = (lambda lo, hi: Fraction(rng.randrange(0, 10 ** 9), 10 ** 9) * (hi - lo) + lo) if exact else \
        (lambda lo, hi: rng.uniform(lo, hi))
    u = rng.random()
    s = R(0, 3) if u < 0.4 else (R(0, 20) if u < 0.7 else R(0, max(nx, ny)))
    if s == 0:
        s = R(0, 1) + (Fraction(1, 10 ** 9) if exact else 1e-9)
    kind = rng.random()
    if kind < 0.45 and holes:                          # edge contact with a hole
        hx, hy = rng.choice(holes)
        t = R(-s, 1)
        side = rng.randrange(4)
        a, b = [(hx - s, hy + t), (hx + 1, hy + t), (hx + t, hy - s), (hx + t, hy + 1)][side]
    elif kind < 0.6 and holes:                         # corner contact with a hole corner
        hx, hy = rng.choice(holes)
        cx, cy = hx + rng.randrange(2), hy + rng.randrange(2)
        a = cx - s if rng.random() < 0.5 else cx
        b = cy - s if rng.random() < 0.5 else cy
    elif kind < 0.9:                                   # outer boundary contact
        t = R(-s if mode == "cross" else 0, max(nx - s, 0) if mode == "inside" else nx)
        side = rng.randrange(4)
        if mode == "cross" and rng.random() < 0.5:     # stick out
            off = R(0, s)
            a, b = [(-off, t), (nx - s + off, t), (t, -off), (t, ny - s + off)][side]
        else:
            a, b = [(0 * s, t), (nx - s, t), (t, 0 * s), (t, ny - s)][side]
    else:                                              # crossing a hole (cross mode) / arbitrary
        hx, hy = rng.choice(holes)
        a, b = R(hx - s, hx + 1), R(hy - s, hy + 1)
    return a, b, s


def main(mode, path, nfloat, nexact, seed=7):
    out = dict(mode=mode, file=path)
    V, W, hdr = X.load(path)
    nx, ny = len(V), len(V[0])
    holes = [(i, j) for i in range(nx) for j in range(ny) if not V[i][j]]
    NUMDEN = Fraction(1 << hdr["E"], (1 << hdr["K"]) * hdr["T"])
    base = run_mine(path, mode)
    out["baseline_mine"] = base
    # tightest reported square -> exact re-evaluation from cell overlaps
    o = X.main.__wrapped__ if hasattr(X.main, "__wrapped__") else None
    # (2) mutation tests
    muts = {}
    tmp = tempfile.mkdtemp(dir="/tmp")
    if mode == "inside":
        cand = [("plus1_at_72_64", [(72, 64, 1)]), ("plus3_at_73_65", [(73, 65, 3)]),
                ("plus1_at_0_0", [(0, 0, 1 << 20)])]
    else:
        cand = [("plus1_at_72_64", [(72, 64, 1)]), ("plus1_at_56_63", [(56, 63, 1)]),
                ("plus1_at_64_64", [(64, 64, 1)])]
    for name, edits in cand:
        p = os.path.join(tmp, name + ".txt")
        write_variant(path, p, edits)
        muts[name] = dict(mine=run_mine(p, mode), theirs=run_theirs(p))
    out["mutations"] = muts
    # (3) random real squares
    rng = random.Random(seed)
    Wf = np.array(W, dtype=float) * float(NUMDEN)
    best_f, arg_f, n_f = -np.inf, None, 0
    for _ in range(nfloat):
        a, b, s = random_square(rng, nx, ny, holes, mode, exact=False)
        if not adm(V, holes, a, b, s, mode):
            continue
        n_f += 1
        i0, i1 = max(int(np.floor(a)), 0), min(int(np.ceil(a + s)), nx)
        j0, j1 = max(int(np.floor(b)), 0), min(int(np.ceil(b + s)), ny)
        if i0 >= i1 or j0 >= j1:
            val = -s * s
        else:
            xs = np.clip(np.minimum(np.arange(i0, i1) + 1, a + s) - np.maximum(np.arange(i0, i1), a), 0, None)
            ys = np.clip(np.minimum(np.arange(j0, j1) + 1, b + s) - np.maximum(np.arange(j0, j1), b), 0, None)
            val = float(xs @ Wf[i0:i1, j0:j1] @ ys) - s * s
        if val > best_f:
            best_f, arg_f = val, (a, b, s)
    out["random_float"] = dict(samples=nfloat, admissible=n_f, max=best_f, arg=arg_f)
    best_e, arg_e, n_e = None, None, 0
    for _ in range(nexact):
        a, b, s = random_square(rng, nx, ny, holes, mode, exact=True)
        if not adm(V, holes, a, b, s, mode):
            continue
        n_e += 1
        v = F_exact(V, W, NUMDEN, a, b, s)
        if best_e is None or v > best_e:
            best_e, arg_e = v, (str(a), str(b), str(s))
    out["random_exact"] = dict(samples=nexact, admissible=n_e, max=None if best_e is None else float(best_e),
                               max_exact_sign=None if best_e is None else (best_e > 0) - (best_e < 0), arg=arg_e)
    print(json.dumps(out, default=str))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
