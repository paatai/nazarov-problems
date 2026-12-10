"""R4: exact root location for Q_k(nu) = prod_{j=0}^{k-1} (nu + 2j + 1) - (2k+1)!!.

Exact integer/rational arithmetic only (Routh array with Fractions, polynomial gcds over Q).
For each k:
  * Q_k(2) = 0 and Q_k'(2) > 0 (simple root nu = 2);
  * S_k = Q_k / (nu - 2) (exact division);
  * Routh array of S_k: number of roots of S_k in Re nu > 0 (requires no zero in the first column);
  * imaginary-axis test: gcd over Q of Re S_k(i w) and Im S_k(i w) (constant gcd = no roots on i R);
  * squarefree test: gcd(Q_k, Q_k') = 1;
  * nu = 0 is not a root.
Cross-check (floating point, evidence only): mpmath.polyroots at 60 digits, largest real part among the roots other than 2.
Usage: python3 r4_roots.py KMAX
"""
import sys
from fractions import Fraction
import sympy as sp
import mpmath as mp

nu, w = sp.symbols('nu w')


def double_factorial_odd(m):
    r = 1
    for j in range(1, m + 1, 2):
        r *= j
    return r


def Q(k):
    return sp.expand(sp.prod([nu + 2 * j + 1 for j in range(k)]) - double_factorial_odd(2 * k + 1))


def routh_rhp_count(coeffs):
    """coeffs: list of Fractions, highest degree first, leading > 0.
    Returns (number of sign changes in the first column, True) or (None, False) if a zero pivot appears."""
    m = len(coeffs) - 1
    r0 = coeffs[0::2]
    r1 = coeffs[1::2]
    width = len(r0)
    r0 = r0 + [Fraction(0)] * (width - len(r0))
    r1 = r1 + [Fraction(0)] * (width - len(r1))
    first = [r0[0], r1[0]]
    if m == 0:
        return 0, True
    if r1[0] == 0:
        return None, False
    rows = [r0, r1]
    for _ in range(m - 1):
        a, b = rows[-2], rows[-1]
        new = []
        for j in range(width - 1):
            new.append((b[0] * a[j + 1] - a[0] * b[j + 1]) / b[0])
        new.append(Fraction(0))
        if new[0] == 0:
            return None, False
        rows.append(new)
        first.append(new[0])
    changes = sum(1 for x, y in zip(first, first[1:]) if (x > 0) != (y > 0))
    return changes, True


def analyse(k):
    q = Q(k)
    qp = sp.Poly(q, nu)
    assert qp.eval(2) == 0
    dq2 = sp.Poly(sp.diff(q, nu), nu).eval(2)
    assert dq2 > 0
    s_poly, rem = sp.div(qp, sp.Poly(nu - 2, nu))
    assert rem.is_zero
    coeffs = [Fraction(int(c)) for c in s_poly.all_coeffs()]
    assert coeffs[0] > 0
    rhp, ok = routh_rhp_count(coeffs)
    # imaginary axis: S(i w) = sum_m c_m i^m w^m; Re = even m, Im = odd m
    lc = s_poly.all_coeffs()[::-1]  # lc[m] = coefficient of nu^m
    re_expr = sum(lc[m] * (-1) ** (m // 2) * w ** m for m in range(0, len(lc), 2))
    im_expr = sum(lc[m] * (-1) ** ((m - 1) // 2) * w ** m for m in range(1, len(lc), 2))
    if s_poly.degree() == 0:
        no_imag = True
    else:
        g = sp.gcd(sp.Poly(re_expr, w), sp.Poly(im_expr, w))
        no_imag = (g.degree() == 0)
    # squarefree
    sqf = (sp.gcd(qp, qp.diff(nu)).degree() == 0)
    nonzero0 = (qp.eval(0) != 0)
    return dict(k=k, n=2 * k + 2, deg_S=s_poly.degree(), routh_ok=ok, rhp_S=rhp, no_imag_axis=no_imag,
                squarefree=sqf, nu0_not_root=nonzero0, s_poly=s_poly, q=qp)


def numeric_check(qp, dps=60):
    mp.mp.dps = dps
    coeffs = [mp.mpf(int(c)) for c in qp.all_coeffs()]
    roots = mp.polyroots(coeffs, maxsteps=500, extraprec=400)
    others = [r for r in roots if abs(r - 2) > mp.mpf('1e-20')]
    maxre = max([mp.re(r) for r in others]) if others else None
    n_pos = sum(1 for r in others if mp.re(r) > 0)
    return maxre, n_pos, roots


if __name__ == '__main__':
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    print("k  n   deg(S)  Routh_ok  #roots of S_k in Re>0  no_roots_on_iR  Q_k_squarefree  "
          "[numeric: max Re over roots != 2, #(Re>0, != 2)]")
    for k in range(1, kmax + 1):
        res = analyse(k)
        maxre, npos, _ = numeric_check(res['q'])
        print(f"{k:2d} {res['n']:3d}  {res['deg_S']:3d}   {str(res['routh_ok']):5s}  {str(res['rhp_S']):>4s}"
              f"   {str(res['no_imag_axis']):5s}   {str(res['squarefree']):5s}   "
              f"[{mp.nstr(maxre, 12) if maxre is not None else '-':>16s}, {npos}]", flush=True)
        if res['routh_ok'] and res['rhp_S'] != npos:
            print("   MISMATCH between exact count and numerics!", flush=True)
