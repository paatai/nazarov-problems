"""[numerical] End-to-end check of the inequality behind Theorem C1, on convex bodies that are NOT (BP5) solutions.

For a doubly symmetric convex meridian with R = Z = 1 and J_k[f](1) = int_0^1 f (1-z^2)^(k-1) dz = 0 (f = rho(arccos z)^(n-1) - 1),
Lemma 1.2 + Lemma 2.2 give
        S^-_(0,1)( beta_k s^(2k-1) (1/H(s) - 1) )  =  S^-_Q(h - 1)  =  S^-_Q(rho - 1)  >=  S^-_(0,1)( J_k[f] ) + 1,
so the (BP5) identity J_k[f] = beta_k s^(2k-1)(1/H - 1) must fail whenever the counts are finite.

Bodies: h(alpha) = c0 + sum_j c_j cos(2 j alpha) (alpha = normal angle from the axis), h(0) = h(pi/2) = 1, h + h'' > 0.
The boundary is parametrised EXACTLY by x(alpha) = h n + h' n' (n = (sin a, cos a)); rho and psi = polar angle from the axis are
read off x(alpha). All integrals in z use one trapezoid rule on the exact nodes z(alpha_i) (1.6e5 nodes), and the moment
constraint is solved in the same discretisation, so J_k(1) = 0 to rounding. Reported separately: S(h-1), S(rho-1), S(J_k).
Run: nice -n 10 python3 test_endtoend.py   (writes test_endtoend.txt)
"""
import numpy as np
from math import comb
from scipy.optimize import brentq

rng = np.random.default_rng(2026)
A = np.linspace(0, np.pi / 2, 160001)


def S(v, tol):
    s = np.sign(np.where(np.abs(v) < tol, 0, v)); s = s[s != 0]
    return int(np.sum(s[1:] != s[:-1])) if len(s) else 0


def random_par():
    j = np.arange(1, 7)
    c = rng.normal(size=6) / j ** 2.5
    odd = j % 2 == 1
    c[odd] -= c[odd].mean()                                  # h(0) = h(pi/2)  <=>  sum_{j odd} c_j = 0
    lam = rng.uniform(0.2, 0.95) / max(1e-9, np.sum(np.abs(c) * (4 * j ** 2 - 1)))
    return lam * c, j


def hfun(par, a, d=0):
    c, j = par
    c0 = 1 - c.sum()                                         # h(0) = 1
    C = np.cos(2 * np.outer(a, j)); Sn = np.sin(2 * np.outer(a, j))
    if d == 0:
        return c0 + C @ c
    if d == 1:
        return -Sn @ (2 * j * c)
    return -C @ (4 * j ** 2 * c)


def geometry(par):
    h, hp = hfun(par, A), hfun(par, A, 1)
    X = h * np.sin(A) + hp * np.cos(A); Y = h * np.cos(A) - hp * np.sin(A)
    rho = np.hypot(X, Y); psi = np.arctan2(X, Y)
    return h, rho, psi


def Jk_and_moment(rho, psi, k, n, s_eval):
    z = np.cos(psi)[::-1]; f = (rho ** (n - 1) - 1)[::-1]     # z increasing from 0 to 1
    dz = np.diff(z)
    cums = []
    for i in range(k):
        g = f * z ** (2 * i)
        cums.append(np.concatenate([[0], np.cumsum(0.5 * (g[1:] + g[:-1]) * dz)]))
    def J(s):
        out = np.zeros_like(s)
        for i in range(k):
            out += comb(k - 1, i) * (-1) ** i * s ** (2 * (k - 1 - i)) * np.interp(s, z, cums[i])
        return out
    return J(s_eval), J(np.array([1.0]))[0]


out = []
for k in (1, 2):
    n = 2 * k + 2
    beta = 1.0 if k == 1 else 2.0 / 3.0
    sg = np.linspace(0, 1, 20001)[1:-1]
    ok = viol_G = viol_R = viol_total = tried = 0
    hist = {}
    while ok < 150 and tried < 4000:
        tried += 1
        pa, pb = random_par(), random_par()
        if min(np.min(hfun(p, A) + hfun(p, A, 2)) for p in (pa, pb)) <= 0.02:
            continue
        mix = lambda t: ((1 - t) * pa[0] + t * pb[0], pa[1])
        mom = lambda t: Jk_and_moment(*geometry(mix(t))[1:], k, n, np.array([0.5]))[1]
        ma, mb = mom(0.0), mom(1.0)
        if ma * mb >= 0:
            continue
        t0 = brentq(mom, 0, 1, xtol=1e-15, rtol=1e-15)
        par = mix(t0)
        h, rho, psi = geometry(par)
        if np.any(np.diff(psi) <= 0):
            continue
        Jv, J1 = Jk_and_moment(rho, psi, k, n, sg)
        H = hfun(par, np.arcsin(sg))
        side = beta * sg ** (2 * k - 1) * (1 / H - 1)
        sh = S(h[1:-1] - 1, 1e-13); sr = S(rho[1:-1] - 1, 1e-13); sJ = S(Jv, 1e-12); ss = S(side, 1e-13)
        hist[(sh, sr, sJ)] = hist.get((sh, sr, sJ), 0) + 1
        ok += 1
        viol_G += sh != sr
        viol_R += sr < sJ + 1
        viol_total += ss < sJ + 1
        if sh != sr or sr < sJ + 1:
            out.append(f"  k={k}: S(h-1)={sh} S(rho-1)={sr} S(J_k)={sJ} S(support side)={ss}  J_k(1)={J1:.1e} "
                       f"min|rho-1| interior={np.min(np.abs(rho[100:-100]-1)):.1e}")
            print(out[-1], flush=True)
    line = (f"k={k} (n={n}): {ok} random convex bodies with R=Z=1, J_k[f](1)=0 (not solutions). "
            f"Lemma 1.2 mismatches S(h-1)!=S(rho-1): {viol_G}; Rolle violations S(rho-1)<S(J_k)+1: {viol_R}; "
            f"end-to-end violations S(support side)<S(J_k)+1: {viol_total}. (S(h-1),S(rho-1),S(J_k)) histogram: "
            f"{dict(sorted(hist.items()))}")
    out.append(line); print(line, flush=True)
open("test_endtoend.txt", "w").write("\n".join(out) + "\n")
