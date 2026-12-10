"""Independent cross-checks of a saved plain-text certificate (constructor B):
(1) re-read V and w_int from the text file, recompute sum and area with Python integers;
(2) float lattice-corner pricing on w = w_int / 2^K / (T/2^E) (must be <= ~1e-9);
(3) brute force over random admissible squares with real corner and real side (must be <= 0 up to rounding);
(4) count of (corner, orientation, integer part of side) triples examined."""
import sys, json
import numpy as np
from fractions import Fraction
import fpl_continuum_cg as C
import fpl_crossing_cg as X
import certify_dual as D

def load_cert(path):
    rows_V, rows_w, info = [], [], None
    for line in open(path):
        if line.startswith("#V "):
            rows_V.append([c == "1" for c in line[3:].strip()])
        elif line.startswith("# {"):
            info = json.loads(line[2:])
        elif not line.startswith("#"):
            rows_w.append([int(t) for t in line.split()])
    return np.array(rows_V, bool), np.array(rows_w, np.int64), info

def brute_cross(V, w, nsamp, seed=1):
    """Random squares (real corner, real side) not inside int V: half near a hole, half arbitrary near the box.
    Returns max of int_{Q cap V} w - s^2."""
    rng = np.random.default_rng(seed)
    W, H = V.shape
    holes = np.argwhere(~V)
    best, arg, nadm = -np.inf, None, 0
    for _ in range(nsamp):
        s = rng.uniform(0.05, 12) if rng.random() < 0.5 else rng.uniform(0.05, W + 4)
        if rng.random() < 0.6 and len(holes):
            i, j = holes[rng.integers(len(holes))]
            a = rng.uniform(i - s, i + 1); b = rng.uniform(j - s, j + 1)
        else:
            a = rng.uniform(-s, W); b = rng.uniform(-s, H)
        i0, i1 = max(int(np.floor(a)), 0), min(int(np.ceil(a + s)), W)
        j0, j1 = max(int(np.floor(b)), 0), min(int(np.ceil(b + s)), H)
        out_box = a <= 0 or b <= 0 or a + s >= W or b + s >= H
        k0, k1 = max(int(np.ceil(a - 1)), 0), min(int(np.floor(a + s)), W - 1)
        l0, l1 = max(int(np.ceil(b - 1)), 0), min(int(np.floor(b + s)), H - 1)
        meets_hole = (k0 <= k1 and l0 <= l1) and not V[k0:k1 + 1, l0:l1 + 1].all()
        if not (out_box or meets_hole) or i0 >= i1 or j0 >= j1:
            continue
        nadm += 1
        xs = np.clip(np.minimum(np.arange(i0, i1) + 1, a + s) - np.maximum(np.arange(i0, i1), a), 0, None)
        ys = np.clip(np.minimum(np.arange(j0, j1) + 1, b + s) - np.maximum(np.arange(j0, j1), b), 0, None)
        val = xs @ w[i0:i1, j0:j1] @ ys - s * s
        if val > best:
            best, arg = float(val), (float(a), float(b), float(s))
    return best, arg, nadm


if __name__ == "__main__":
    V, w_int, info = load_cert(sys.argv[1])
    nsamp = int(sys.argv[2]) if len(sys.argv) > 2 else 100000
    K, E, T = info["K"], info["E"], info["T"]
    tot = sum(int(v) for v in w_int.ravel())
    LB = Fraction(tot, 1 << K) / Fraction(T, 1 << E)
    w = w_int.astype(float) / 2.0 ** K / (T / 2.0 ** E)
    out = dict(file=sys.argv[1], area=int(V.sum()), LB=float(LB), margin=float(LB - int(V.sum())),
               w_zero_off_V=bool((w_int[~V] == 0).all()), w_nonneg=bool((w_int >= 0).all()), w_max=float(w.max()))
    if info.get("inside", True):
        _, best = C.price(V, w, tol=np.inf)
        bb, arg, nadm = D.brute_check(V, w, nsamp=nsamp)
    else:
        k = max(V.shape) + 2
        _, best = X.price_cross(X.pad(V, k), np.pad(w, k), tol=np.inf)
        bb, arg, nadm = brute_cross(V, w, nsamp)
    out.update(float_price_best=best, brute_best=bb, brute_arg=arg, brute_n_admissible=nadm)
    print(json.dumps(out))
