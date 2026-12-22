# Curated by Paata Ivanisvili
# Independent check of Theorem E of constructor_A2.md (planar system f1(z)=l R_g z, f2(z)=l R_{-g} z + t, weights 1/2).
# (a) exact finite certificate: for even n take all words with n/2 letters 1 and n/2 letters 2; they are homotheties of
#     ratio l^n.  In the projection to e_0, e_0 orthogonal to (l R_g - 1) t, the words that differ by exchanging
#     12 <-> 21 at a time when S = #1-#2 = 0 have equal images.  Merging only these gives
#     sum of q-th powers of the merged weights * l^{-nT} = 1.  The count is done by a transfer recursion with
#     rational numbers (q integer).
# (b) floating point check that the images coincide for a random g, and that no other coincidences occur for small n.
from fractions import Fraction as F
from itertools import product
from math import log, sqrt, comb
import cmath, random

# (a) ---- renewal: a_k = sum over first-return blocks of length 2k of (block weight)^q * 2^{2k(q-1)} (tilted mass)
f = [F(0)] + [F(comb(2 * k, k), (2 * k - 1) * 4 ** k) for k in range(1, 60)]     # P(first return at 2k)
for q in (2, 3, 5):
    a = f[:]; a[1] = f[1] + F(2 ** q - 2, 4)         # the two blocks 12, 21 are merged: 2^q instead of 2
    u = [F(1)]
    for n in range(1, 60): u.append(sum(a[j] * u[n - j] for j in range(1, n + 1)))
    n0 = next(n for n in range(1, 60) if u[n] > 1)
    # z_q from 1 - sqrt(1-z^2) + (2^q-2)/4 z^2 = 1
    lo, hi = 0.0, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        if 1 - sqrt(1 - m * m) + (2 ** q - 2) / 4 * m * m < 1: lo = m
        else: hi = m
    lam = 0.25; s = log(2) / log(1 / lam)
    print(f"q={q}: certificate at word length {2*n0} (value {float(u[n0]):.6f} > 1, bound {s + log(float(u[n0])**(-1/(2*n0)))/((q-1)*log(1/lam)):.6f}); limit z_q^2={hi*hi:.9f}, bound for D_q^+ (lambda=1/4): {s - log(1/hi)/((q-1)*log(1/lam)):.6f} < {s}")
print("2 sqrt 2 - 2 =", 2 * sqrt(2) - 2)

# (b) ----
random.seed(5)
g = random.uniform(0.3, 1.2); lam = 0.25; t = 1 + 0j
b = (lam * cmath.exp(1j * g) - 1) * t; e = 1j * b / abs(b)                       # orthogonal direction
proj = lambda z: (z * e.conjugate()).real
f12 = lam * cmath.exp(1j * g) * t; f21 = t
print("projections of f1f2(0), f2f1(0):", proj(f12), proj(f21))
print("balanced words: the merging used in the text is a lower bound for the true multiplicities;")
for n in (2, 4, 6, 8, 10, 12):
    im = {}
    for w in product((1, 2), repeat=n):
        if w.count(1) != n // 2: continue
        z = 0; S = 0; l = 1.0
        for c in w:
            if c == 2: z += l * cmath.exp(1j * g * S) * t; S -= 1
            else: S += 1
            l *= lam
        im.setdefault(round(proj(z), 11), []).append(w)
    ok = True; used = 0
    for v in im.values():
        for w in v:
            S = 0; c2 = 0; last = 0
            for i, c in enumerate(w):
                S += 1 if c == 1 else -1
                if S == 0:
                    c2 += (i + 1 - last == 2); last = i + 1
            ok &= (2 ** c2 <= len(v)); used += 2 ** c2
    true = sum(len(v) ** 2 for v in im.values())
    print(f"n={n:2d}: {comb(n, n//2):4d} balanced words, {len(im):4d} distinct images; sum of squared multiplicities: used {used}, true {true}; claimed merging never exceeds the true one: {ok}; bound from the true count at this level (q=2, lambda=1/4): {0.5 - log(true / 2 ** n) / n / log(4):.4f}")
