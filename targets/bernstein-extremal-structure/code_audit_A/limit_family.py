# Curated by Paata Ivanisvili
"""Hostile audit A (EVIDENCE ONLY): limits m -> infinity of the polynomials of type m+1 (extremal) and of type m
(prescribed error Estar), Richardson extrapolation in 1/m^2, own code (poly_structure.py).
Prints the extrapolated error, the alternation points y_k/pi, and v(x), u(x) at a few points.
Usage: python3 limit_family.py p_num p_den Estar|best m1 m2 m3 ...
"""
import sys
from mpmath import mp, mpf, sin, pi
from poly_structure import alternation, uv


def extrap(ms, vals):
    """polynomial extrapolation in 1/m^2 to 0 (Neville)."""
    x = [mpf(1) / m ** 2 for m in ms]
    T = list(vals)
    for k in range(1, len(T)):
        for i in range(len(T) - k):
            T[i] = (x[i] * T[i + 1] - x[i + k] * T[i]) / (x[i] - x[i + k])
    return T[0]


if __name__ == "__main__":
    num, den = int(sys.argv[1]), int(sys.argv[2])
    p = mpf(num) / den
    Estar = None if sys.argv[3] == "best" else mpf(sys.argv[3])
    ms = [int(a) for a in sys.argv[4:]]
    xs = [mpf(a) for a in ("0.5", "1", "2", "3", "5", "8", "10")]
    rows = []
    for m in ms:
        mp.dps = max(60, int(2.2 * m) + 30)
        S = alternation(p, m, Estar, tol=mpf(10) ** (-30))
        n = S['n']
        sig = [int(mp.sign(S['sg'] * (-1) ** k * S['r'][k])) for k in range(m + 1)]
        ys = [n * sin(S['ang'][k]) / pi for k in range(1, 8)]
        E = S['e'] * mpf(n) ** p
        fk = [S['r'][k] * mpf(n) ** (p - 2 * k) for k in range(5)]
        rows.append([E] + ys + [uv(S, x)[1] for x in xs] + [uv(S, x)[0] for x in xs] + fk)
        ok = S['delta'] < mpf(10) ** (-25)
        change = [k for k in range(1, m + 1) if sig[k] != sig[k - 1]]
        print(f"m={m}: converged {ok}, it {S['it']}, E*={mp.nstr(E,16)}, signs change at k={change}, y_k/pi =", " ".join(mp.nstr(y, 9) for y in ys[:5]))
    mp.dps = 40
    R = [extrap(ms, [r[i] for r in rows]) for i in range(len(rows[0]))]
    R1 = [extrap(ms[1:], [r[i] for r in rows[1:]]) for i in range(len(rows[0]))]
    q = len(xs)
    f = lambda a: " ".join(mp.nstr(t, 10) for t in a)
    print("extrapolated E*        :", mp.nstr(R[0], 16), " (last difference", mp.nstr(abs(R[0] - R1[0]), 2), ")")
    print("extrapolated y_k/pi    :", f(R[1:8]), "\n   last differences    :", " ".join(mp.nstr(abs(R[i] - R1[i]), 2) for i in range(1, 8)))
    print("x                      :", f(xs))
    print("v(x)                   :", f(R[8:8 + q]))
    print("u(x)                   :", f(R[8 + q:8 + 2 * q]))
    print("f_0,...,f_4            :", f(R[8 + 2 * q:]))
