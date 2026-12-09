"""Paper audit 2: own high-precision spot check of the chord defect D = ell_K - ell_{R_{pi/2} K} (mpmath).

Method (different from Sections 6.3 and 6.4 of the paper): the tangent lengths themselves are the unknowns.
By Lemma 2.1, x(theta, s) has modulus sqrt(1+s^2) and polar angle theta - arctan(s), so
  r_K(theta)      is the root s > 0 of  rho(theta - arctan s)^2 - 1 - s^2 = 0,
  rt_K(theta)     is the root s > 0 of  rho(theta + arctan s)^2 - 1 - s^2 = 0,
and ell_{R_{pi/2}K}(theta) is computed from the rotated body itself, rho_R(phi) = rho(phi - pi/2), with no symmetry
identity. rho is summed term by term with mpmath cos/sin. Newton's method from a float start; the residual and the
last Newton step are printed. Not a proof: a point check of the bounds of Theorem D.
Usage: python3 spot_check.py DATAFILE M dps n_random seed n_grid [theta ...]
  n_grid points (i + 1/2) pi / (4 n_grid) on [0, pi/4] are evaluated besides n_random uniform points on [0, 2 pi).
"""
import random
import sys
import time

import mpmath as mp

path, M, dps, nrand, seed, ngrid = (sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]),
                                    int(sys.argv[5]), int(sys.argv[6]))
extra = sys.argv[7:]
mp.mp.dps = dps
C = []
for line in open(path):
    if line.strip() and not line.startswith("#"):
        k, v = line.split()
        C.append((int(k), mp.mpf(v)))
assert max(k for k, _ in C) == M


def rho_d(phi, shift=0):
    p = phi - shift
    r = mp.mpf(0)
    d = mp.mpf(0)
    for k, c in C:
        r += c * mp.cos(k * p)
        d -= c * k * mp.sin(k * p)
    return r, d


def tangent_length(theta, side, shift):
    # side = -1: r_K (polar angle theta - arctan s); side = +1: rt_K (polar angle theta + arctan s)
    s = mp.sqrt(C[0][1] ** 2 - 1)
    step = mp.mpf(1)
    for it in range(200):
        phi = theta + side * mp.atan(s)
        r, d = rho_d(phi, shift)
        F = r * r - 1 - s * s
        dF = 2 * r * d * side / (1 + s * s) - 2 * s
        step = F / dF
        s -= step
        if abs(step) < mp.mpf(10) ** (-(dps - 8)):
            break
    phi = theta + side * mp.atan(s)
    r, _ = rho_d(phi, shift)
    return s, abs(r * r - 1 - s * s), abs(step)


def ell(theta, shift):
    a, ra, sa = tangent_length(theta, -1, shift)
    b, rb, sb = tangent_length(theta, +1, shift)
    assert a > 0 and b > 0
    return a + b, max(ra, rb), max(sa, sb)


def D(theta):
    e1, r1, s1 = ell(theta, mp.mpf(0))
    e2, r2, s2 = ell(theta, mp.pi / 2)
    return e1 - e2, max(r1, r2), max(s1, s2)


t0 = time.time()
print(f"# spot_check.py file={path} M={M} dps={dps} n_random={nrand} seed={seed} n_grid={ngrid} mpmath {mp.__version__}")
gap = rho_d(mp.mpf(0))[0] - rho_d(mp.pi / 2)[0]
print(f"rho(0) - rho(pi/2) = {mp.nstr(gap, 25)}")
with mp.workdps(30):
    vals = []
    for i in range(2000):
        phi = mp.pi / 2 * mp.mpf(i) / 1999
        r = sum(c * mp.cos(k * phi) for k, c in C)
        r1 = -sum(c * k * mp.sin(k * phi) for k, c in C)
        r2 = -sum(c * k * k * mp.cos(k * phi) for k, c in C)
        vals.append((r, r * r + 2 * r1 * r1 - r * r2))
    print(f"sampled on 2000 points of [0, pi/2] (30 digits): min rho = {mp.nstr(min(v[0] for v in vals), 10)}, "
          f"max rho = {mp.nstr(max(v[0] for v in vals), 10)}, min kappa~ = {mp.nstr(min(v[1] for v in vals), 8)}")
    if M == 256:
        pts = [(k, mp.log(abs(c))) for k, c in C if 128 <= k <= 256 and c != 0]
        n = len(pts)
        mk = sum(k for k, _ in pts) / n
        ml = sum(l for _, l in pts) / n
        slope = sum((k - mk) * (l - ml) for k, l in pts) / sum((k - mk) ** 2 for k, _ in pts)
        print(f"least-squares slope of log|c_k| over 128 <= k <= 256 ({n} coefficients): {mp.nstr(slope, 5)}")

rng = random.Random(seed)
thetas = [("node", mp.mpf(x)) for x in extra]
thetas += [("grid", (mp.mpf(i) + mp.mpf(1) / 2) * mp.pi / (4 * ngrid)) for i in range(ngrid)]
thetas += [("random", mp.mpf(rng.random()) * 2 * mp.pi) for _ in range(nrand)]
mx = {"node": mp.mpf(0), "grid": mp.mpf(0), "random": mp.mpf(0)}
worst_res = mp.mpf(0)
worst_step = mp.mpf(0)
for kind, th in thetas:
    d, res, st = D(th)
    worst_res = max(worst_res, res)
    worst_step = max(worst_step, st)
    mx[kind] = max(mx[kind], abs(d))
    if kind != "grid":
        print(f"{kind:6s} theta={mp.nstr(th, 18):>22s}  D={mp.nstr(d, 12):>20s}  residual={mp.nstr(res, 3)}  step={mp.nstr(st, 3)}")
print(f"SUMMARY max|D|: nodes {mp.nstr(mx['node'], 10)}, grid({ngrid}) {mp.nstr(mx['grid'], 10)}, "
      f"random({nrand}) {mp.nstr(mx['random'], 10)}; worst residual {mp.nstr(worst_res, 3)}, "
      f"worst last Newton step {mp.nstr(worst_step, 3)}; time {time.time() - t0:.1f}s")
