"""Audit 2 (v3): independent outward-rounded enclosure of xi_1, xi_2, xi_3 (Lemma 5.8), from the formulas printed in
main.tex Section 5.5 (transcribed here; symbolic_checks.py checks them against the definition Xi = -1/(P S^3)).

Differences from code/constants_c4.py: the expressions are the paper's printed ones, not re-derived; arccos C+ is
enclosed by bisection with the interval cosine; P is split into 2 cells and alpha into 1000; all sums are interval
sums, and interval endpoints are converted to mpf only at equal precision (exact).
"""
import sympy as sp
from mpmath import iv, mpf, mp

iv.dps = 30
mp.dps = 30
assert iv.prec == mp.prec

P, P1, P2, S, C, U, V = sp.symbols('P P1 P2 S C U V', real=True)
xi_t = P1 / (P ** 2 * S ** 3) + P1 * U / (P ** 3 * S ** 4) + 3 * C * U / (P ** 2 * S ** 5)
xi_uu = (P * S ** 2 * P2 - 3 * S ** 2 * P1 ** 2 - 10 * P * C * S * P1 - 3 * P ** 2 * (S ** 2 + 5 * C ** 2)) / (P ** 5 * S ** 7)
num_tt = (-3 * S ** 2 * P1 ** 2 * U ** 2 - 6 * P * S ** 3 * P1 ** 2 * U - 3 * P ** 2 * S ** 4 * P1 ** 2
          - 10 * P * C * S * P1 * U ** 2 - 12 * P ** 2 * C * S ** 2 * P1 * U + P ** 2 * S ** 3 * P1 * V
          - 3 * P ** 3 * C * S ** 3 * P1
          + P * S ** 2 * P2 * U ** 2 + 2 * P ** 2 * S ** 3 * P2 * U + P ** 3 * S ** 4 * P2
          - 3 * P ** 2 * (5 * C ** 2 + S ** 2) * U ** 2 + 3 * P ** 3 * C * S ** 2 * V)
den_tt = P ** 5 * S ** 7


def to_fn(expr, args):
    """a Python function evaluating expr with +, -, *, /, ** only and integer constants (so exact on iv inputs)."""
    src = sp.sstr(expr)
    assert '.' not in src and 'sqrt' not in src and 'Rational' not in src, src
    words = src
    for ch in '*/()+-':
        words = words.replace(ch, ' ')
    for w in words.split():
        assert w.isdigit() or w in {'P', 'P1', 'P2', 'S', 'C'}, (w, src)
    return eval('lambda %s: %s' % (', '.join(map(str, args)), src), {})


def lower(x):
    return mpf(x.a)


def upper(x):
    return mpf(x.b)


def enclose_acos(x):
    """[a, b] with a <= arccos(max x) and b >= arccos(min x), for an interval x inside (0, 1)."""
    a, b = mpf(0), mpf(2)
    assert upper(iv.cos(iv.mpf(b))) < lower(x)
    for _ in range(110):
        m = (a + b) / 2
        cm = iv.cos(iv.mpf(m))
        if lower(cm) > upper(x):
            a = m
        elif upper(cm) < lower(x):
            b = m
        else:
            break
    return a, b


def run(lam0):
    eta = iv.mpf('0.01')
    lam = iv.mpf(lam0)
    Cp = lam * (1 + eta) + eta
    a_lo, a_hi = enclose_acos(Cp)
    A_lo = a_lo
    A_hi = upper(iv.pi - iv.mpf(a_lo))
    S_minus_lo = lower(iv.sqrt(1 - iv.mpf(upper(Cp)) ** 2))
    NA, NP = 1000, 2
    ends = [A_lo + (A_hi - A_lo) * i / NA for i in range(NA + 1)]
    ends[0], ends[-1] = A_lo, A_hi
    assert all(ends[i] < ends[i + 1] for i in range(NA))
    cellsA = [iv.mpf([ends[i], ends[i + 1]]) for i in range(NA)]
    p_lo, p_hi = lower(1 - eta), upper(1 + eta)
    pends = [p_lo + (p_hi - p_lo) * j / NP for j in range(NP + 1)]
    pends[0], pends[-1] = p_lo, p_hi
    cellsP = [iv.mpf([pends[j], pends[j + 1]]) for j in range(NP)]
    e_hi = upper(eta)
    E = iv.mpf([-e_hi, e_hi])

    def sup(fn, extra=()):
        best = mpf(0)
        for A in cellsA:
            s_, c_ = iv.sin(A), iv.cos(A)
            for Pc in cellsP:
                v = fn(Pc, s_, c_, *extra)
                best = max(best, abs(lower(v)), abs(upper(v)))
        return iv.mpf(best)

    def mono_sum(numer, denom, vars_):
        poly = sp.Poly(sp.expand(numer), *vars_)
        tot = iv.mpf(0)
        for mon, coef in poly.terms():
            deg = sum(mon)
            assert deg >= 1
            tot += sup(to_fn(sp.expand(coef) / denom, (P, S, C))) * iv.mpf(e_hi) ** (deg - 1)
        return tot

    n_t, d_t = sp.fraction(sp.together(xi_t))
    xi1 = mono_sum(n_t, d_t, [P1, U])
    xi2 = mono_sum(num_tt, den_tt, [P1, P2, U, V])
    parts = [sup(to_fn(sp.diff(xi_uu, var), (P, S, C, P1, P2)), (E, E)) for var in (P, P1, P2)]
    dGa = sp.diff(xi_uu, S) * C - sp.diff(xi_uu, C) * S
    parts.append(sup(to_fn(dGa, (P, S, C, P1, P2)), (E, E)))
    xi3 = parts[0] + parts[1] + parts[2] + parts[3] / iv.mpf(S_minus_lo)
    return [upper(xi1), upper(xi2), upper(xi3)], [upper(p) for p in parts]


PAPER = {'0.4': ('3.3954', '5.5007', '100.87', ('33.29', '7.83', '1.67', '52.87')),
         '0.5': ('5.0453', '8.3880', '214.65', None)}
for lam0 in ('0.4', '0.5'):
    vals, parts = run(lam0)
    q = PAPER[lam0]
    print('lambda_0 = %s:  xi_1 <= %s   xi_2 <= %s   xi_3 <= %s' % (lam0, *(mp.nstr(v, 10) for v in vals)))
    print('    four suprema in xi_3 (before dividing the last by S_-): %s' % ', '.join(mp.nstr(p, 8) for p in parts))
    print('    paper (Table 1): xi_1 %s, xi_2 %s, xi_3 %s' % q[:3])
    ok = all(v <= lower(iv.mpf(x)) for v, x in zip(vals, q[:3]))
    if q[3]:
        ok_parts = all(p <= lower(iv.mpf(x)) for p, x in zip(parts, q[3]))
        print('    paper (proof of Lemma 5.8): suprema at most %s; confirmed: %s' % (', '.join(q[3]), ok_parts))
    print('    all three Table 1 values confirmed (enclosure upper end <= paper value): %s' % ok)
