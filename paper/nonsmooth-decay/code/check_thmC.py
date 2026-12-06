"""Numerical evidence for Theorem C (Section 5) of the paper, on a truncation.

A = diag(2^-n), n = 0, 1, 2, ...; the modes n >= 1 are split as N_j = {2^(j-1)(2i-1) : i >= 1}; the mode n in N_j
has its shell [t_j - 2^(1-n), t_j - 2^-n] to the left of the point t_j of a dense sequence in (1,2):
  x(t) = a e^-t e_0 + sum_j Lam_j sum_{n in N_j} 2^-n Z(2^n (t - t_j) + 2) e_n,  Lam_j = 2^-j Lam,
  Lam = gamma0 a e^-2 / m1.
The paper proves: chord ratio <= gamma0 / sqrt 3; ||x(t)|| <= (1 + 1/6) a e^-t; and the left increments at t_j satisfy
||x(t_j - h) - x(t_j)|| >= Lam_j J e^-2 h sqrt(#{n in N_j : 2^-n >= h}).
Truncation: modes n <= 48 and the first six points t_j = 3/2, 5/4, 7/4, 9/8, 11/8, 13/8.  Evidence only.
Run:  python3 check_thmC.py > check_thmC_output.txt
"""
import numpy as np

from bump import J, Response, m1, psi

rng = np.random.default_rng(7)
R = Response(1.0)
a = 0.5
NMAX = 48
tj = {1: 1.5, 2: 1.25, 3: 1.75, 4: 1.125, 5: 1.375, 6: 1.625}
modes, owner = [], []
for n in range(1, NMAX + 1):
    j = (n & -n).bit_length()          # n in N_j  <=>  2^(j-1) || n
    if j in tj:
        modes.append(n)
        owner.append(j)
modes = np.array(modes)
owner = np.array(owner)
alpha = 2.0 ** (-modes)
centre = np.array([tj[j] for j in owner])

def theta(t):
    return (np.asarray(t, dtype=float)[:, None] - centre[None, :]) / alpha[None, :] + 2.0


for gamma0 in [0.25, 1.0]:
    Lam = gamma0 * a * np.exp(-2.0) / m1
    Lamj = Lam * 2.0 ** (-owner.astype(float))
    print(f"=== gamma0 = {gamma0}: Lam = {Lam:.6e}, {len(modes)} modes n <= {NMAX} attached to t_1..t_6 ===")

    def x(t):
        return np.hstack([a * np.exp(-np.asarray(t))[:, None], Lamj[None, :] * alpha[None, :] * R.Z(theta(t))])

    def g(t):
        return np.hstack([np.zeros((len(t), 1)), Lamj[None, :] * alpha[None, :] * psi(theta(t))])

    def xdiff(s, t):
        d0 = -a * np.exp(-s) * np.expm1(-(t - s))
        return np.hstack([d0[:, None], Lamj[None, :] * alpha[None, :] * R.diff(theta(s), theta(t))])

    pts = [rng.uniform(0, 3, 30000)]
    for c in tj.values():
        pts.append(c - 2.0 ** (-rng.uniform(0, 44, 8000)))
        pts.append(c + 2.0 ** (-rng.uniform(0, 44, 3000)))
    pts = np.concatenate(pts)
    s = rng.choice(pts, 150000)
    t = rng.choice(pts, 150000)
    lo, hi = np.minimum(s, t), np.maximum(s, t)
    keep = hi - lo > 1e-15
    lo, hi = lo[keep], hi[keep]
    ratio = np.linalg.norm(g(lo) - g(hi), axis=1) / np.linalg.norm(xdiff(lo, hi), axis=1)
    print(f"max chord ratio over {len(lo)} pairs: {ratio.max():.6f}   (proved bound gamma0/sqrt 3 = {gamma0 / np.sqrt(3):.6f})")

    tt = np.concatenate([np.linspace(0, 6, 60001)] + [c - 2.0 ** (-np.arange(1, 45)) for c in tj.values()])
    print(f"max ||x(t)|| e^t = {(np.linalg.norm(x(tt), axis=1) * np.exp(tt)).max():.6f}   "
          f"(proved bound (7/6) a = {7 * a / 6:.6f})")
    for j in [1, 2, 3]:
        c = tj[j]
        print(f"  left increments at t_{j} = {c}:  h, ||x(t_j-h)-x(t_j)||/h, shell part/h, Lam_j J e^-2 sqrt(#)")
        for k in [2, 6, 10, 14, 18, 22, 26, 30, 34, 38, 42]:
            hh = 2.0 ** (-k)
            d = xdiff(np.array([c - hh]), np.array([c]))
            cnt = int(np.sum((owner == j) & (alpha >= hh)))
            lb = Lam * 2.0 ** (-j) * J * np.exp(-2) * np.sqrt(cnt)
            print(f"    2^-{k:<3d} {np.linalg.norm(d) / hh:.6e}   {np.linalg.norm(d[0, 1:]) / hh:.6e}   {lb:.6e}"
                  f"{'   ok' if np.linalg.norm(d) / hh >= lb else '   VIOLATED'}")
    print()
