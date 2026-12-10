"""[numerical] Conjecture S on a wider family of convex bodies of revolution:  Psi(IK) >= Psi(K),
Psi = vol(K) vol(K^o) / vol(B)^2.  Also records the ratio q = log Psi(IK) / log Psi(K)  (near the ball, Prop. 2.7 predicts
q <= mu_4^2 = ((n-1) P_4^{(n)}(0))^2: 0.5625 for n=3, 0.36 for n=4, 0.25 for n=5, 0.1837 for n=6; mu_4 = -3/(n+1)).
Ellipsoids are controls (Psi = 1 exactly) and measure the discretisation floor.
Run:  nice -n 10 python3 santalo_random.py   ->  santalo_random.txt, santalo_random.json
"""
import json
import numpy as np
from rev_tools import RevBody, jacobi_rule, ellipse, superellipse, cylinder, double_cone
from rev_iterate import random_convex, bumpy
from lyapunov_test import vol_ratio_terms, IK, band, N


def from_boundary(r, z):
    """Body of revolution from a closed convex meridian given in the quadrant r>=0, z>=0 (any order)."""
    psi = np.linspace(0, np.pi / 2, N)
    ang = np.arctan2(r, z)
    rad = np.hypot(r, z)
    o = np.argsort(ang)
    return RevBody(np.interp(psi, ang[o], rad[o]))


def capped_ball(t):
    """B^n cut by |z| <= t (polar discs, circular equator)."""
    psi = np.linspace(0, np.pi / 2, N)
    c = np.cos(psi)
    rho = np.where(c > t, t / np.maximum(c, 1e-300), 1.0)
    return RevBody(np.minimum(rho, 1.0))


def ice_cream(Z):
    """conv(B^n u {+-Z e_n}), Z > 1."""
    psi = np.linspace(0, np.pi / 2, N)
    a = np.arcsin(1 / Z)
    ts = np.linspace(0, a, 3000)
    r1, z1 = np.cos(ts), np.sin(ts)
    tz = np.linspace(0, 1, 3000)
    ra, za = np.cos(a), np.sin(a)
    r2, z2 = ra * (1 - tz), za + (Z - za) * tz
    return from_boundary(np.r_[r1, r2], np.r_[z1, z2])


def rounded_disc(b):
    """horizontal (n-1)-disc of radius 1 plus the ball of radius b."""
    t = np.linspace(0, np.pi / 2, 6000)
    x = np.linspace(0, 1, 6000)
    return from_boundary(np.r_[1 + b * np.cos(t), x], np.r_[b * np.sin(t), b + 0 * x])


def lens(c):
    """intersection of two balls: meridian = intersection of discs of radius 1+c centred at (-c,0),(c,0) (corners at poles)."""
    t = np.linspace(0, np.arccos(c / (1 + c)), 6000)
    return from_boundary((1 + c) * np.cos(t) - c, (1 + c) * np.sin(t))


if __name__ == "__main__":
    bodies = {f"ellipse_{a}": ellipse(1.0, a, N=N) for a in (0.3, 1.0, 3.0)}
    bodies.update({"cylinder": cylinder(N=N), "double_cone": double_cone(N=N)})
    bodies.update({f"superellipse_p{p}": superellipse(p, N=N) for p in (1.05, 1.5, 2.5, 4, 16)})
    bodies.update({f"capped_ball_{t}": capped_ball(t) for t in (0.2, 0.5, 0.8, 0.95)})
    bodies.update({f"ice_cream_{Z}": ice_cream(Z) for Z in (1.1, 1.5, 3.0)})
    bodies.update({f"rounded_disc_{b}": rounded_disc(b) for b in (0.1, 0.5, 2.0)})
    bodies.update({f"lens_{c}": lens(c) for c in (0.2, 1.0, 5.0)})
    bodies.update({f"bumpy_{e}_{k}": bumpy(e, k) for e, k in ((0.02, 2), (0.01, 3), (0.005, 5))})
    bodies.update({"band_1e-3_0.1": band(1e-3, 0.1)})
    bodies.update({f"random_{s}": random_convex(s) for s in range(8, 40)})
    out, lines = {}, []
    for n in (3.0, 4.0, 5.0, 6.0):
        rule = jacobi_rule(n, 300)
        worst_margin, worst_q = np.inf, -np.inf
        for name, K in bodies.items():
            pk = vol_ratio_terms(K, n)
            pl = vol_ratio_terms(IK(K, n, rule), n)
            q = np.log(pl) / np.log(pk) if pk < 1 - 1e-6 else float("nan")
            out[f"n={n} {name}"] = dict(Psi_K=pk, Psi_IK=pl, q=q)
            line = f"n={n} {name:20s} Psi(K)={pk:.7f} Psi(IK)={pl:.7f} margin={pl - pk:+.2e} q={q:.4f} {'OK' if pl >= pk - 1e-7 else 'FAIL'}"
            print(line, flush=True)
            lines.append(line)
            if not name.startswith("ellipse"):
                worst_margin = min(worst_margin, pl - pk)
                if np.isfinite(q):
                    worst_q = max(worst_q, q)
        s = f"n={n}: min margin (non-ellipsoids) = {worst_margin:+.3e}; max q = {worst_q:.4f}"
        print(s, flush=True)
        lines.append(s)
        json.dump(out, open("santalo_random.json", "w"), indent=1)
        open("santalo_random.txt", "w").write("\n".join(lines) + "\n")
