"""Outer approximations of S(rho) = C_a + rho*C_b (evidence only).

U_{n,m}(rho) = union over |u|=n, |v|=m of f_u[0,1] + rho*g_v[0,1]  (contains S(rho), decreases to it).
Computed by merging after each digit, so deep levels are cheap when the union has few components.

usage: python outer.py a b rho n m [minlen]
"""
import sys
import numpy as np


def merge(st, en):
    o = np.argsort(st, kind="mergesort")
    st, en = st[o], en[o]
    run = np.maximum.accumulate(en)
    brk = st[1:] > run[:-1]
    s_out = np.concatenate([[st[0]], st[1:][brk]])
    e_out = np.concatenate([run[:-1][brk], [run[-1]]])
    return s_out, e_out


def outer(a, b, rho, n, m):
    # rho * (level-m intervals of C_b), each widened by a^n on the right
    tb = np.zeros(1)
    for j in range(m):
        tb = np.concatenate([tb, tb + (1 - b) * b ** j])
    st = rho * tb
    en = st + rho * b ** m + a ** n
    st, en = merge(st, en)
    for k in range(n - 1, -1, -1):
        sh = (1 - a) * a ** k
        st, en = merge(np.concatenate([st, st + sh]), np.concatenate([en, en + sh]))
    return st, en


def main():
    a, b, rho = float(eval(sys.argv[1])), float(eval(sys.argv[2])), float(eval(sys.argv[3]))
    n, m = int(sys.argv[4]), int(sys.argv[5])
    minlen = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-3
    st, en = outer(a, b, rho, n, m)
    ln = en - st
    print(f"a={a:.6g} b={b:.6g} rho={rho:.6g} n={n} m={m} ratio b^m rho/a^n={rho*b**m/a**n:.4f} "
          f"ncomp={len(st)} total={ln.sum():.9f} maxcomp={ln.max():.3e}")
    big = [(s0, e0) for s0, e0 in zip(st, en) if e0 - s0 >= minlen]
    for s0, e0 in big[:60]:
        print(f"  [{s0:.8f}, {e0:.8f}] len={e0-s0:.3e}")
    print(f"  #comp>={minlen}: {len(big)}  their total {sum(e0-s0 for s0,e0 in big):.6f}")


if __name__ == "__main__":
    main()
