#!/usr/bin/env python3
"""Paper audit 1 (version 3): the typeset systems of Sections 4.7-4.10 against the certificates.

Everything below is transcribed from the typeset formulas of main.tex (version 3), not from any script
of code/.  The polynomial arithmetic is the sparse polynomial ring of the computer-algebra library
(exact rationals).  The certificate files are read as data only.

Parts
  A  (P_3): the residuals C_ij, K_i, L_ij, D_i of Section 4.8, the closed-form multipliers (4.24),
     the identity (4.25) and the stated properties of Q and Q_2; equivalence with the twelve conditions
     (4.23); prism families; comparison with cert_F3.json; Remark 4.29(d) and (e).
  B  the kappa-form of Proposition 4.18 for general N; the identities (4.19); Lemma 4.30 (random
     rational theta, rho; N = 3, 4, 5); the reduction to (4.23) for n = 3.
  C  (P_4): Theorem 4.31 with cert_P4.json against the system of Part B (theta == 1, masses free):
     all stated properties of Q, the prisms of Remark 4.22, term counts, signs of the D-multipliers.
  D  the slice certificates (cert_P4_slice.json and the five cert_P5_slice_u*.json) against the system
     of Part B with the file's Theta and all masses 1; Lemma 4.35 numbers.

Usage: python3 indep_typeset_check.py CODE_DIR      (CODE_DIR holds the certificate files)
"""
import itertools
import json
import os
import random
import sys
import time
from fractions import Fraction as Fr

from sympy.polys.domains import QQ
from sympy.polys.rings import ring
from sympy import sympify

CODE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")
random.seed(20261210)
FAIL = []


def check(label, ok, extra=""):
    print(("  PASS " if ok else "  FAIL ") + label + ((" -- " + extra) if extra else ""))
    if not ok:
        FAIL.append(label)


def frac(c):
    return Fr(int(c.numerator), int(c.denominator))


def coeff_stats(P):
    cs = [frac(c) for c in P.values()]
    ints = all(c.denominator == 1 for c in cs)
    return len(cs), ints, min(cs), max(cs)


def by_degree(P):
    out = {}
    for m in P.keys():
        out[sum(m)] = out.get(sum(m), 0) + 1
    return dict(sorted(out.items()))


def poly_from_terms(R, terms):
    return R.from_dict({tuple(e): QQ(int(c)) if isinstance(c, int) else QQ(*map(int, str(c).split("/")))
                        for e, c in terms}) if terms else R.zero


# ----------------------------------------------------------------------------------------------
# Part A: (P_3), Section 4.8, transcribed from the typeset text
# ----------------------------------------------------------------------------------------------
def partA():
    print("Part A: (P_3), Section 4.8")
    names = ['k0', 'k1', 'k2', 'a0', 'a1', 'a2', 'w01', 'w02', 'w10', 'w12', 'w20', 'w21',
             'z0', 'z1', 'z2', 'd0', 'd1', 'd2']           # file order, 0-based; the paper is 1-based
    R, *gens = ring(names, QQ)
    G = dict(zip(names, gens))
    I = (1, 2, 3)
    oth = lambda i: [j for j in I if j != i]
    third = lambda i, j: 6 - i - j
    kap = lambda i: G[f'k{i-1}']
    a = lambda i: G[f'a{i-1}']
    w = lambda i, j: G[f'w{i-1}{j-1}']                      # w^i_j = h_{C_i}(e_j)
    z = lambda i: G[f'z{i-1}']
    d = lambda i: G[f'd{i-1}']

    def jk(i):
        j, k = oth(i)
        return j, k

    zeta = lambda i: a(i) + d(i)
    nu = lambda i, j: z(j) + w(i, j)
    A = lambda i: a(i) + 4 * w(i, jk(i)[0]) + 4 * w(i, jk(i)[1]) + 4
    H = lambda i: z(i) + w(jk(i)[0], i) + w(jk(i)[1], i) + 1
    sig = lambda i: kap(i) + 4 * H(i)                      # kappa-form: sigma_i := kappa_i + 4 H_i

    # residuals, lines 720-722
    Cr = {(i, j): A(i) * sig(i) - A(j) * sig(j) for i in I for j in I if i < j}
    Kr = {}
    for i in I:
        j, k = jk(i)
        Kr[i] = 16 * zeta(i) + 16 * (A(j) * nu(i, j) + A(k) * nu(i, k)) + 4 * A(j) * A(k) - 4 * A(i) * sig(i)
    Lr = {}
    for i in I:
        for j in oth(i):
            k = third(i, j)
            Lr[(i, j)] = kap(i) * w(i, j) - d(k) - 4 * z(j) * (1 + w(j, i)) - 4 * w(j, i) * w(k, j)
    Dr = {}
    for i in I:
        j, k = jk(i)
        Dr[i] = (a(i) * (sig(i) ** 2 - 16) + 16 * sig(i) * (w(k, i) * w(i, j) + w(j, i) * w(i, k))
                 + 64 * w(k, i) * w(j, i) - 16 * d(i) - z(i) * (16 * kap(i) + 64 + 4 * a(i) * sig(i)))
        # symmetric in (j, k)?
        Dr_sw = (a(i) * (sig(i) ** 2 - 16) + 16 * sig(i) * (w(j, i) * w(i, k) + w(k, i) * w(i, j))
                 + 64 * w(j, i) * w(k, i) - 16 * d(i) - z(i) * (16 * kap(i) + 64 + 4 * a(i) * sig(i)))
        assert Dr[i] == Dr_sw

    # equivalence with the twelve conditions (4.23) at c = 4 A_i sigma_i (lines 712-717, 724)
    ok_eq = True
    for i in I:
        j, k = jk(i)
        c = 4 * A(i) * sig(i)
        rhsA = 16 * zeta(i) + 16 * (A(j) * nu(i, j) + A(k) * nu(i, k)) + 4 * A(j) * A(k)
        ok_eq &= (Kr[i] == rhsA - c)
        rhsD = sig(i) ** 2 * a(i) - 16 * zeta(i) + 16 * sig(i) * (nu(k, i) * w(i, j) + nu(j, i) * w(i, k)) + 64 * nu(k, i) * nu(j, i)
        ok_eq &= (Dr[i] == rhsD - c * z(i))
        for jj in oth(i):
            kk = third(i, jj)
            ok_eq &= (Lr[(i, jj)] == kap(i) * w(i, jj) - (d(kk) + 4 * w(jj, i) * nu(kk, jj) + 4 * z(jj)))
    for (i, j), P in Cr.items():
        ok_eq &= (4 * P == 4 * A(i) * sig(i) - 4 * A(j) * sig(j))
    check("residuals vanish on solutions of (4.23): K_i = RHS(A_i) - c, L_ij = (L_ij), D_i = RHS(D_i) - c z_i, c = 4A_i sigma_i", ok_eq)
    check("one C_ij is redundant: C_12 - C_13 + C_23 = 0", Cr[(1, 2)] - Cr[(1, 3)] + Cr[(2, 3)] == 0)

    # multipliers (4.24), lines 726-729
    S = lambda i, j: w(i, j) + w(j, third(i, j)) + w(third(i, j), i)
    tau = lambda i, j: (a(j) * (sig(j) + 4 + 4 * w(i, third(i, j))) + 4 * d(i) + 4 * kap(third(i, j)) * w(third(i, j), i)
                        + 16 * w(i, j) * w(j, third(i, j)) + 16 * w(i, third(i, j)))
    lamD = {i: 4 * A(i) for i in I}
    lamL = {(i, j): 8 * (4 * d(third(i, j)) - A(j) * kap(j) - 16 * (1 + S(i, j))) for (i, j) in Lr}
    lamC = {(i, j): 2 * (tau(i, j) - tau(j, i)) for (i, j) in Cr}
    lamK = {}
    half = QQ(1, 2)
    for i in I:
        j, k = jk(i)
        lamK[i] = (4 * d(i) + 2 * a(i) * (w(j, i) + w(k, i)) + half * a(j) * (sig(j) + 4) + half * a(k) * (sig(k) + 4)
                   - 2 * (kap(j) + 4) * w(j, k) - 2 * (kap(k) + 4) * w(k, j))
    Q = (sum((lamD[i] * Dr[i] for i in I), R.zero) + sum((lamL[p] * Lr[p] for p in Lr), R.zero)
         + sum((lamK[i] * Kr[i] for i in I), R.zero) + sum((lamC[p] * Cr[p] for p in Cr), R.zero))
    n, ints, mn, mx = coeff_stats(Q)
    deg = by_degree(Q)
    print(f"    Q: {n} monomials, integer coefficients: {ints}, min {mn}, max {mx}, by degree {deg}")
    check("Theorem 4.25: Q has 677 monomials, positive integer coefficients in [2, 1536]",
          n == 677 and ints and mn == 2 and mx == 1536)
    check("Theorem 4.25: total degree 4; 45, 266, 366 monomials of degrees 2, 3, 4", deg == {2: 45, 3: 266, 4: 366})

    # S_3 invariance
    def perm_poly(P, pi):
        idx = {}
        for nm in names:
            t, rest = nm[0], nm[1:]
            new = t + ''.join(str(pi[int(ch) + 1] - 1) for ch in rest)
            idx[names.index(nm)] = names.index(new)
        out = {}
        for m, c in P.items():
            mm = [0] * len(names)
            for p, e in enumerate(m):
                mm[idx[p]] = e
            out[tuple(mm)] = c
        return R.from_dict(out)

    inv = all(perm_poly(Q, dict(zip(I, p))) == Q for p in itertools.permutations(I))
    check("Q is invariant under the permutations of {1,2,3}", inv)

    # Q_2 (lines 738-741)
    distinct3 = list(itertools.permutations(I))
    distinct2 = [(i, j) for i in I for j in I if i != j]
    Q2 = (1024 * sum((w(i, j) * w(j, k) for (i, j, k) in distinct3), R.zero)
          + 512 * sum((w(i, j) * z(k) for (i, j, k) in distinct3), R.zero)
          + 256 * sum((d(i) * w(j, i) for (i, j) in distinct2), R.zero)
          + 256 * sum((a(i) * a(j) for (i, j) in distinct2 if i < j), R.zero)
          + 256 * sum((a(i) * z(j) for (i, j) in distinct2), R.zero)
          + 96 * sum((a(i) * d(j) for (i, j) in distinct2), R.zero)
          + 384 * sum((a(i) * sum((w(l, q) for l in I if l != i for q in I if q != l), R.zero) for i in I), R.zero))
    Qdeg2 = R.from_dict({m: c for m, c in Q.items() if sum(m) == 2})
    check("Q_2 as printed (45 monomials)", Qdeg2 == Q2 and len(Q2) == 45)
    check("Corollary 4.27: Q contains 1024 w^1_2 w^2_3", Q.coeff(w(1, 2) * w(2, 3)) == 1024)

    # prism families (Remark 4.29(a)): one C_m nonzero, Z = 0, kappa_m = 0
    ok_pr = True
    for m in I:
        for _ in range(5):
            vals = {nm: QQ(0) for nm in names}
            am, wm = Fr(random.randint(1, 50), random.randint(1, 9)), {}
            vals[f'a{m-1}'] = QQ(am.numerator, am.denominator)
            for q in oth(m):
                t = Fr(random.randint(1, 50), random.randint(1, 9))
                vals[f'w{m-1}{q-1}'] = QQ(t.numerator, t.denominator)
            for i in oth(m):            # kappa_i = a_m + 4 w^m_k with k the third index (from C_im = 0)
                k = third(i, m)
                vals[f'k{i-1}'] = vals[f'a{m-1}'] + 4 * vals[f'w{m-1}{k-1}']
            pt = [vals[nm] for nm in names]
            allres = list(Cr.values()) + list(Kr.values()) + list(Lr.values()) + list(Dr.values())
            ok_pr &= all(P(*pt) == 0 for P in allres) and Q(*pt) == 0
    check("prism families (one C_m, Z = 0, kappa_m = 0) solve the kappa-form and are zeros of Q", ok_pr)

    # comparison with cert_F3.json
    cert = json.load(open(os.path.join(CODE, 'cert_F3.json')))
    check("cert_F3.json variable order", cert['variables'] == names)
    keymap = {}
    for (i, j) in Cr: keymap[f'C{i-1}{j-1}'] = lamC[(i, j)]
    for i in I: keymap[f'D{i-1}'] = lamD[i]; keymap[f'K{i-1}'] = lamK[i]
    for (i, j) in Lr: keymap[f'L{i-1}{j-1}'] = lamL[(i, j)]
    same = all(R.from_expr(sympify(cert['multipliers'][key])) == lam for key, lam in keymap.items())
    check("closed-form multipliers (4.24) = the multipliers of cert_F3.json (all 15)",
          same and set(keymap) == set(cert['multipliers']))
    Qfile = R.from_dict({tuple(e): QQ(int(c)) for e, c in cert['Q_terms']})
    check("Q = the stored list Q_terms of cert_F3.json", Qfile == Q)

    # Remark 4.29(d): lowest-weight part of sum D_i - 8 sum L_ij after kappa_i -> a_j + a_k + 4w^j_k + 4w^k_j
    wt = {nm: (2 if nm[0] in 'zd' else 1) for nm in names}
    def weight_parts(P):
        out = {}
        for m, c in P.items():
            W_ = sum(e * wt[names[p]] for p, e in enumerate(m))
            out.setdefault(W_, {})[m] = c
        return {k: R.from_dict(v) for k, v in sorted(out.items())}
    Kp = weight_parts(Kr[1])
    j, k = jk(1)
    check("Remark 4.29(d): lowest-weight part of K_i is 16(a_j + a_k + 4w^j_k + 4w^k_j - kappa_i) (weight 1; weight 0 empty)",
          min(Kp) == 1 and Kp[1] == 16 * (a(j) + a(k) + 4 * w(j, k) + 4 * w(k, j) - kap(1)))
    F = sum((Dr[i] for i in I), R.zero) - 8 * sum((Lr[p] for p in Lr), R.zero)
    sub = {}
    for i in I:
        j, k = jk(i)
        sub[kap(i)] = a(j) + a(k) + 4 * w(j, k) + 4 * w(k, j)
    Fs = F.compose(list(sub.items()))
    Fp = weight_parts(Fs)
    target = (16 * sum((a(i) * a(j) for (i, j) in distinct2 if i < j), R.zero)
              + 24 * sum((a(i) * sum((w(p, q) for p in I if p != i for q in I if q != p), R.zero) for i in I), R.zero)
              + 64 * sum((w(p, q) * w(q, r) for (p, q, r) in distinct3), R.zero))
    low = min(Fp)
    no_dz = all(m[names.index(nm)] == 0 for m in Fp[low].keys() for nm in ('z0', 'z1', 'z2', 'd0', 'd1', 'd2'))
    check("Remark 4.29(d): the lowest-weight part (weight 2) is 16 sum a_ia_j + 24 sum a_i sum w + 64 sum w^p_q w^q_r; no d, z",
          low == 2 and Fp[2] == target and no_dz)
    zero = [QQ(0)] * len(names)
    check("Remark 4.29(d): at the cube lambda_D = 16 and lambda_L = -128",
          all(lamD[i](*zero) == 16 for i in I) and all(lamL[p](*zero) == -128 for p in lamL))
    check("Remark 4.29(d): sum_i lambda_D D_i + sum lambda_L L at the cube is 16 (sum D_i - 8 sum L_ij) to lowest order",
          all(lamD[i](*zero) == 16 for i in I))
    # Remark 4.29(e): D_i = h_{W'}(e_i) - c z_i (right side minus left side of (D_i)); lambda_D = 4A_i > 0.
    print("    Remark 4.29(e): D_i = RHS(D_i) - c z_i was checked above; lambda_D = 4A_i has positive coefficients:",
          all(frac(c) > 0 for c in lamD[1].values()))
    return Q


# ----------------------------------------------------------------------------------------------
# Part B: the kappa-form of Proposition 4.18 (lines 620-689), for general N
# ----------------------------------------------------------------------------------------------
def pn_names(N, masses=True):
    L = range(1, N + 1)
    nm = (['k0'] + [f'k{l}' for l in L] + ['a0', 'd0'] + [f'x{l}' for l in L] + [f'y{l}' for l in L] + ['z3']
          + [f'a{l}' for l in L] + [f'w{l}' for l in L] + [f'v{l}' for l in L] + [f'e{l}' for l in L])
    if masses:
        nm += ['sq'] + [f's{l}' for l in L]
    return nm


def pn_system(V, N, th, s0, s):
    """V: dict name -> ring element (d_l is called e_l in the files); th(l, m); s0, s[l] masses."""
    L = list(range(1, N + 1))
    oth = lambda l: [m for m in L if m != l]
    pairs = [(m, mm) for m in L for mm in L if m < mm]
    k0, a0, d0, z3 = V['k0'], V['a0'], V['d0'], V['z3']
    k = {l: V[f'k{l}'] for l in L}; x = {l: V[f'x{l}'] for l in L}; y = {l: V[f'y{l}'] for l in L}
    a = {l: V[f'a{l}'] for l in L}; w = {l: V[f'w{l}'] for l in L}; v = {l: V[f'v{l}'] for l in L}
    d = {l: V[f'e{l}'] for l in L}
    zeta0 = a0 + d0
    zeta = {l: sum(th(l, m) * a[m] for m in oth(l)) + d[l] for l in L}
    eta = {l: z3 + sum(v[m] for m in oth(l)) for l in L}
    xi = {l: y[l] + sum(th(l, m) * w[m] for m in oth(l)) for l in L}
    A0 = a0 + 4 * sum(s[l] * x[l] for l in L) + 4 * sum(th(l, m) * s[l] * s[m] for (l, m) in pairs)
    A = {l: a[l] + 4 * s0 * w[l] + 4 * s[l] * v[l] + 4 * s0 * s[l] for l in L}
    H0 = z3 + sum(v[l] for l in L) + s0
    H = {l: y[l] + x[l] + sum(th(l, m) * (w[m] + s[m]) for m in oth(l)) for l in L}
    sg0 = k0 + 4 * H0
    sg = {l: k[l] + 4 * H[l] for l in L}
    gam = {l: 4 * s0 * (x[l] + y[l]) for l in L}
    dlt = {l: 4 * s[l] * xi[l] for l in L}
    alp = {l: s0 + v[l] for l in L}
    bet = {l: x[l] + sum(th(l, m) * s[m] for m in oth(l)) for l in L}
    S = {l: zeta[l] + 4 * alp[l] * xi[l] + 4 * bet[l] * eta[l] + 4 * alp[l] * bet[l] for l in L}
    h3 = d0 + 4 * sum(w[m] * (x[m] + y[m]) for m in L) + 4 * sum(th(m, mm) * w[m] * w[mm] for (m, mm) in pairs)
    c0 = 4 * A0 * sg0
    cl = {l: 4 * A[l] * sg[l] for l in L}
    P = {}
    for l in L:
        P[f'C{l}'] = A0 * sg0 - A[l] * sg[l]
    P['At0'] = c0 * s0 - (16 * s0 ** 2 * zeta0 + 16 * s0 * sum(A[m] * (x[m] + y[m]) for m in L)
                          + 4 * sum(th(m, mm) * A[m] * A[mm] for (m, mm) in pairs))
    for l in L:
        P[f'At{l}'] = cl[l] * s[l] - (16 * s[l] ** 2 * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l]) + 4 * A0 * A[l])
    for l in L:
        P[f'L0_{l}'] = sg0 * x[l] - (S[l] - sum(th(l, m) * (A[m] + 4 * s[m] * eta[m]) for m in oth(l)))
    for l in L:
        P[f'Lp{l}'] = sg[l] * w[l] - (h3 + 4 * sum(s[m] * xi[m] for m in oth(l)))
    for l in L:
        P[f'Le{l}'] = sg[l] * v[l] - (S[l] - sum(th(l, m) * A[m] for m in oth(l)) - 4 * s0 * (x[l] + y[l]))
    P['D0'] = c0 * z3 - (sg0 ** 2 * a0 + 16 * sg0 * sum(s[m] * eta[m] * x[m] for m in L)
                         + 64 * sum(th(m, mm) * s[m] * s[mm] * eta[m] * eta[mm] for (m, mm) in pairs) - 16 * s0 ** 2 * zeta0)
    for l in L:
        P[f'D{l}'] = cl[l] * y[l] - (sg[l] ** 2 * a[l] + 4 * sg[l] * (gam[l] * w[l] + dlt[l] * v[l]) + 4 * gam[l] * dlt[l]
                                     - 16 * sum(th(l, m) * s[m] ** 2 * zeta[m] for m in oth(l)))
    aux = dict(A0=A0, A=A, H0=H0, H=H, eta=eta, xi=xi, sg0=sg0, sg=sg, S=S, h3=h3)
    return P, aux


def partB():
    print("Part B: Proposition 4.18 (kappa-form), (4.19), Lemma 4.30, reduction to (4.23)")
    # (4.19) with symbolic theta, N = 3 and 4
    for N in (3, 4):
        L = range(1, N + 1)
        thn = [f't{l}{m}' for l in L for m in L if l < m]
        nm = pn_names(N) + thn
        R, *g = ring(nm, QQ)
        V = dict(zip(nm, g))
        th = lambda l, m: V[f't{min(l, m)}{max(l, m)}']
        P, aux = pn_system(V, N, th, V['sq'], {l: V[f's{l}'] for l in L})
        ok = True
        for l in L:
            o = [m for m in L if m != l]
            ok &= P[f'L0_{l}'] == V['k0'] * V[f'x{l}'] - (V[f'e{l}'] + 4 * V['sq'] * V[f'y{l}'] + 4 * V[f'v{l}'] * aux['xi'][l])
            ok &= P[f'Le{l}'] == V[f'k{l}'] * V[f'v{l}'] - (V[f'e{l}'] + 4 * V[f'x{l}'] * aux['eta'][l]
                                                           + 4 * sum(th(l, m) * V[f's{m}'] * (aux['eta'][l] - V[f'v{m}']) for m in o))
            ok &= P[f'Lp{l}'] == V[f'k{l}'] * V[f'w{l}'] - (
                V['d0'] + 4 * sum(V[f'w{m}'] * (V[f'x{m}'] + V[f'y{m}']) for m in o)
                + 4 * sum(th(m, mm) * V[f'w{m}'] * V[f'w{mm}'] for m in o for mm in o if m < mm)
                + 4 * sum(V[f's{m}'] * (aux['xi'][m] - th(l, m) * V[f'w{l}']) for m in o))
            for m in o:
                ok &= aux['eta'][l] - V[f'v{m}'] == V['z3'] + sum(V[f'v{mm}'] for mm in L if mm not in (l, m))
                ok &= aux['xi'][m] - th(l, m) * V[f'w{l}'] == V[f'y{m}'] + sum(th(m, mm) * V[f'w{mm}'] for mm in L if mm not in (m, l))
        check(f"(4.19) kappa-forms and the positivity rewrites, symbolic theta, N = {N}", ok)
        counts = (len(P), len(nm) - len(thn) - (N + 1))
        check(f"kappa-form counts for n = {N+1}: {counts[0]} equations (6n-4 = {6*(N+1)-4}), {counts[1]} unknowns (7n-3 = {7*(N+1)-3})",
              counts == (6 * (N + 1) - 4, 7 * (N + 1) - 3))

    # Lemma 4.30 at random rational theta, rho, for N = 3, 4, 5
    for N in (3, 4, 5):
        L = list(range(1, N + 1))
        nm = pn_names(N)
        R, *g = ring(nm, QQ)
        V = dict(zip(nm, g))
        rho = {l: QQ(random.randint(1, 9), random.randint(1, 9)) for l in L}
        Th = {}
        for l in L:
            for m in L:
                if l < m:
                    Th[(l, m)] = Th[(m, l)] = QQ(random.randint(1, 20), random.randint(1, 20))
        th_old = lambda l, m: Th[(l, m)] / (rho[l] * rho[m])
        th_new = lambda l, m: Th[(l, m)]
        old = dict(V)
        for l in L:
            old[f's{l}'] = rho[l] * V[f's{l}']; old[f'x{l}'] = V[f'x{l}'] / rho[l]; old[f'y{l}'] = V[f'y{l}'] / rho[l]
            old[f'w{l}'] = rho[l] * V[f'w{l}']; old[f'a{l}'] = rho[l] * V[f'a{l}']; old[f'e{l}'] = V[f'e{l}'] / rho[l]
            old[f'k{l}'] = V[f'k{l}'] / rho[l]
        Pold, _ = pn_system(old, N, th_old, old['sq'], {l: old[f's{l}'] for l in L})
        Pnew, _ = pn_system(V, N, th_new, V['sq'], {l: V[f's{l}'] for l in L})
        ok = True
        expect = {}
        for l in L:
            expect[f'C{l}'] = 1; expect[f'At{l}'] = rho[l]; expect[f'L0_{l}'] = 1 / rho[l]; expect[f'Lp{l}'] = 1
            expect[f'Le{l}'] = 1 / rho[l]; expect[f'D{l}'] = 1 / rho[l]
        expect['At0'] = 1; expect['D0'] = 1
        for r in Pnew:
            ok &= Pold[r] == expect[r] * Pnew[r]
        check(f"Lemma 4.30 (random rational theta, rho), N = {N}: factors rho_l (At_l), 1/rho_l (L0_l, Le_l, D_l), 1 otherwise", ok)
    th3 = {(1, 2): Fr(3, 5), (1, 3): Fr(4, 7), (2, 3): Fr(2, 9)}
    import math
    r = {1: math.sqrt(th3[(2, 3)] / (th3[(1, 2)] * th3[(1, 3)])), 2: math.sqrt(th3[(1, 3)] / (th3[(1, 2)] * th3[(2, 3)])),
         3: math.sqrt(th3[(1, 2)] / (th3[(1, 3)] * th3[(2, 3)]))}
    check("Lemma 4.30: rho_1^2 = theta_23/(theta_12 theta_13) and cyclically gives Theta = 1 (floating point)",
          all(abs(float(th3[(l, m)]) * r[l] * r[m] - 1) < 1e-12 for (l, m) in th3))

    # reduction to (4.23): N = 2, theta_12 = 1, masses 1, p1 = e1, p2 = e2, C0 = C3, D1 = C2, D2 = C1
    names3 = ['k0', 'k1', 'k2', 'a0', 'a1', 'a2', 'w01', 'w02', 'w10', 'w12', 'w20', 'w21',
              'z0', 'z1', 'z2', 'd0', 'd1', 'd2']
    R3, *g3 = ring(names3, QQ)
    G = dict(zip(names3, g3))
    one = R3.one
    # general name -> (P_3) variable (0-based file names: k2 = kappa_3, w21 = w^3_2, ...)
    mp = {'k0': G['k2'], 'k1': G['k1'], 'k2': G['k0'], 'a0': G['a2'], 'd0': G['d2'],
          'x1': G['w21'], 'x2': G['w20'], 'y1': G['z1'], 'y2': G['z0'], 'z3': G['z2'],
          'a1': G['a1'], 'a2': G['a0'], 'w1': G['w10'], 'w2': G['w01'], 'v1': G['w12'], 'v2': G['w02'],
          'e1': G['d0'], 'e2': G['d1']}
    Pg, _ = pn_system(mp, 2, lambda l, m: 1, one, {1: one, 2: one})
    # (P_3) residuals rebuilt as in Part A (1-based helpers)
    kap = lambda i: G[f'k{i-1}']; a = lambda i: G[f'a{i-1}']; w = lambda i, j: G[f'w{i-1}{j-1}']
    z = lambda i: G[f'z{i-1}']; d = lambda i: G[f'd{i-1}']
    I = (1, 2, 3); oth = lambda i: [j for j in I if j != i]; third = lambda i, j: 6 - i - j
    A = lambda i: a(i) + 4 * sum(w(i, j) for j in oth(i)) + 4
    H = lambda i: z(i) + sum(w(j, i) for j in oth(i)) + 1
    sig = lambda i: kap(i) + 4 * H(i)
    zeta = lambda i: a(i) + d(i); nu = lambda i, j: z(j) + w(i, j)
    Kr = lambda i: (16 * zeta(i) + 16 * sum(A(j) * nu(i, j) for j in oth(i)) + 4 * A(oth(i)[0]) * A(oth(i)[1]) - 4 * A(i) * sig(i))
    Lr = lambda i, j: kap(i) * w(i, j) - d(third(i, j)) - 4 * z(j) * (1 + w(j, i)) - 4 * w(j, i) * w(third(i, j), j)
    def Dr(i):
        j, k = oth(i)
        return (a(i) * (sig(i) ** 2 - 16) + 16 * sig(i) * (w(k, i) * w(i, j) + w(j, i) * w(i, k)) + 64 * w(k, i) * w(j, i)
                - 16 * d(i) - z(i) * (16 * kap(i) + 64 + 4 * a(i) * sig(i)))
    Cr = lambda i, j: A(i) * sig(i) - A(j) * sig(j)
    # (At_l) is the atom of Pi^2 K at p_l = e_l, i.e. the face of Pi K with normal e_l: (A_l) itself;
    # (D_l) is read at the pole Jp_l, so (D_1) is (D_2) and (D_2) is (D_1).
    # Line 689 replaces c by 4A_l sigma_l (general labels) in (At_l), and line 720 by 4A_i sigma_i (labels of
    # Section 4.8) in K_i; for l = 1, 2 these differ (general A_1 is A_2 of Section 4.8), by -+4 C_12.
    pairs = {'C1': -Cr(2, 3), 'C2': -Cr(1, 3), 'At0': -Kr(3),
             'At1': -Kr(1) - 4 * Cr(1, 2), 'At2': -Kr(2) + 4 * Cr(1, 2),
             'L0_1': Lr(3, 2), 'L0_2': Lr(3, 1), 'Lp1': Lr(2, 1), 'Le1': Lr(2, 3), 'Lp2': Lr(1, 2), 'Le2': Lr(1, 3),
             'D0': -Dr(3), 'D1': -Dr(2), 'D2': -Dr(1)}
    ok = all(Pg[r] == pairs[r] for r in pairs) and set(pairs) == set(Pg)
    check("n = 3: Proposition 4.18 (kappa-form, line 689) with p1=e1, p2=e2, C0=C3, D1=C2, D2=C1 gives the residuals "
          "of Section 4.8: C <-> -C, At0 <-> -K_3, At1 <-> -K_1 - 4C_12, At2 <-> -K_2 + 4C_12, L <-> L, D <-> -D "
          "(so the twelve equations are (4.23), as stated in line 710)", ok)
    for r in ('At1', 'At2'):
        print(f"    {r} - (-K_{r[-1]}) = {'-' if r == 'At1' else '+'}4 C_12: {Pg[r] + Kr(int(r[-1])) == (-4 if r == 'At1' else 4) * Cr(1, 2)}")


# ----------------------------------------------------------------------------------------------
# Part C: Theorem 4.31 with cert_P4.json
# ----------------------------------------------------------------------------------------------
def load_cert_system(fname, masses):
    cert = json.load(open(os.path.join(CODE, fname)))
    N = cert.get('lines', 3)
    nm = pn_names(N, masses=masses)
    if cert['variables'] != nm:
        raise SystemExit(f"{fname}: unexpected variable list {cert['variables']}")
    R, *g = ring(nm, QQ)
    V = dict(zip(nm, g))
    L = range(1, N + 1)
    if 'theta' in cert:
        T = cert['theta']
        th = lambda l, m: T[l - 1][m - 1]
    else:
        th = lambda l, m: 1
    if masses:
        s0, s = V['sq'], {l: V[f's{l}'] for l in L}
    else:
        s0, s = R.one, {l: R.one for l in L}
    P, aux = pn_system(V, N, th, s0, s)
    if cert['equations'] != list(P):
        raise SystemExit(f"{fname}: unexpected equation list")
    lam = {r: poly_from_terms(R, cert['multipliers'][r]) for r in P}
    Q = sum((lam[r] * P[r] for r in P), R.zero)
    return cert, N, nm, R, V, P, aux, lam, Q


def partC():
    print("Part C: Theorem 4.31 (cert_P4.json) against Proposition 4.18 as printed, theta == 1, masses free")
    t0 = time.time()
    cert, N, nm, R, V, P, aux, lam, Q = load_cert_system('cert_P4.json', masses=True)
    nterms = sum(len(cert['multipliers'][r]) for r in P)
    maxc = max(abs(int(c)) for r in P for _, c in cert['multipliers'][r])
    per = {r: len(cert['multipliers'][r]) for r in P}
    print(f"    multiplier terms {nterms}, max |coefficient| {maxc}; per equation {per}")
    check("Theorem 4.31: 2463 multiplier terms, integer coefficients of absolute value <= 46656",
          nterms == 2463 and maxc == 46656 and all(isinstance(c, int) for r in P for _, c in cert['multipliers'][r]))
    n, ints, mn, mx = coeff_stats(Q)
    deg = by_degree(Q)
    print(f"    Q: {n} monomials, integer: {ints}, min {mn}, max {mx}, by degree {deg}  ({time.time()-t0:.1f} s)")
    check("Theorem 4.31: Q has 2229 monomials, positive integer coefficients in [64, 420864], total degrees 3..6",
          n == 2229 and ints and mn == 64 and mx == 420864 and min(deg) == 3 and max(deg) == 6)
    # S_3 invariance
    L = (1, 2, 3)
    def permQ(pi):
        idx = []
        for x in nm:
            t, rest = x.rstrip('0123'), x[len(x.rstrip('0123')):]
            if x in ('k0', 'a0', 'd0', 'z3', 'sq'):
                idx.append(nm.index(x))
            else:
                idx.append(nm.index(t + str(pi[int(rest)])))
        out = {}
        for m, c in Q.items():
            mm = [0] * len(nm)
            for p, e in enumerate(m):
                mm[idx[p]] = e
            out[tuple(mm)] = c
        return R.from_dict(out)
    check("Q is invariant under the permutations of {1,2,3}", all(permQ(dict(zip(L, p))) == Q for p in itertools.permutations(L)))
    # bigrading
    bd = {}
    for x in nm:
        if x in ('a0', 'd0'): bd[x] = (2, 0)
        elif x in ('sq', 'z3', 'k0') or x[0] == 'v': bd[x] = (0, 1)
        elif x[0] in 'sxywk': bd[x] = (1, 0)
        elif x[0] in 'ae': bd[x] = (1, 1)
    def bideg(m):
        return (sum(e * bd[nm[p]][0] for p, e in enumerate(m)), sum(e * bd[nm[p]][1] for p, e in enumerate(m)))
    check("Q is bihomogeneous of bidegree (4,2)", {bideg(m) for m in Q.keys()} == {(4, 2)})
    resbd = {r: {bideg(m) for m in P[r].keys()} for r in P}
    check("every residual is bihomogeneous (C (2,1); At0, D0 (2,2); At_l, D_l (3,1); L0, Le (1,1); Lp (2,0))",
          all(len(v) == 1 for v in resbd.values())
          and resbd['C1'] == {(2, 1)} and resbd['At0'] == {(2, 2)} and resbd['D0'] == {(2, 2)}
          and resbd['At1'] == {(3, 1)} and resbd['D1'] == {(3, 1)} and resbd['L0_1'] == {(1, 1)}
          and resbd['Le1'] == {(1, 1)} and resbd['Lp1'] == {(2, 0)})
    # Q_3
    g = lambda x: V[x]
    Q3 = 16 * (568 * g('a0') * (g('a1') * g('a2') + g('a1') * g('a3') + g('a2') * g('a3'))
               + 291 * g('a0') * (g('a1') * g('e1') + g('a2') * g('e2') + g('a3') * g('e3'))
               + 244 * g('d0') * (g('a1') * g('a2') + g('a1') * g('a3') + g('a2') * g('a3')))
    check("Theorem 4.31: Q_3 as printed", R.from_dict({m: c for m, c in Q.items() if sum(m) == 3}) == Q3)
    # monomials in {a_l, kappa_l} or {a_0, kappa_0} alone
    def alone(group):
        ids = {nm.index(x) for x in group}
        return {m: frac(c) for m, c in Q.items() if all(e == 0 or p in ids for p, e in enumerate(m))}
    ok = True
    for l in L:
        al = alone([f'a{l}', f'k{l}'])
        ok &= list(al.values()) == [288] and list(al.keys())[0] == (g(f'a{l}') ** 2 * g(f'k{l}') ** 2).monoms()[0]
    al0 = alone(['a0', 'k0'])
    ok &= list(al0.values()) == [480] and list(al0.keys())[0] == (g('a0') ** 2 * g('k0') ** 2).monoms()[0]
    check("only monomials in {a_l,kappa_l} or {a_0,kappa_0} alone: 288 a_l^2 kappa_l^2 and 480 a_0^2 kappa_0^2", ok)
    # prisms of Remark 4.22 (exact rational points)
    ok = True
    for _ in range(10):
        vals = {x: QQ(0) for x in nm}
        for x in ['a0', 'x1', 'x2', 'x3', 'sq', 's1', 's2', 's3']:
            vals[x] = QQ(random.randint(1, 40), random.randint(1, 7))
        A0 = vals['a0'] + 4 * sum(vals[f's{l}'] * vals[f'x{l}'] for l in L) + 4 * sum(vals[f's{l}'] * vals[f's{m}'] for l in L for m in L if l < m)
        for l in L:
            Hl = vals[f'x{l}'] + sum(vals[f's{m}'] for m in L if m != l)
            vals[f'k{l}'] = A0 / vals[f's{l}'] - 4 * Hl
        pt = [vals[x] for x in nm]
        ok &= all(P[r](*pt) == 0 for r in P) and Q(*pt) == 0
        c = 4 * A0 * (vals['k0'] + 4 * vals['sq'])
        ok &= c == 16 * vals['sq'] * A0
    check("Remark 4.22: prisms (Z = 0, D_l = 0, kappa_0 = 0, c = 16 s_0 A_0) solve all 20 equations; Q vanishes there", ok)
    # signs of the D-multipliers (Remark 4.34(c)); sign convention left minus right
    dneg = all(all(int(c) <= 0 for _, c in cert['multipliers'][r]) for r in P if r[0] == 'D')
    check("Remark 4.34(c): every coefficient of the D-multipliers is <= 0 (with P_D = c h_Z - h_W', left minus right)", dneg)
    # body degree of the multipliers
    body = [i for i, x in enumerate(nm) if not x.startswith('s')]
    bdeg = {r: max(sum(e[i] for i in body) for e, _ in cert['multipliers'][r]) for r in P}
    check("Remark 4.34(b): body degree of multipliers <= 2, <= 1 for D0, D_l",
          all(v <= (1 if r[0] == 'D' else 2) for r, v in bdeg.items()), str(sorted(set(bdeg.values()))))
    # Lemma 4.30 normal form: the same certificate refutes the system for any 3-line configuration
    return Q


# ----------------------------------------------------------------------------------------------
# Part D: the slice certificates and Lemma 4.35
# ----------------------------------------------------------------------------------------------
def partD():
    print("Part D: slice certificates against Proposition 4.18 as printed (masses 1); Lemma 4.35")
    expected = {'cert_P4_slice.json': (3, None, 2829, 1731),
                'cert_P5_slice_u1o10.json': (4, Fr(1, 10), 914, None), 'cert_P5_slice_u1o4.json': (4, Fr(1, 4), 976, None),
                'cert_P5_slice_u1o2.json': (4, Fr(1, 2), 3608, None), 'cert_P5_slice_u1.json': (4, Fr(1), 4350, None),
                'cert_P5_slice_u4o3.json': (4, Fr(4, 3), 3197, None)}
    for fname, (N, u, nQ, nlam) in expected.items():
        t0 = time.time()
        cert, N_, nm, R, V, P, aux, lam, Q = load_cert_system(fname, masses=False)
        n, ints, mn, mx = coeff_stats(Q)
        nterms = sum(len(cert['multipliers'][r]) for r in P)
        deg = by_degree(Q)
        dneg = all(all(int(c) <= 0 for _, c in cert['multipliers'][r]) for r in P if r[0] == 'D')
        print(f"    {fname}: N={N_}, multiplier terms {nterms}, Q {n} monomials, integer {ints}, min {float(mn):.3g}, "
              f"max {float(mx):.3g}, degrees {min(deg)}-{max(deg)}, D-multipliers <= 0: {dneg} ({time.time()-t0:.1f} s)")
        ok = N_ == N and n == nQ and ints and mn > 0 and (nlam is None or nterms == nlam)
        if u is not None:
            A_, B_, C_ = u * u + 2 * u, u * u + 2 * u + 2, 2 * u + 2
            q = u.denominator
            T = cert['theta']
            klein = (T[0][1] == T[2][3] == q * q * A_ and T[0][2] == T[1][3] == q * q * B_ and T[0][3] == T[1][2] == q * q * C_
                     and all(T[i][j] == T[j][i] for i in range(4) for j in range(4)))
            xr = Fr(T[0][1] * T[2][3], T[0][2] * T[1][3])
            ok &= klein and B_ * B_ == A_ * A_ + C_ * C_ and xr == (A_ / B_) ** 2 and u * u <= 2
            print(f"       u = {u}: q^2 Theta = ({T[0][1]},{T[0][2]},{T[0][3]}), cross-ratio {xr}, A <= C: {A_ <= C_}")
        check(f"{fname}: identity with positive integer Q of the stated size; D-multipliers nonpositive", ok and dneg)
    # Lemma 4.35, Ptolemy and the uniqueness of u: floating-point sanity checks
    import math
    ok = True
    for _ in range(2000):
        ph = sorted(random.uniform(0, math.pi) for _ in range(4))
        t = lambda l, m: abs(math.sin(ph[l] - ph[m]))
        ok &= abs(t(0, 2) * t(1, 3) - t(0, 1) * t(2, 3) - t(0, 3) * t(1, 2)) < 1e-12
    check("Ptolemy: theta_13 theta_24 = theta_12 theta_34 + theta_14 theta_23 (2000 random angular configurations)", ok)


if __name__ == '__main__':
    t = time.time()
    partA()
    partB()
    partC()
    partD()
    print(f"total {time.time()-t:.1f} s")
    print("ALL CHECKS PASSED" if not FAIL else f"FAILED: {FAIL}")
