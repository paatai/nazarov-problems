"""Checks for version 3 of the paper (the subsections on type (P_n)): the formulas as printed in the paper against
the certificates and the verifier of the fifth write-up.  Results are referred to by their LaTeX labels.

Run in a directory containing verify_cert.py, cert_F3.json, cert_P4.json, cert_P4_slice.json and the five
cert_P5_slice_u*.json files.  Uses sympy and the standard library.  Prints one line per check and ALL CHECKS PASSED
at the end.

 1. The kappa-form of the system of prop:Pnsystem, typed from the paper, equals the residuals printed by
    `verify_cert.py --dump` for N = 3 (theta = 1, masses free) and for N = 4 (Theta(1) of lem:klein, masses free).
 2. The kappa-forms eq:kappaforms hold identically for N = 3 and N = 4 with symbolic theta and masses.
 3. lem:rescale for N = 3 and N = 4 at random rational theta and rho, with the stated monomial factors.
 4. Prisms (rem:prismsystem) solve the system (N = 3, symbolic theta and masses).
 5. n = 3: the system of prop:Pnsystem with N = 2 gives the residuals of sec:P3 (up to sign); these vanish
    exactly on the solutions of eq:P3sys; the closed-form multipliers eq:P3mult agree with cert_F3.json; the
    identity eq:F3id holds with Q as stored; the stated properties of Q and Q_2 (thm:F3); rem:P3(d).
 6. The polynomial Q of cert_P4.json, expanded from the residuals of item 1: number of monomials, coefficient
    range, degrees, Q_3, the monomials in {a_l, kappa_l} or {a_0, kappa_0} alone, bidegree (4,2), S_3-invariance
    (thm:P4cert).
 7. In all seven certificates of the fifth write-up the multipliers of the diffuse equations have only
    nonpositive coefficients (rem:P4(c)).
 8. lem:klein: B^2 = A^2 + C^2, the five cross-ratios, Ptolemy's identity and the existence of rho at random angles.
"""
import json
import random
import subprocess
import sys
import itertools
from fractions import Fraction as Fr
import sympy as sp

FAILED = []


def report(name, ok, extra=''):
    print(f'{name}: {"OK" if ok else "FAIL"}{(" -- " + extra) if extra else ""}', flush=True)
    if not ok:
        FAILED.append(name)


# ---------------------------------------------------------------- the (P_n) system as printed
def syms(N, prefix=''):
    V = {}
    V['k0'] = sp.Symbol(prefix + 'k0')
    for nm in ['a0', 'd0', 'z3', 'sq']:
        V[nm] = sp.Symbol(prefix + nm)
    for b in ['k', 'x', 'y', 'a', 'w', 'v', 'e', 's']:
        for l in range(N):
            V[f'{b}{l+1}'] = sp.Symbol(f'{prefix}{b}{l+1}')
    return V


def system(N, th, V, masses_one=False):
    """Residuals 'left side minus right side' of the kappa-form; th(l, m) gives theta_lm (0-based l != m)."""
    L = range(N)
    oth = lambda l: [m for m in L if m != l]
    k0, a0, d0, z3 = V['k0'], V['a0'], V['d0'], V['z3']
    sq = 1 if masses_one else V['sq']
    k = [V[f'k{l+1}'] for l in L]; x = [V[f'x{l+1}'] for l in L]; y = [V[f'y{l+1}'] for l in L]
    a = [V[f'a{l+1}'] for l in L]; w = [V[f'w{l+1}'] for l in L]; v = [V[f'v{l+1}'] for l in L]
    d = [V[f'e{l+1}'] for l in L]
    s = [1 if masses_one else V[f's{l+1}'] for l in L]
    pairs = [(m, mm) for m in L for mm in L if m < mm]
    zeta0 = a0 + d0
    zeta = [sum(th(l, m) * a[m] for m in oth(l)) + d[l] for l in L]
    eta = [z3 + sum(v[m] for m in oth(l)) for l in L]
    xi = [y[l] + sum(th(l, m) * w[m] for m in oth(l)) for l in L]
    A0 = a0 + 4 * sum(s[l] * x[l] for l in L) + 4 * sum(th(m, mm) * s[m] * s[mm] for m, mm in pairs)
    A = [a[l] + 4 * sq * w[l] + 4 * s[l] * v[l] + 4 * sq * s[l] for l in L]
    H0 = z3 + sum(v) + sq
    H = [y[l] + x[l] + sum(th(l, m) * (w[m] + s[m]) for m in oth(l)) for l in L]
    sg0 = k0 + 4 * H0
    sg = [k[l] + 4 * H[l] for l in L]
    al = [sq + v[l] for l in L]
    be = [x[l] + sum(th(l, m) * s[m] for m in oth(l)) for l in L]
    Sl = [zeta[l] + 4 * al[l] * xi[l] + 4 * be[l] * eta[l] + 4 * al[l] * be[l] for l in L]
    h3 = d0 + 4 * sum(w[m] * (x[m] + y[m]) for m in L) + 4 * sum(th(m, mm) * w[m] * w[mm] for m, mm in pairs)
    gam = [4 * sq * (x[l] + y[l]) for l in L]
    dlt = [4 * s[l] * xi[l] for l in L]
    c0 = 4 * A0 * sg0
    c = [4 * A[l] * sg[l] for l in L]
    P = {}
    for l in L:
        P[f'C{l+1}'] = A0 * sg0 - A[l] * sg[l]
    P['At0'] = c0 * sq - (16 * sq**2 * zeta0 + 16 * sq * sum(A[m] * (x[m] + y[m]) for m in L)
                         + 4 * sum(th(m, mm) * A[m] * A[mm] for m, mm in pairs))
    for l in L:
        P[f'At{l+1}'] = c[l] * s[l] - (16 * s[l]**2 * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l]) + 4 * A0 * A[l])
    for l in L:
        P[f'L0_{l+1}'] = sg0 * x[l] - (Sl[l] - sum(th(l, m) * (A[m] + 4 * s[m] * eta[m]) for m in oth(l)))
    for l in L:
        P[f'Lp{l+1}'] = sg[l] * w[l] - (h3 + 4 * sum(s[m] * xi[m] for m in oth(l)))
    for l in L:
        P[f'Le{l+1}'] = sg[l] * v[l] - (Sl[l] - sum(th(l, m) * A[m] for m in oth(l)) - 4 * sq * (x[l] + y[l]))
    P['D0'] = c0 * z3 - (sg0**2 * a0 + 16 * sg0 * sum(s[m] * eta[m] * x[m] for m in L)
                        + 64 * sum(th(m, mm) * s[m] * s[mm] * eta[m] * eta[mm] for m, mm in pairs) - 16 * sq**2 * zeta0)
    for l in L:
        P[f'D{l+1}'] = c[l] * y[l] - (sg[l]**2 * a[l] + 4 * sg[l] * (gam[l] * w[l] + dlt[l] * v[l]) + 4 * gam[l] * dlt[l]
                                      - 16 * sum(th(l, m) * s[m]**2 * zeta[m] for m in oth(l)))
    aux = dict(eta=eta, xi=xi, A0=A0, A=A, H0=H0, H=H, s=s, sq=sq, x=x, y=y, w=w, v=v, d=d, k=k)
    return P, aux


def run_dump(N, theta=None):
    cmd = [sys.executable, 'verify_cert.py', '--dump', str(N)] + ([json.dumps(theta)] if theta is not None else [])
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def compare_with_dump(N, theta):
    dump = run_dump(N, theta)
    VARS = dump['variables']
    V = syms(N)
    gens = [V[nm] for nm in VARS]
    th = (lambda l, m: 1) if theta is None else (lambda l, m: theta[l][m])
    P, _ = system(N, th, V)
    ok = set(P) == set(dump['residuals'])
    bad = []
    for name, expr in P.items():
        mine = {tuple(e): int(c) for e, c in sp.Poly(sp.expand(expr), *gens).as_dict().items()}
        theirs = {}
        for e, c in dump['residuals'][name]:
            theirs[tuple(e)] = theirs.get(tuple(e), 0) + int(c)
        theirs = {e: c for e, c in theirs.items() if c}
        if mine != theirs:
            bad.append(name)
    return ok and not bad, bad, len(P)


print('1. system of prop:Pnsystem against verify_cert.py --dump')
ok, bad, n = compare_with_dump(3, None)
report('   N = 3, theta = 1, free masses', ok, f'{n} residuals identical' if ok else f'differ: {bad}')
THETA_U1 = [[0, 3, 5, 4], [3, 0, 4, 5], [5, 4, 0, 3], [4, 5, 3, 0]]
ok, bad, n = compare_with_dump(4, THETA_U1)
report('   N = 4, Theta(u=1), free masses', ok, f'{n} residuals identical' if ok else f'differ: {bad}')


# ---------------------------------------------------------------- 2. kappa-forms
def theta_symbols(N):
    T = {}
    for l in range(N):
        for m in range(l + 1, N):
            T[(l, m)] = T[(m, l)] = sp.Symbol(f't{l+1}{m+1}')
    return lambda l, m: T[(l, m)]


print('2. kappa-forms eq:kappaforms')
for N in (3, 4):
    V = syms(N)
    th = theta_symbols(N)
    P, X = system(N, th, V)
    L = range(N)
    oth = lambda l: [m for m in L if m != l]
    s, sq, x, y, w, v, d, k, eta, xi = (X[t] for t in ['s', 'sq', 'x', 'y', 'w', 'v', 'd', 'k', 'eta', 'xi'])
    allok = True
    for l in L:
        f0 = V['k0'] * x[l] - (d[l] + 4 * sq * y[l] + 4 * v[l] * xi[l])
        fe = k[l] * v[l] - (d[l] + 4 * x[l] * eta[l] + 4 * sum(th(l, m) * s[m] * (eta[l] - v[m]) for m in oth(l)))
        fp = k[l] * w[l] - (V['d0'] + 4 * sum(w[m] * (x[m] + y[m]) for m in oth(l))
                            + 4 * sum(th(m, mm) * w[m] * w[mm] for m in oth(l) for mm in oth(l) if m < mm)
                            + 4 * sum(s[m] * (xi[m] - th(l, m) * w[l]) for m in oth(l)))
        allok &= sp.expand(P[f'L0_{l+1}'] - f0) == 0
        allok &= sp.expand(P[f'Le{l+1}'] - fe) == 0
        allok &= sp.expand(P[f'Lp{l+1}'] - fp) == 0
        allok &= sp.expand(eta[l] - v[(l + 1) % N] - (V['z3'] + sum(v[mm] for mm in L if mm not in (l, (l + 1) % N)))) == 0
    report(f'   N = {N}, symbolic theta and masses', allok)


# ---------------------------------------------------------------- 3. rescaling lemma
print('3. lem:rescale')
rng = random.Random(20261210)
for N in (3, 4):
    for trial in range(2):
        theta = {}
        for l in range(N):
            for m in range(l + 1, N):
                theta[(l, m)] = theta[(m, l)] = sp.Rational(rng.randint(1, 9), rng.randint(1, 9))
        rho = [sp.Rational(rng.randint(1, 9), rng.randint(1, 9)) for _ in range(N)]
        Theta = {key: val * rho[key[0]] * rho[key[1]] for key, val in theta.items()}
        V = syms(N)
        W = syms(N, prefix='R')
        P_th, _ = system(N, lambda l, m: theta[(l, m)], V)
        P_Th, _ = system(N, lambda l, m: Theta[(l, m)], W)
        sub = {}
        for nm in ['k0', 'a0', 'd0', 'z3', 'sq']:
            sub[V[nm]] = W[nm]
        for l in range(N):
            r = rho[l]
            sub[V[f's{l+1}']] = r * W[f's{l+1}']
            sub[V[f'x{l+1}']] = W[f'x{l+1}'] / r
            sub[V[f'y{l+1}']] = W[f'y{l+1}'] / r
            sub[V[f'w{l+1}']] = r * W[f'w{l+1}']
            sub[V[f'a{l+1}']] = r * W[f'a{l+1}']
            sub[V[f'e{l+1}']] = W[f'e{l+1}'] / r
            sub[V[f'k{l+1}']] = W[f'k{l+1}'] / r
            sub[V[f'v{l+1}']] = W[f'v{l+1}']
        allok = True
        for name, expr in P_th.items():
            if name.startswith('At') and name != 'At0':
                f = rho[int(name[2:]) - 1]
            elif name.startswith('L0_'):
                f = 1 / rho[int(name[3:]) - 1]
            elif name.startswith('Le') or (name.startswith('D') and name != 'D0'):
                f = 1 / rho[int(name[2:] if name.startswith('Le') else name[1:]) - 1]
            else:
                f = 1
            allok &= sp.expand(expr.subs(sub, simultaneous=True) - f * P_Th[name]) == 0
        report(f'   N = {N}, random rational theta and rho, trial {trial + 1}', allok)
theta = {(0, 1): sp.Rational(3, 7), (0, 2): sp.Rational(5, 4), (1, 2): sp.Rational(2, 9)}
r = [sp.sqrt(theta[(1, 2)] / (theta[(0, 1)] * theta[(0, 2)])), sp.sqrt(theta[(0, 2)] / (theta[(0, 1)] * theta[(1, 2)])),
     sp.sqrt(theta[(0, 1)] / (theta[(0, 2)] * theta[(1, 2)]))]
report('   N = 3, rho_1^2 = theta_23/(theta_12 theta_13) gives Theta = 1',
       all(sp.simplify(theta[(l, m)] * r[l] * r[m] - 1) == 0 for (l, m) in theta))


# ---------------------------------------------------------------- 4. prisms
print('4. prisms solve the system (rem:prismsystem)')
N = 3
V = syms(N)
th = theta_symbols(N)
P, X = system(N, th, V)
sub = {V['z3']: 0, V['d0']: 0, V['k0']: 0}
for l in range(N):
    for b in 'yawve':
        sub[V[f'{b}{l+1}']] = 0
A0p = X['A0'].subs(sub)
for l in range(N):
    Hl = X['H'][l].subs(sub)
    sub[V[f'k{l+1}']] = A0p / V[f's{l+1}'] - 4 * Hl
report('   all residuals vanish', all(sp.simplify(e.subs(sub)) == 0 for e in P.values()))
report('   s_l kappa_l = a_0 + 4 sum_{m!=l} s_m x_m + 4 sum_{m<m\', m,m\'!=l} theta s_m s_m\' >= 0',
       sp.expand(V['s1'] * sub[V['k1']] - (V['a0'] + 4 * V['s2'] * V['x2'] + 4 * V['s3'] * V['x3']
                                           + 4 * th(1, 2) * V['s2'] * V['s3'])) == 0)


# ---------------------------------------------------------------- 5. n = 3
print('5. type (P_3)')
I3 = [1, 2, 3]
kap = {i: sp.Symbol(f'kappa{i}') for i in I3}
a = {i: sp.Symbol(f'a{i}') for i in I3}
z = {i: sp.Symbol(f'z{i}') for i in I3}
dd = {i: sp.Symbol(f'd{i}') for i in I3}
w = {(i, j): sp.Symbol(f'w{i}{j}') for i in I3 for j in I3 if i != j}
cS = sp.Symbol('c')
third = lambda i, j: 6 - i - j
oth3 = lambda i: [j for j in I3 if j != i]
A3 = {i: a[i] + sum(4 * w[(i, j)] for j in oth3(i)) + 4 for i in I3}
H3 = {i: z[i] + sum(w[(j, i)] for j in oth3(i)) + 1 for i in I3}
nu = lambda i, j: z[j] + w[(i, j)]
zeta3 = {i: a[i] + dd[i] for i in I3}
sig3 = {i: kap[i] + 4 * H3[i] for i in I3}
RC = {(i, j): A3[i] * sig3[i] - A3[j] * sig3[j] for i in I3 for j in I3 if i < j}
RK = {}
RL = {}
RD = {}
for i in I3:
    j, k = oth3(i)
    RK[i] = 16 * zeta3[i] + 16 * (A3[j] * nu(i, j) + A3[k] * nu(i, k)) + 4 * A3[j] * A3[k] - 4 * A3[i] * sig3[i]
    RD[i] = (a[i] * (sig3[i]**2 - 16) + 16 * sig3[i] * (w[(k, i)] * w[(i, j)] + w[(j, i)] * w[(i, k)]) + 64 * w[(k, i)] * w[(j, i)]
             - 16 * dd[i] - z[i] * (16 * kap[i] + 64 + 4 * a[i] * sig3[i]))
for i in I3:
    for j in oth3(i):
        k = third(i, j)
        RL[(i, j)] = kap[i] * w[(i, j)] - dd[k] - 4 * z[j] * (1 + w[(j, i)]) - 4 * w[(j, i)] * w[(k, j)]

# eq:P3sys as printed, with kappa_i := c/(4A_i) - 4H_i
sigc = {i: cS / (4 * A3[i]) for i in I3}
kapc = {i: sigc[i] - 4 * H3[i] for i in I3}
condA = {}
condL = {}
condD = {}
for i in I3:
    j, k = oth3(i)
    condA[i] = cS - (16 * zeta3[i] + 16 * (A3[j] * nu(i, j) + A3[k] * nu(i, k)) + 4 * A3[j] * A3[k])
    condD[i] = cS * z[i] - (sigc[i]**2 * a[i] - 16 * zeta3[i] + 16 * sigc[i] * (nu(k, i) * w[(i, j)] + nu(j, i) * w[(i, k)])
                            + 64 * nu(k, i) * nu(j, i))
for i in I3:
    for j in oth3(i):
        k = third(i, j)
        condL[(i, j)] = kapc[i] * w[(i, j)] - (dd[k] + 4 * w[(j, i)] * nu(k, j) + 4 * z[j])
subk = {kap[i]: kapc[i] for i in I3}
ok = all(sp.simplify(RK[i].subs(subk) + condA[i]) == 0 for i in I3)
ok &= all(sp.simplify(RL[key].subs(subk) - condL[key]) == 0 for key in RL)
ok &= all(sp.simplify(RD[i].subs(subk) + condD[i]) == 0 for i in I3)
ok &= all(sp.simplify(RC[key].subs(subk)) == 0 for key in RC)
report('   residuals of sec:P3 vanish exactly on solutions of eq:P3sys: K_i = -(A_i), L_ij = (L_ij), D_i = -(D_i), C_ij = 0', ok)

# eq:P3sys is the system of prop:Pnsystem with N = 2, theta_12 = 1, masses 1, in kappa-form
Vg = syms(2)
Pg, _ = system(2, lambda l, m: 1, Vg, masses_one=True)
mapg = {Vg['k0']: kap[3], Vg['k1']: kap[2], Vg['k2']: kap[1], Vg['a0']: a[3], Vg['d0']: dd[3], Vg['z3']: z[3],
        Vg['x1']: w[(3, 2)], Vg['x2']: w[(3, 1)], Vg['y1']: z[2], Vg['y2']: z[1], Vg['a1']: a[2], Vg['a2']: a[1],
        Vg['w1']: w[(2, 1)], Vg['w2']: w[(1, 2)], Vg['v1']: w[(2, 3)], Vg['v2']: w[(1, 3)], Vg['e1']: dd[1], Vg['e2']: dd[2]}
targets = {f'C_{i}{j}': e for (i, j), e in RC.items()}
targets.update({f'K_{i}': e for i, e in RK.items()})
targets.update({f'L_{i}{j}': e for (i, j), e in RL.items()})
targets.update({f'D_{i}': e for i, e in RD.items()})
# compare in the c-form: kappa_0 = c/(4A_0) - 4H_0, kappa_l = c/(4A_l) - 4H_l, so that the (C_l) vanish
_, Xg = system(2, lambda l, m: 1, Vg, masses_one=True)
csub = {Vg['k0']: cS / (4 * Xg['A0']) - 4 * Xg['H0']}
for l in range(2):
    csub[Vg[f'k{l+1}']] = cS / (4 * Xg['A'][l]) - 4 * Xg['H'][l]
conds = {f'(A_{i})': e for i, e in condA.items()}
conds.update({f'(L_{i}{j})': e for (i, j), e in condL.items()})
conds.update({f'(D_{i})': e for i, e in condD.items()})
match = {}
okC = True
for name, expr in Pg.items():
    ge = sp.together(expr.subs(csub, simultaneous=True).subs(mapg, simultaneous=True))
    if name.startswith('C'):
        okC &= sp.simplify(ge) == 0
        continue
    for nm, ce in conds.items():
        if sp.simplify(ge - ce) == 0:
            match[name] = nm
            break
report('   prop:Pnsystem with N = 2 and c = 4A_0 sigma_0 = 4A_l sigma_l is exactly eq:P3sys (the C_l vanish)',
       okC and len(match) == 12 and len(set(match.values())) == 12, ', '.join(f'{k}={v}' for k, v in match.items()))

# closed-form multipliers eq:P3mult
lam = {}
for i in I3:
    lam[f'D_{i}'] = 4 * A3[i]
for i in I3:
    for j in oth3(i):
        k = third(i, j)
        S = w[(i, j)] + w[(j, k)] + w[(k, i)]
        lam[f'L_{i}{j}'] = 8 * (4 * dd[k] - A3[j] * kap[j] - 16 * (1 + S))
tau = lambda i, j: (a[j] * (sig3[j] + 4 + 4 * w[(i, third(i, j))]) + 4 * dd[i] + 4 * kap[third(i, j)] * w[(third(i, j), i)]
                    + 16 * w[(i, j)] * w[(j, third(i, j))] + 16 * w[(i, third(i, j))])
for (i, j) in RC:
    lam[f'C_{i}{j}'] = 2 * (tau(i, j) - tau(j, i))
for i in I3:
    j, k = oth3(i)
    lam[f'K_{i}'] = (4 * dd[i] + 2 * a[i] * (w[(j, i)] + w[(k, i)]) + sp.Rational(1, 2) * a[j] * (sig3[j] + 4)
                     + sp.Rational(1, 2) * a[k] * (sig3[k] + 4) - 2 * (kap[j] + 4) * w[(j, k)] - 2 * (kap[k] + 4) * w[(k, j)])
cert = json.load(open('cert_F3.json'))
loc = {nm: sp.Symbol(nm) for nm in cert['variables']}
to_paper = {}
for i in range(3):
    to_paper[loc[f'k{i}']] = kap[i + 1]
    to_paper[loc[f'a{i}']] = a[i + 1]
    to_paper[loc[f'z{i}']] = z[i + 1]
    to_paper[loc[f'd{i}']] = dd[i + 1]
    for j in range(3):
        if i != j:
            to_paper[loc[f'w{i}{j}']] = w[(i + 1, j + 1)]
keymap = {}
for i in range(3):
    keymap[f'K{i}'] = f'K_{i+1}'
    keymap[f'D{i}'] = f'D_{i+1}'
    for j in range(3):
        if i != j:
            keymap[f'L{i}{j}'] = f'L_{i+1}{j+1}'
            if i < j:
                keymap[f'C{i}{j}'] = f'C_{i+1}{j+1}'
okm = set(keymap[kk] for kk in cert['multipliers']) == set(lam)
for kk, sexpr in cert['multipliers'].items():
    ce = sp.sympify(sexpr, locals=loc).subs(to_paper, simultaneous=True)
    okm &= sp.expand(ce - lam[keymap[kk]]) == 0
report('   closed-form multipliers eq:P3mult equal those of cert_F3.json (15 multipliers)', okm)
Qexpr = sp.expand(sum(lam[nm] * targets[nm] for nm in lam))
gens3 = [kap[i] for i in I3] + [a[i] for i in I3] + [w[key] for key in sorted(w)] + [z[i] for i in I3] + [dd[i] for i in I3]
Qd = {e: c for e, c in sp.Poly(Qexpr, *gens3).as_dict().items()}
order = ([f'k{i}' for i in range(3)] + [f'a{i}' for i in range(3)]
         + [f'w{i}{j}' for (i, j) in sorted((i - 1, j - 1) for (i, j) in w)] + [f'z{i}' for i in range(3)] + [f'd{i}' for i in range(3)])
idx = [cert['variables'].index(nm) for nm in order]
Qstored = {}
for e, c in cert['Q_terms']:
    Qstored[tuple(e[t] for t in idx)] = sp.Integer(c)
report('   identity eq:F3id: expansion equals the stored Q', Qd == Qstored)
coeffs = list(Qd.values())
degs = {}
for e in Qd:
    degs[sum(e)] = degs.get(sum(e), 0) + 1
report('   Q: 677 monomials, integer coefficients 2..1536, degrees {2: 45, 3: 266, 4: 366}',
       len(Qd) == 677 and all(c.is_integer for c in coeffs) and min(coeffs) == 2 and max(coeffs) == 1536
       and degs == {2: 45, 3: 266, 4: 366}, f'{len(Qd)} monomials, min {min(coeffs)}, max {max(coeffs)}, {dict(sorted(degs.items()))}')
perm_ok = True
for p in itertools.permutations(I3):
    pm = {i: p[i - 1] for i in I3}
    sub = {}
    for i in I3:
        sub[kap[i]] = kap[pm[i]]; sub[a[i]] = a[pm[i]]; sub[z[i]] = z[pm[i]]; sub[dd[i]] = dd[pm[i]]
    for (i, j) in w:
        sub[w[(i, j)]] = w[(pm[i], pm[j])]
    perm_ok &= sp.expand(Qexpr.subs(sub, simultaneous=True) - Qexpr) == 0
report('   Q is invariant under the permutations of {1,2,3}', perm_ok)
Q2 = sp.Add(*[c * sp.Mul(*[g**ei for g, ei in zip(gens3, e)]) for e, c in Qd.items() if sum(e) == 2])
orderings = list(itertools.permutations(I3))
Q2typed = (1024 * sum(w[(i, j)] * w[(j, k)] for (i, j, k) in orderings)
           + 512 * sum(w[(i, j)] * z[k] for (i, j, k) in orderings)
           + 256 * sum(dd[i] * w[(j, i)] for i in I3 for j in I3 if i != j)
           + 256 * sum(a[i] * a[j] for i in I3 for j in I3 if i < j)
           + 256 * sum(a[i] * z[j] for i in I3 for j in I3 if i != j)
           + 96 * sum(a[i] * dd[j] for i in I3 for j in I3 if i != j)
           + 384 * sum(a[i] * sum(w[(l, q)] for l in I3 if l != i for q in I3 if q != l) for i in I3))
report('   Q_2 as printed in thm:F3', sp.expand(Q2 - Q2typed) == 0)
# near-cube expansion, rem:P3(d)
t = sp.Symbol('t')
scal = {}
for i in I3:
    scal[a[i]] = t * a[i]; scal[kap[i]] = t * kap[i]; scal[z[i]] = t**2 * z[i]; scal[dd[i]] = t**2 * dd[i]
for key in w:
    scal[w[key]] = t * w[key]
comb = sum(RD[i] for i in I3) - 8 * sum(RL[key] for key in RL)
ser = sp.expand(comb.subs(scal, simultaneous=True))
low = [sp.expand(ser.coeff(t, 0)), sp.expand(ser.coeff(t, 1))]
lead = ser.coeff(t, 2)
k0sub = {kap[i]: a[oth3(i)[0]] + a[oth3(i)[1]] + 4 * w[(oth3(i)[0], oth3(i)[1])] + 4 * w[(oth3(i)[1], oth3(i)[0])] for i in I3}
Klow = all(sp.expand(sp.expand(RK[i].subs(scal, simultaneous=True)).coeff(t, 1)
                     - 16 * (k0sub[kap[i]] - kap[i])) == 0 and sp.expand(RK[i].subs(scal, simultaneous=True)).coeff(t, 0) == 0
           for i in I3)
lead_sub = sp.expand(lead.subs(k0sub, simultaneous=True))
typed = (16 * sum(a[i] * a[j] for i in I3 for j in I3 if i < j)
         + 24 * sum(a[i] * sum(w[(p, q)] for p in I3 if p != i for q in I3 if q != p) for i in I3)
         + 64 * sum(w[(p, q)] * w[(q, r)] for (p, q, r) in orderings))
report('   rem:P3(d): weight-1 part of K_i = 16(a_j + a_k + 4w^j_k + 4w^k_j - kappa_i); lowest part as printed',
       Klow and low == [0, 0] and sp.expand(lead_sub - typed) == 0)
cube = {kap[i]: 0 for i in I3}
cube.update({a[i]: 0 for i in I3}); cube.update({z[i]: 0 for i in I3}); cube.update({dd[i]: 0 for i in I3})
cube.update({w[key]: 0 for key in w})
report('   at the cube lambda_D = 16 and lambda_L = -128',
       all(lam[f'D_{i}'].subs(cube) == 16 for i in I3) and all(lam[f'L_{i}{j}'].subs(cube) == -128 for (i, j) in RL))


# ---------------------------------------------------------------- 6. Q of cert_P4.json
print('6. the polynomial Q of cert_P4.json')


def sparse_from_dump(res):
    out = {}
    for e, c in res:
        out[tuple(e)] = out.get(tuple(e), 0) + int(c)
    return {e: c for e, c in out.items() if c}


dump = run_dump(3)
VARS = dump['variables']
cert4 = json.load(open('cert_P4.json'))
assert cert4['variables'] == VARS
Q = {}
for name, mult in cert4['multipliers'].items():
    R = sparse_from_dump(dump['residuals'][name])
    for e1, c1 in mult:
        for e2, c2 in R.items():
            e = tuple(p + q for p, q in zip(e1, e2))
            Q[e] = Q.get(e, 0) + int(c1) * c2
Q = {e: c for e, c in Q.items() if c}
vals = list(Q.values())
degs = {}
for e in Q:
    degs[sum(e)] = degs.get(sum(e), 0) + 1
report('   2229 monomials, coefficients 64..420864, degrees {3: 9, 4: 303, 5: 1014, 6: 903}',
       len(Q) == 2229 and min(vals) == 64 and max(vals) == 420864 and degs == {3: 9, 4: 303, 5: 1014, 6: 903},
       f'{len(Q)} monomials, min {min(vals)}, max {max(vals)}, {dict(sorted(degs.items()))}')
ix = {nm: i for i, nm in enumerate(VARS)}


def mono(**pw):
    e = [0] * len(VARS)
    for nm, p in pw.items():
        e[ix[nm]] = p
    return tuple(e)


Q3 = {e: c for e, c in Q.items() if sum(e) == 3}
Q3typed = {}
for (l, m) in [(1, 2), (1, 3), (2, 3)]:
    Q3typed[mono(**{'a0': 1, f'a{l}': 1, f'a{m}': 1})] = 16 * 568
    Q3typed[mono(**{'d0': 1, f'a{l}': 1, f'a{m}': 1})] = 16 * 244
for l in (1, 2, 3):
    Q3typed[mono(**{'a0': 1, f'a{l}': 1, f'e{l}': 1})] = 16 * 291
report('   Q_3 as printed in thm:P4cert', Q3 == Q3typed)
alone = {}
for e, c in Q.items():
    used = {VARS[i] for i, p in enumerate(e) if p}
    for l in ('0', '1', '2', '3'):
        if used <= {f'a{l}', f'k{l}'}:
            alone[e] = c
expected = {mono(**{f'a{l}': 2, f'k{l}': 2}): 288 for l in (1, 2, 3)}
expected[mono(a0=2, k0=2)] = 480
report('   the only monomials in {a_l, kappa_l} or {a_0, kappa_0} alone: 288 a_l^2 kappa_l^2, 480 a_0^2 kappa_0^2', alone == expected)
BW = {}
for nm in VARS:
    if nm in ('sq', 'z3', 'k0') or nm.startswith('v'):
        BW[nm] = (0, 1)
    elif nm in ('a0', 'd0'):
        BW[nm] = (2, 0)
    elif nm[0] in 'ae':
        BW[nm] = (1, 1)
    else:
        BW[nm] = (1, 0)
bid = {(sum(p * BW[VARS[i]][0] for i, p in enumerate(e)), sum(p * BW[VARS[i]][1] for i, p in enumerate(e))) for e in Q}
report('   Q is bihomogeneous of bidegree (4,2)', bid == {(4, 2)}, str(bid))
inv = True
for p in itertools.permutations((1, 2, 3)):
    newpos = list(range(len(VARS)))
    for i, nm in enumerate(VARS):
        if nm[-1] in '123' and nm not in ('z3',):
            newpos[i] = ix[nm[:-1] + str(p[int(nm[-1]) - 1])]
    Qp = {}
    for e, c in Q.items():
        f = [0] * len(VARS)
        for i, q in enumerate(e):
            f[newpos[i]] += q
        Qp[tuple(f)] = c
    inv &= Qp == Q
report('   Q is invariant under the permutations of {1,2,3}', inv)


# ---------------------------------------------------------------- 7. signs of the diffuse multipliers
print('7. multipliers of the diffuse equations')
files = ['cert_P4.json', 'cert_P4_slice.json', 'cert_P5_slice_u1o10.json', 'cert_P5_slice_u1o4.json',
         'cert_P5_slice_u1o2.json', 'cert_P5_slice_u1.json', 'cert_P5_slice_u4o3.json']
for fn in files:
    cj = json.load(open(fn))
    dnames = [nm for nm in cj['multipliers'] if nm.startswith('D')]
    nonpos = all(int(c) <= 0 for nm in dnames for e, c in cj['multipliers'][nm])
    nterms = sum(len(cj['multipliers'][nm]) for nm in dnames)
    report(f'   {fn}: all coefficients of the multipliers of {",".join(dnames)} are <= 0', nonpos, f'{nterms} terms')


# ---------------------------------------------------------------- 8. lem:klein
print('8. lem:klein (normal form for N = 4)')
u = sp.Symbol('u')
Au, Bu, Cu = u**2 + 2 * u, u**2 + 2 * u + 2, 2 * u + 2
report('   B^2 = A^2 + C^2', sp.expand(Bu**2 - Au**2 - Cu**2) == 0)
cr = [sp.nsimplify((Au / Bu)**2).subs(u, uu) for uu in (sp.Rational(1, 10), sp.Rational(1, 4), sp.Rational(1, 2), 1, sp.Rational(4, 3))]
report('   cross-ratios (A/B)^2 at u = 1/10, 1/4, 1/2, 1, 4/3',
       cr == [sp.Rational(441, 48841), sp.Rational(81, 1681), sp.Rational(25, 169), sp.Rational(9, 25), sp.Rational(400, 841)],
       ', '.join(str(c) for c in cr))
report('   Theta(1) = (A, B, C) = (3, 5, 4), as in cert_P5_slice_u1.json',
       (Au.subs(u, 1), Bu.subs(u, 1), Cu.subs(u, 1)) == (3, 5, 4)
       and json.load(open('cert_P5_slice_u1.json'))['theta'] == THETA_U1)
import math
worst = 0.0
for trial in range(200):
    ph = sorted(rng.uniform(0, math.pi) for _ in range(4))
    if min(ph[i + 1] - ph[i] for i in range(3)) < 1e-3 or ph[3] - ph[0] > math.pi - 1e-3:
        continue
    T = lambda l, m: abs(math.sin(ph[l] - ph[m]))
    al, be, ga = math.sqrt(T(0, 1) * T(2, 3)), math.sqrt(T(0, 2) * T(1, 3)), math.sqrt(T(0, 3) * T(1, 2))
    worst = max(worst, abs(be**2 - al**2 - ga**2))
    q = al / be
    uu = -1 + math.sqrt(1 + 2 * q / (1 - q))
    A_, B_, C_ = uu**2 + 2 * uu, uu**2 + 2 * uu + 2, 2 * uu + 2
    Th = {(0, 1): A_, (2, 3): A_, (0, 2): B_, (1, 3): B_, (0, 3): C_, (1, 2): C_}
    lr = {key: math.log(Th[key] / T(*key)) for key in Th}
    r0 = 0.5 * (lr[(0, 1)] + lr[(0, 2)] - lr[(1, 2)])
    r1 = lr[(0, 1)] - r0
    r2 = lr[(0, 2)] - r0
    r3 = lr[(0, 3)] - r0
    rr = [r0, r1, r2, r3]
    worst = max(worst, max(abs(rr[l] + rr[m] - lr[(l, m)]) for (l, m) in Th))
report('   Ptolemy and existence of rho at 200 random angular configurations (max error)', worst < 1e-9, f'{worst:.2e}')

print()
print('ALL CHECKS PASSED' if not FAILED else 'FAILED: ' + ', '.join(FAILED))
