# Curated by Paata Ivanisvili
"""Checks for blind_reconstruction_A5.md (floating point, evidence only).
(1) identities (1.2): t d/dt log alpha = tr B_t - s and D R_t = alpha (I-B_t)/t, against finite differences, random measures in R^2 and R^3.
(2) a digit set in R^2 with a line-like block of scales above a square-like block above a line-like block: eigenvalues of B_t(x), relative size of R_t(x),
    and the local growth exponent of nu(B(x,t)).  Going down in scale, a direction appears at j=5-7 (line -> square); there |R_t|/alpha is not small.
    A direction disappears at j=9-9.5 (square -> line); there R_t = 0 by symmetry and one eigenvalue is neither 0 nor 1.  Both agree with the proof, which
    uses only the number of eigenvalues near 1 at scales where R_t is small, and claims nothing about the other eigenvalues.
"""
import numpy as np
from energy_vs_square import phi, digit_set
rng = np.random.default_rng(0)


def psi(u): h = 1e-5; return -u * (phi(u + h) - phi(u - h)) / (2 * h)


def quantities(P, w, x, t, s):
    D = x - P; r = np.linalg.norm(D, axis=1); f = phi(r / t) * w; m = f.sum(); e = D / np.maximum(r, 1e-300)[:, None]
    return m / t ** s, (f[:, None] * D).sum(0) / t ** (s + 1), np.einsum('i,ij,ik->jk', psi(r / t) * w, e, e) / m


e1 = e2 = 0
for d in (2, 3):
    for _ in range(20):
        P = rng.normal(size=(400, d)); w = rng.uniform(0, 1, 400); x = rng.normal(size=d) * .5; t = rng.uniform(.5, 1.5); s = rng.uniform(.2, d - .1); al, R, B = quantities(P, w, x, t, s); h = 1e-5
        e1 = max(e1, abs((np.log(quantities(P, w, x, t * (1 + h), s)[0]) - np.log(quantities(P, w, x, t * (1 - h), s)[0])) / (2 * h) - (np.trace(B) - s)))
        J = np.array([(quantities(P, w, x + h * v, t, s)[1] - quantities(P, w, x - h * v, t, s)[1]) / (2 * h) for v in np.eye(d)]).T; e2 = max(e2, np.abs(J - al / t * (np.eye(d) - B)).max())
print("identities (1.2): largest errors %.1e, %.1e" % (e1, e2))
P = digit_set([1] * 5 + [2] * 4 + [1] * 3, 2); w = np.full(len(P), 1 / len(P)); idx = rng.choice(len(P), 60, replace=False); s = 1.5
print("scale 2^-j: medians over 60 points of |R_t|/alpha, eigenvalues of B_t, growth exponent tr B_t (blocks: j=1-5 line, 6-9 square, 10-12 line)")
for j in np.arange(.5, 12, .5):
    q = [quantities(P, w, P[i], 2. ** -j, s) for i in idx]; ev = np.array([np.linalg.eigvalsh(b[2]) for b in q])
    print("  j=%4.1f  |R|/alpha %.3f   eigenvalues %.2f %.2f   exponent %.2f" % (j, np.median([np.linalg.norm(b[1]) / b[0] for b in q]), np.median(ev[:, 0]), np.median(ev[:, 1]), np.median(ev.sum(1))))
