# Curated by Paata Ivanisvili
"""Certificate for the reduced inequality of claim A3 (see blind_reconstruction_A.md, section A3, Step 6).

For 0.3 <= M <= 1.5, 0 <= x <= m <= 1, 0 <= s <= 2 sqrt 2 put
  D(M,x,s) = max(1, M, (1-x) r, x r, sqrt(1+(s-M)_+^2)),  r = sqrt(1+s^2),
  L = (2 pi/3) m^2/(1+m) + (1-m)(atan(s+M)-atan(s)) - I((1+m)M, x, M) + (pi/3)(D-1).
Claim: at every point D >= 3/2 or L > 0.
Every term is monotone in each variable, so a lower bound on a box is computed from corners.
I(T,x,M) <= lam*M + 2 int_0^x g(min(1, Bh(y)+lam)) dy for every lam >= 0, g(b) = atan(sqrt(1/b-1)) - sqrt(b(1-b)),
Bh = (4 pi/(3T)) b(y), b(y) = y-1.5y^2 for y <= y2, b(y2) for y >= y2, y2 = (1-x)/2 if x > 1/3 (y2 = x otherwise).
The integrand is convex in y, so the trapezoidal rule is an upper bound.  Double precision; all sums have < 200 terms of
size < 2, so rounding errors are < 1e-11; we require L > 1e-6.
"""
import numpy as np, sys, time
PI = np.pi
def g(b):
    b = np.clip(b, 1e-300, 1.0)
    return np.arctan(np.sqrt(1 / b - 1)) - np.sqrt(b * (1 - b))
LAM = (0.0, 0.05, 0.12, 0.25, 0.5)
Q = np.linspace(0, 1, 49) ** 2
def I_up(T, x, M):
    out = np.full(T.shape, np.inf)
    y2 = np.where(x > 1 / 3, (1 - x) / 2, x)
    c = 4 * PI / (3 * T)
    y = y2[:, None] * Q[None]                       # nodes on [0,y2]; constant integrand on [y2,x]
    by = c[:, None] * (y - 1.5 * y * y)
    dy = np.diff(y, axis=1)
    for lam in LAM:
        f = g(np.minimum(1.0, by + lam))
        tr = (0.5 * (f[:, 1:] + f[:, :-1]) * dy).sum(1) + (x - y2) * f[:, -1]
        out = np.minimum(out, lam * M + 2 * tr)
    return np.minimum(out, 2 * x * np.arctan(M / np.maximum(2 * x, 1e-300)))     # Jensen (and I <= 2x atan(M/2x))
def lower(b):
    M1, M2, x1, x2, m1, m2, s1, s2 = b.T
    r1 = np.sqrt(1 + s1 * s1)
    D = np.maximum.reduce([np.ones_like(M1), M1, (1 - x2) * r1, x1 * r1, np.sqrt(1 + np.maximum(0, s1 - M2) ** 2)])
    L = 2 * PI / 3 * m1 ** 2 / (1 + m1) + (1 - m2) * (np.arctan(s2 + M1) - np.arctan(s2)) - I_up((1 + m2) * M2, x2, M2) + PI / 3 * (D - 1)
    return L, D
def main():
    e = [np.linspace(.3, 1.5, 13), np.linspace(0, 1, 11), np.linspace(0, 1, 11), np.linspace(0, 2 * np.sqrt(2) + 1e-9, 15)]
    lo = np.stack(np.meshgrid(*[a[:-1] for a in e], indexing='ij'), -1).reshape(-1, 4)
    hi = np.stack(np.meshgrid(*[a[1:] for a in e], indexing='ij'), -1).reshape(-1, 4)
    B = np.empty((len(lo), 8)); B[:, ::2] = lo; B[:, 1::2] = hi
    wt = np.array([.5, 1.7, 1.3, .8]); tot = 0; level = 0; t0 = time.time(); worst = 9
    while len(B):
        B[:, 3] = np.minimum(B[:, 3], B[:, 5]); B[:, 4] = np.maximum(B[:, 4], B[:, 2])      # x2 <= m2, m1 >= x1
        B = B[(B[:, 2] <= B[:, 3]) & (B[:, 4] <= B[:, 5])]
        bad = []
        for k in range(0, len(B), 100000):
            C = B[k:k + 100000]; L, D = lower(C); ok = (L > 1e-6) | (D >= 1.5)
            if (L[ok & (D < 1.5)]).size: worst = min(worst, L[ok & (D < 1.5)].min())
            bad.append(C[~ok])
        tot += len(B); level += 1
        nb = np.concatenate(bad)
        print('level', level, 'boxes', len(B), 'undecided', len(nb), 'time %.0f' % (time.time() - t0), flush=True)
        if len(nb) == 0: break
        w = (nb[:, 1::2] - nb[:, ::2]) * wt; j = w.argmax(1); i = np.arange(len(nb))
        if (w[i, j]).min() < 1e-4: print('stuck near', nb[w[i, j].argmin()]); sys.exit(1)
        mid = .5 * (nb[i, 2 * j] + nb[i, 2 * j + 1]); a = nb.copy(); c = nb.copy(); a[i, 2 * j + 1] = mid; c[i, 2 * j] = mid
        B = np.concatenate([a, c])
    print('CERTIFIED: all boxes satisfy D >= 1.5 or L > 1e-6; boxes evaluated:', tot)
main()
