"""Numerical search (float, evidence only) for a self-covering family of interval unions F(rho) inside
S(rho) = C_a + rho*C_b, rho in a fundamental range [lo, hi].

Moves: c = (n, m, u, v), |u| = n, |v| = m, (n, m) != (0, 0):  S(rho) contains
    a^n S(rho') + t_u + rho*s_v,   rho' = rho*b^m/a^n,
t_u = (1-a) sum_j u_j a^j, s_v = (1-b) sum_j v_j b^j.
Iteration (greatest fixed point with erosion delta):
    F_{k+1}(rho_i) = F_k(rho_i) ∩ U_c [a^n erode(F_k(rho_j(c)), e_c) + t_u + rho_i s_v]
where rho_j(c) is the grid point nearest to rho', e_c = |rho' - rho_j| + delta (positions of S move with speed <= 1 in rho).

usage: python gfp.py a b lo hi N iters delta [maxdepth]
"""
import sys
import json
import numpy as np


def merge(st, en):
    if len(st) == 0:
        return st, en
    o = np.argsort(st, kind="mergesort")
    st, en = st[o], en[o]
    run = np.maximum.accumulate(en)
    brk = st[1:] > run[:-1]
    return np.concatenate([[st[0]], st[1:][brk]]), np.concatenate([run[:-1][brk], [run[-1]]])


def intersect(s1, e1, s2, e2):
    if len(s1) == 0 or len(s2) == 0:
        return np.zeros(0), np.zeros(0)
    pts = np.concatenate([s1, e1, s2, e2])
    d = np.concatenate([np.ones(len(s1)), -np.ones(len(e1)), np.ones(len(s2)), -np.ones(len(e2))])
    # at equal coordinates process starts before ends (closed intervals)
    o = np.lexsort((-d, pts))
    pts, d = pts[o], d[o]
    c = np.cumsum(d)
    idx = np.nonzero(c == 2)[0]
    st = pts[idx]
    en = pts[idx + 1]
    keep = en > st
    return st[keep], en[keep]


def translations(r, depth):
    t = np.zeros(1)
    for j in range(depth):
        t = np.concatenate([t, t + (1 - r) * r ** j])
    return t


def run(a, b, lo, hi, N, iters, delta, maxdepth=2, verbose=True):
    lr = np.linspace(np.log(lo), np.log(hi), N)
    rho = np.exp(lr)
    dl = lr[1] - lr[0]
    moves = [(n, m) for n in range(maxdepth + 1) for m in range(maxdepth + 1) if (n, m) != (0, 0)]
    TA = {n: translations(a, n) for n in range(maxdepth + 1)}
    TB = {m: translations(b, m) for m in range(maxdepth + 1)}
    F = [(np.array([0.0]), np.array([1.0 + r])) for r in rho]
    hist = []
    for it in range(iters):
        newF = []
        changed = 0.0
        for i, r in enumerate(rho):
            S_all, E_all = [], []
            for (n, m) in moves:
                rp = r * b ** m / a ** n
                if rp < lo or rp > hi:
                    continue
                j = int(round((np.log(rp) - lr[0]) / dl))
                j = min(max(j, 0), N - 1)
                e = abs(rp - rho[j]) + delta
                s, t = F[j]
                s2, t2 = s + e, t - e
                k = t2 > s2
                if not k.any():
                    continue
                s2, t2 = a ** n * s2[k], a ** n * t2[k]
                sh = (TA[n][:, None] + r * TB[m][None, :]).ravel()
                S_all.append((sh[:, None] + s2[None, :]).ravel())
                E_all.append((sh[:, None] + t2[None, :]).ravel())
            if S_all:
                us, ue = merge(np.concatenate(S_all), np.concatenate(E_all))
                ns, ne = intersect(F[i][0], F[i][1], us, ue)
            else:
                ns, ne = np.zeros(0), np.zeros(0)
            changed += (F[i][1] - F[i][0]).sum() - (ne - ns).sum()
            newF.append((ns, ne))
        F = newF
        tot = np.array([(t - s).sum() for s, t in F])
        mx = np.array([(t - s).max() if len(s) else 0.0 for s, t in F])
        hist.append(dict(it=it, changed=float(changed), min_total=float(tot.min()), min_maxcomp=float(mx.min()),
                         mean_total=float(tot.mean())))
        if verbose:
            print(f"it {it}: removed {changed:.3e}; total length min {tot.min():.5f} mean {tot.mean():.5f}; "
                  f"longest comp min over rho {mx.min():.3e}", flush=True)
        if changed < 1e-13:
            break
    return rho, F, hist


if __name__ == "__main__":
    a, b = float(eval(sys.argv[1])), float(eval(sys.argv[2]))
    lo, hi = float(eval(sys.argv[3])), float(eval(sys.argv[4]))
    N, iters, delta = int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7])
    md = int(sys.argv[8]) if len(sys.argv) > 8 else 2
    rho, F, hist = run(a, b, lo, hi, N, iters, delta, md)
    i1 = int(np.argmin(abs(rho - 1.0)))
    s, t = F[i1]
    print("rho ~ 1:", rho[i1], "components:", len(s), "total", (t - s).sum())
    big = np.argsort(-(t - s))[:10]
    for k in sorted(big):
        print(f"   [{s[k]:.6f}, {t[k]:.6f}] len {t[k]-s[k]:.3e}")
