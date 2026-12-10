"""Audit 1 (v2): independent check of Table 2 (touching examples T4, T4R).

Method (different from code/touching_T4*.py): mu is replaced by point masses r_u at the images S_u(c) of the
barycentre c of mu, over all words u of length n not extending w; Phi_K(w) = int_{E minus E_w} K(x_w - y) dmu(y).
The barycentric rule has error C 16^-n + O(64^-n), so Richardson extrapolation (16 P_{n+1} - P_n)/15 is used.
The barycentre solves c = sum_j r_j S_j(c) (it is the mu-mean). No rigorous bound; a consistency check only.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 indep_touching.py > indep_touching.txt
"""
import numpy as np
import time

t0 = time.time()


def system(rot1):
    a = np.array([0.25, -0.25 if rot1 else 0.25, 0.25, 0.25], dtype=complex)
    b = np.array([0, 0.5 + 0.5j if rot1 else 0.25 + 0.25j, 0.75 + 0.75j, 0.75], dtype=complex)
    return a, b


def barycentre(a, b):
    r = np.abs(a)
    # c = sum r_j (a_j c + b_j)  (all maps here are z -> a z + b, no reflections)
    return np.sum(r * b) / (1 - np.sum(r * a))


def compose(a, b, w):
    A, B = 1 + 0j, 0j   # current map z -> A z + B equals S_{w_1..w_k}
    for j in w:
        A, B = A * a[j], A * b[j] + B
    return A, B


def phi(a, b, w, n):
    c = barycentre(a, b)
    A, B = compose(a, b, w)
    xw = B / (1 - A)
    # all words of length n: positions S_u(c), masses r_u; exclude words with prefix w
    Az = np.array([1 + 0j])
    Bz = np.array([0j])
    pref = np.array([0], dtype=np.int64)  # encode the first |w| letters
    m = len(a)
    wcode = 0
    for j in w:
        wcode = wcode * m + j
    for k in range(n):
        Az_new = (Az[:, None] * a[None, :]).ravel()
        Bz_new = (Az[:, None] * b[None, :] + Bz[:, None]).ravel()
        if k < len(w):
            pref = (pref[:, None] * m + np.arange(m)[None, :]).ravel()
        else:
            pref = np.repeat(pref, m)
        Az, Bz = Az_new, Bz_new
    keep = pref != wcode
    y = Az[keep] * c + Bz[keep]
    mass = np.abs(Az[keep])
    z = xw - y
    K = np.conj(z) / z ** 2
    return xw, np.sum(mass * K)


def run(name, rot1, words, levels=(6, 7, 8, 9)):
    a, b = system(rot1)
    print(f"== {name}: barycentre c = {barycentre(a, b):.10f}")
    for w in words:
        vals = []
        for n in levels:
            xw, v = phi(a, b, w, n)
            vals.append(v)
        rich = [(16 * vals[i + 1] - vals[i]) / 15 for i in range(len(vals) - 1)]
        wstr = "".join(map(str, w))
        print(f"w={wstr:4s} x_w={xw.real:+.10f}{xw.imag:+.10f}i")
        for n, v in zip(levels, vals):
            print(f"   level {n}: {v.real:+.12f}{v.imag:+.12f}i")
        for n, v in zip(levels[1:], rich):
            print(f"   Richardson ({n-1},{n}): {v.real:+.12f}{v.imag:+.12f}i")
        print(f"   last two Richardson values differ by {abs(rich[-1]-rich[-2]):.1e}")


run("T4", False, [(1,), (1, 0), (1, 3), (1, 0, 1), (1, 1, 0)])
run("T4R", True, [(1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 2), (1, 1, 3)])
print(f"elapsed {time.time()-t0:.1f} s")
