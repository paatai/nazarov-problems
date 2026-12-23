"""Second, independent exact check of certificates.json (needs python-flint).

Differences from verify_certificates.py:
 * the polynomials are built from the Gamma quotient of Lemma 6 with the letters A_j = delta - 2 a_j and with l as a VARIABLE (bivariate
   polynomials in l and X = i tau), and with rational weights instead of cleared denominators;
 * for 0 <= l < L1 positivity on [0,oo) is decided by certified isolation of all complex roots (ball arithmetic);
 * for l >= L1 all coefficients of h(L1 + x, t) in the monomials x^i t^k are checked to be >= 0 (this gives positivity for
   all REAL l >= L1), the constant coefficient being > 0.
"""
import json
import os
import sys
import time
from flint import fmpq, fmpq_poly, fmpz_poly, ctx

here = os.path.dirname(os.path.abspath(__file__))


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def poch2(c0, sgn, k):
    """list of the k linear forms l + c0 + 2j + sgn*X, j<k"""
    return [(c0 + 2 * j, sgn) for j in range(k)]


def biv_mul(forms):
    """product of forms (l + c + e X) as a list over powers of X of fmpq_poly in l"""
    p = [fmpq_poly([1])]
    for c, e in forms:
        lin = fmpq_poly([c, 1])
        q = [x * lin for x in p] + [fmpq_poly([0])]
        for i, x in enumerate(p):
            q[i + 1] += e * x
        p = q
    return p


def gamma_ratio(num, den):
    """Gamma(num)/Gamma(den) for num - den a non-negative integer, arguments given as fmpq"""
    k = num - den
    check(k.q == 1 and k.p >= 0, "gamma_ratio")
    v = fmpq(1)
    for j in range(int(k.p)):
        v *= den + j
    return v


def build(s, d, terms):
    delta = d - s
    th = 2 if delta % 2 == 0 else 1
    amax = (delta - th) // 2
    dd = fmpq(d, 2)
    total = {}
    for a1, a2, a3, w in terms:
        A = [delta - 2 * x for x in (a1, a2, a3)]
        S = {}
        seen = set()
        for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):
            x, y, z = A[i], A[j], A[k]             # first vertex pair (x,y), opposite side z
            if (x, y, z) in seen:
                continue
            seen.add((x, y, z))
            # Gamma((l+y+X)/2) Gamma((l+x-X)/2) / ( Gamma((l+d-y-X)/2) Gamma((l+d-x+X)/2) ), relative to the factor with
            # x = y = th in the numerator and d - th in the denominator; every linear factor carries 1/2
            forms = poch2(th, 1, (y - th) // 2) + poch2(th, -1, (x - th) // 2)
            forms += poch2(d - y, -1, (y - th) // 2) + poch2(d - x, 1, (x - th) // 2)
            g = fmpq(delta - z, 2)
            c = gamma_ratio(dd - g, dd - amax) * gamma_ratio(fmpq(amax), g) / fmpq(2) ** len(forms)
            for r, pol in enumerate(biv_mul(forms)):
                S[r] = S.get(r, fmpq_poly([0])) + c * pol
        check(all(S[r] == 0 for r in S if r % 2), "odd powers of X must cancel in the sum over permutations")
        n = S[0](fmpq(1))
        check(n > 0, "n_a <= 0")
        for r in S:
            if r % 2 == 0:
                total[r // 2] = total.get(r // 2, fmpq_poly([0])) + S[r] * (fmpq(w) / n) * (-1) ** (r // 2)
    return [total[k] for k in range(max(total) + 1)]


def positive(p):
    """p in Q[t]: certify p > 0 on [0,oo)"""
    z = p.numer()
    if z.degree() <= 0:
        return z[0] > 0
    if z[0] <= 0 or z[z.degree()] <= 0:
        return False
    for r, _ in z.complex_roots():
        if r.imag.contains(0) and not (r.real < 0):
            return False
    return True


def main():
    ctx.prec = 200
    ok = True
    for c in json.load(open(os.path.join(here, "certificates.json"))):
        t0 = time.time()
        h = build(c["s"], c["d"], c["terms"])
        check(h[0](fmpq(1)) == 0, "h(1,0) != 0")
        L1 = 100
        while True:
            sh = [p(fmpq_poly([L1, 1])) for p in h]
            if all(x >= 0 for p in sh for x in p.coeffs()) and sh[0][0] > 0:
                break
            L1 += 20
            check(L1 < 5000, "no L1 found")
        good = True
        for l in range(L1):
            p = fmpq_poly([q(fmpq(l)) for q in h])
            if l == 1:
                p = fmpq_poly(p.coeffs()[1:])
            if not positive(p):
                good = False
                print("  not positive at l =", l)
        ok &= good
        print(f"(s,d)=({c['s']},{c['d']}): h(1,0)=0; h>0 for 0<=l<{L1} (root isolation), all coefficients of h({L1}+x,t) "
              f">=0: {'OK' if good else 'FAILED'}; {time.time() - t0:.0f} s", flush=True)
    print("ALL VERIFIED (second check)" if ok else "FAILED")


if __name__ == "__main__":
    main()
