"""Exact checks of the group facts used in constructor_A.md (evidence only; the proofs do not use this script).

For each example rho (companion matrices of cyclotomic polynomials, block sums, the tricosm and hexacosm
matrices) it checks, in exact integer arithmetic:
  F0  rho in GL_n(Z) (det = +-1), its order k, char poly = the stated cyclotomic product (sympy);
  F1  no eigenvalue 1 and det(I - rho) odd; no real eigenvalue; Smith normal form of rho - I
      (H_1(Gamma) = Z + Z^n/(rho-I)Z^n), and rho - I invertible mod 2 (so H_1(Gamma; F_2) = F_2);
  F2  sum_{j<k} rho^j = 0;
  F3  for random a = (w, +-1): a^k = t^{+-k}, and t^k is central (commutes with random elements);
  F4  group law: associativity, inverse, conjugation g^{-1}(u,0)g = (rho^{-m}u, 0), a^j (U,0) = (rho^j U,0) a^j;
  F5  whether rho^{k/2} = -I; the set J_e = {j mod k : rho^j e = +-e} for e = e_1 and random e, and whether it
      contains an odd residue (pairs of t-columns with direct switches suffice only then);
  F6  U and rho U are Q-independent for random U != 0 (the quadruple gadget);
  F7  for odd m, whether rho^m has eigenvalue +1 or -1 (the two cases of Theorem 2);
  F8  whether e_1 is a cyclic vector over Z (Z[rho]e_1 = Z^n), i.e. whether {t, e_1} generates Gamma.
Usage: nice -n 10 python3 group_facts.py
"""
import random
import sys
import sympy
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

from common import (examples, Group, ident, mat_add, mat_neg, mat_eq, det, mat_mul, rand_vec, indep2,
                    mat_vec)

STATED = {
    'tricosm': [3], 'hexacosm': [6], 'Phi5': [5], 'Phi10': [10], 'Phi12': [12], 'Phi7': [7], 'Phi9': [9],
    'Phi14': [14], 'Phi18': [18], 'Phi3+Phi6': [3, 6], 'comp(Phi3*Phi6)': [3, 6], 'Phi3+Phi12': [3, 12],
    'Phi3+Phi3': [3, 3], 'Phi5+Phi3': [5, 3], 'Phi20': [20], 'Phi24': [24], 'Phi15': [15],
}


def main():
    rng = random.Random(20261221)
    x = sympy.symbols('x')
    bad = 0
    rows = []
    for name, rho in examples().items():
        G = Group(rho)
        n, k = G.n, G.k
        I = ident(n)
        M = Matrix(rho)
        # F0
        d = det(rho)
        cp = sympy.expand(M.charpoly(x).as_expr())
        target = sympy.expand(sympy.prod([sympy.cyclotomic_poly(m, x) for m in STATED[name]]))
        ok0 = abs(d) == 1 and sympy.expand(cp - target) == 0
        # F1
        dIm = det(mat_add(I, mat_neg(rho)))
        dIp = det(mat_add(I, rho))
        nreal = len(sympy.Poly(cp, x).real_roots())
        snf = smith_normal_form(Matrix(mat_add(rho, mat_neg(I))), domain=ZZ)
        diag = [abs(snf[i, i]) for i in range(n)]
        rank2 = Matrix(mat_add(rho, mat_neg(I))).applyfunc(lambda z: z % 2)
        # rank over F_2
        r2 = rank_mod2([[int(rank2[i, j]) for j in range(n)] for i in range(n)])
        ok1 = dIm != 0 and dIm % 2 != 0 and nreal == 0 and r2 == n and sympy.prod(diag) == abs(dIm)
        # F2
        Ssum = [[0] * n for _ in range(n)]
        for j in range(k):
            Ssum = mat_add(Ssum, G.rpow(j))
        ok2 = all(Ssum[i][j] == 0 for i in range(n) for j in range(n))
        # F3, F4
        ok3 = ok4 = True
        for _ in range(30):
            w = rand_vec(rng, n, nonzero=False)
            for s in (1, -1):
                a = (w, s)
                if G.power(a, k) != G.t(s * k):
                    ok3 = False
            g = (rand_vec(rng, n, nonzero=False), rng.randint(-20, 20))
            if G.mul(G.t(k), g) != G.mul(g, G.t(k)):
                ok3 = False
            g1, g2, g3 = [(rand_vec(rng, n, nonzero=False), rng.randint(-15, 15)) for _ in range(3)]
            if G.mul(G.mul(g1, g2), g3) != G.mul(g1, G.mul(g2, g3)):
                ok4 = False
            if G.mul(g1, G.inv(g1)) != G.one() or G.mul(G.inv(g1), g1) != G.one():
                ok4 = False
            u = rand_vec(rng, n)
            m = g1[1]
            if G.mul(G.mul(G.inv(g1), G.trans(u)), g1) != (G.act(-m, u), 0):
                ok4 = False
            j = rng.randint(-25, 25)
            aj = G.power((w, 1), j)
            if G.mul(aj, G.trans(u)) != G.mul(G.trans(G.act(j, u)), aj):
                ok4 = False
        # F5
        half = None
        if k % 2 == 0:
            half = mat_eq(G.rpow(k // 2), mat_neg(I))
        e1 = tuple(int(i == 0) for i in range(n))

        def Jset(e):
            neg = tuple(-c for c in e)
            return sorted(j for j in range(k) if G.act(j, e) in (e, neg))

        Je1 = Jset(e1)
        odd_e1 = any(j % 2 == 1 for j in Je1) or (k % 2 == 1)
        nodd = 0
        nrand = 40
        for _ in range(nrand):
            e = rand_vec(rng, n)
            Je = Jset(e)
            # J_e is a subgroup of Z containing kZ: it contains an odd integer iff some residue in Je is odd
            # or k is odd
            if any(j % 2 == 1 for j in Je) or k % 2 == 1:
                nodd += 1
        # F6
        ok6 = all(indep2(U, G.act(1, U)) for U in [rand_vec(rng, n) for _ in range(200)])
        # F7
        f7 = []
        for m in (1, 3, 5, 7, 9):
            Rm = Matrix(G.rpow(m))
            kp = (Rm - sympy.eye(n)).nullspace()
            km = (Rm + sympy.eye(n)).nullspace()
            f7.append('%d:%s%s' % (m, '+1' if kp else '', '-1' if km else '') if (kp or km) else '%d:-' % m)
        # F8
        K = [list(G.act(j, e1)) for j in range(n)]
        cyc = abs(det([[K[j][i] for j in range(n)] for i in range(n)])) == 1
        allok = ok0 and ok1 and ok2 and ok3 and ok4 and ok6
        if not allok:
            bad += 1
        rows.append((name, n, k, d, dIm, dIp, diag, half, Je1, odd_e1, nodd, nrand, f7, cyc,
                     ok0, ok1, ok2, ok3, ok4, ok6))
    print('name | n | k | det rho | det(I-rho) | det(I+rho) | SNF(rho-I) | rho^{k/2}=-I | J_{e1} | odd in J_{e1} |'
          ' random e with odd J_e | rho^m eigenvalue +-1 (m odd) | e1 cyclic over Z | F0 F1 F2 F3 F4 F6')
    for r in rows:
        (name, n, k, d, dIm, dIp, diag, half, Je1, odd_e1, nodd, nrand, f7, cyc, *oks) = r
        print('%s | %d | %d | %d | %d | %d | %s | %s | %s | %s | %d/%d | %s | %s | %s'
              % (name, n, k, d, dIm, dIp, diag, half, Je1, odd_e1, nodd, nrand, ' '.join(f7), cyc,
                 ' '.join('ok' if o else 'FAIL' for o in oks)))
    print('examples with a failed check:', bad)
    return bad


def rank_mod2(A):
    A = [row[:] for row in A]
    n, m = len(A), len(A[0])
    r = 0
    for c in range(m):
        piv = next((i for i in range(r, n) if A[i][c] % 2), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(n):
            if i != r and A[i][c] % 2:
                A[i] = [(A[i][j] + A[r][j]) % 2 for j in range(m)]
        r += 1
    return r


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
