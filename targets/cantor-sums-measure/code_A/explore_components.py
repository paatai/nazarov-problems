"""Exploration (evidence only): interval components of level-(n,m) outer approximations of
S(rho) = C_a + rho*C_b.  S(rho) is contained in the union U_{n,m}(rho) of the 2^(n+m) intervals
f_u[0,1] + rho*g_v[0,1]; components of U that persist as (n,m) grow indicate intervals of S(rho).

usage: python explore_components.py a b rho n m [minlen]
"""
import sys
import numpy as np


def translations(r, depth):
    t = np.zeros(1)
    for j in range(depth):
        t = np.concatenate([t, t + (1 - r) * r ** j])
    return t


def components(a, b, rho, n, m):
    ta = translations(a, n)
    tb = rho * translations(b, m)
    L = a ** n + rho * b ** m
    # all pairwise sums, sorted
    s = (ta[:, None] + tb[None, :]).ravel()
    s.sort()
    # merge intervals [s, s+L]
    gaps = np.diff(s) > L
    starts = np.concatenate([[s[0]], s[1:][gaps]])
    ends = np.concatenate([s[:-1][gaps] + L, [s[-1] + L]])
    return starts, ends, L


def main():
    a, b, rho = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
    n, m = int(sys.argv[4]), int(sys.argv[5])
    minlen = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-3
    st, en, L = components(a, b, rho, n, m)
    ln = en - st
    print(f"a={a} b={b} rho={rho} n={n} m={m} piece={L:.3e} #components={len(st)} total={ln.sum():.6f}")
    idx = np.argsort(-ln)
    big = [(st[i], en[i], ln[i]) for i in idx if ln[i] >= minlen]
    big.sort()
    for s0, e0, l0 in big:
        print(f"  [{s0:.7f}, {e0:.7f}]  len={l0:.7f}")
    print(f"  total length of components >= {minlen}: {sum(x[2] for x in big):.6f}")


if __name__ == "__main__":
    main()
