"""Check of Proposition 6.1's formula T^(n)1(x) = sum_{k<n} eps_{x|k}(F(sigma^k x)) with the twist convention of
section 1 (eps_L(z) = w^-3 z, or w^-3 conj(z) for reflections), on an IFS with irrational rotations and a reflection.
At level L the identity is exact if F(sigma^k x) is discretised at level L-k, so the discrepancy is rounding only."""
import numpy as np
from ssc_tools import KZ, apply_map, word_map, fixed_point

r = 1 / 7
zeta = np.exp(1j * np.pi / 3)
ifs = [(r * np.exp(1j * 1.0), 0j, False)]
for k in range(6):
    a = r * np.exp(1j * np.sqrt(2) * (k + 1))
    ifs.append((a, (1 - r) * zeta**k, k == 2))


def eps(word, val):
    a, _, refl = word_map(ifs, word)
    om = a / abs(a)
    return om**-3 * (np.conj(val) if refl else val)


def level_points(L, x0, first_excl=None):
    """points S_w(x0), |w| = L, weights r_w; optionally drop words starting with first_excl."""
    pts, wts, words = [x0], [1.0], [()]
    for _ in range(L):
        pts, wts, words = ([apply_map(m, p) for p in pts for m in ifs],
                           [abs(m[0]) * w for w in wts for m in ifs],
                           [(j,) + w for w in words for j in range(len(ifs))])
    return np.array(pts), np.array(wts), words


x0 = fixed_point(ifs[0])
rng = np.random.default_rng(1)
out, codes = [], []
L = 5
P, W, WORDS = level_points(L, x0)
for trial in range(4):
    code = tuple(int(c) for c in rng.integers(0, 7, size=L + 3))
    codes.append(code)
    x = apply_map(word_map(ifs, code), x0)
    for n in range(1, L + 1):
        mask = np.array([w[:n] != code[:n] for w in WORDS])
        lhs = np.sum(W[mask] * KZ(x - P[mask]))
        rhs = 0j
        for k in range(n):
            y = apply_map(word_map(ifs, code[k:]), x0)
            p, w, ws = level_points(L - k, x0)
            m = np.array([len(s) == 0 or s[0] != code[k] for s in ws])
            rhs += eps(code[:k], np.sum(w[m] * KZ(y - p[m])))
        out.append((trial, n, abs(lhs), abs(lhs - rhs)))

with open("twisted_sum_identity_check.txt", "w") as f:
    f.write("IFS: centre map rotated by 1 rad; six vertex maps rotated by sqrt2*(k+1) rad, map 3 a reflection; r = 1/7\n")
    for t, c in enumerate(codes):
        f.write(f"trial {t}: coding of x = {''.join(map(str, c))}\n")
    f.write("trial n |T^(n)1(x)| |direct - twisted Birkhoff sum|\n")
    for t, n, a, d in out:
        f.write(f"{t} {n} {a:.6f} {d:.2e}\n")
    f.write(f"max discrepancy {max(d for *_, d in out):.2e}\n")
print(open("twisted_sum_identity_check.txt").read())
