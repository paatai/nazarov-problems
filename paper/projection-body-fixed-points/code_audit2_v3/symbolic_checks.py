"""Paper audit 2 (version 3): symbolic checks of Section 4.7-4.9 (computer algebra; formulas transcribed from main.tex).

 (1) the kappa-forms (4.19) equal the line equations of Proposition 4.18 with sigma = kappa + 4H, for symbolic theta
     (N = 2, 3, 4), and the positivity rewriting of eta_l - v_m and xi_m - theta_lm w_l;
 (2) Proposition 4.18 at N = 2 (p1 = e1, p2 = e2, C0 = C3, D1 = C2, D2 = C1, masses 1) equals (4.23), in c-form;
 (3) Lemma 4.30: residual scaling for symbolic theta and rho, N = 2, 3 (and N = 4, 5 at random rational points);
 (4) Remark 4.22: the prisms solve the system with kappa_0 = 0 and c = 16 s0 A0 (symbolic, N = 2, 3, 4);
 (5) Remark 4.29(d): the lowest-weight computation near the cube.
"""
import itertools
import random
from fractions import Fraction

import sympy as sp


def sysN(N, theta, sym=None, cform=False, c=None):
    """Return residual dict (left minus right) of Proposition 4.18 as typeset; kappa-form unless cform."""
    L = list(range(1, N + 1))
    S = sym
    k0, a0, d0, z3, s0 = S["k0"], S["a0"], S["d0"], S["z3"], S["s0"]
    k = {l: S["k%d" % l] for l in L}
    x = {l: S["x%d" % l] for l in L}
    y = {l: S["y%d" % l] for l in L}
    a = {l: S["a%d" % l] for l in L}
    w = {l: S["w%d" % l] for l in L}
    v = {l: S["v%d" % l] for l in L}
    d = {l: S["d%d" % l] for l in L}
    s = {l: S["s%d" % l] for l in L}
    th = lambda l, m: theta[(min(l, m), max(l, m))]  # noqa: E731
    oth = lambda l: [m for m in L if m != l]  # noqa: E731
    pairs = [(m, mm) for m in L for mm in L if m < mm]
    H0 = z3 + sum(v[l] for l in L) + s0
    H = {l: y[l] + x[l] + sum(th(l, m) * (w[m] + s[m]) for m in oth(l)) for l in L}
    A0 = a0 + 4 * sum(s[l] * x[l] for l in L) + 4 * sum(th(l, m) * s[l] * s[m] for (l, m) in pairs)
    A = {l: a[l] + 4 * s0 * w[l] + 4 * s[l] * v[l] + 4 * s0 * s[l] for l in L}
    if cform:
        sig0 = c / (4 * A0)
        sig = {l: c / (4 * A[l]) for l in L}
        c0 = c
        cl = {l: c for l in L}
    else:
        sig0 = k0 + 4 * H0
        sig = {l: k[l] + 4 * H[l] for l in L}
        c0 = 4 * A0 * sig0
        cl = {l: 4 * A[l] * sig[l] for l in L}
    zeta0 = a0 + d0
    zeta = {l: sum(th(l, m) * a[m] for m in oth(l)) + d[l] for l in L}
    eta = {l: z3 + sum(v[m] for m in oth(l)) for l in L}
    xi = {l: y[l] + sum(th(l, m) * w[m] for m in oth(l)) for l in L}
    gam = {l: 4 * s0 * (x[l] + y[l]) for l in L}
    dlt = {l: 4 * s[l] * xi[l] for l in L}
    alp = {l: s0 + v[l] for l in L}
    bet = {l: x[l] + sum(th(l, m) * s[m] for m in oth(l)) for l in L}
    Sl = {l: zeta[l] + 4 * alp[l] * xi[l] + 4 * bet[l] * eta[l] + 4 * alp[l] * bet[l] for l in L}
    h3 = d0 + 4 * sum(w[m] * (x[m] + y[m]) for m in L) + 4 * sum(th(m, mm) * w[m] * w[mm] for (m, mm) in pairs)
    P = {}
    if not cform:
        for l in L:
            P["C%d" % l] = A0 * sig0 - A[l] * sig[l]
    P["At0"] = c0 * s0 - (16 * s0 ** 2 * zeta0 + 16 * s0 * sum(A[m] * (x[m] + y[m]) for m in L)
                          + 4 * sum(th(m, mm) * A[m] * A[mm] for (m, mm) in pairs))
    for l in L:
        P["At%d" % l] = cl[l] * s[l] - (16 * s[l] ** 2 * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l]) + 4 * A0 * A[l])
        P["L0_%d" % l] = sig0 * x[l] - (Sl[l] - sum(th(l, m) * (A[m] + 4 * s[m] * eta[m]) for m in oth(l)))
        P["Lp%d" % l] = sig[l] * w[l] - (h3 + 4 * sum(s[m] * xi[m] for m in oth(l)))
        P["Le%d" % l] = sig[l] * v[l] - (Sl[l] - sum(th(l, m) * A[m] for m in oth(l)) - 4 * s0 * (x[l] + y[l]))
        P["D%d" % l] = cl[l] * y[l] - (sig[l] ** 2 * a[l] + 4 * sig[l] * (gam[l] * w[l] + dlt[l] * v[l]) + 4 * gam[l] * dlt[l]
                                       - 16 * sum(th(l, m) * s[m] ** 2 * zeta[m] for m in oth(l)))
    P["D0"] = c0 * z3 - (sig0 ** 2 * a0 + 16 * sig0 * sum(s[m] * eta[m] * x[m] for m in L)
                         + 64 * sum(th(m, mm) * s[m] * s[mm] * eta[m] * eta[mm] for (m, mm) in pairs) - 16 * s0 ** 2 * zeta0)
    aux = dict(H0=H0, H=H, A0=A0, A=A, zeta=zeta, eta=eta, xi=xi, sig0=sig0, sig=sig)
    return P, aux


def symbols(N):
    names = ["k0", "a0", "d0", "z3", "s0"] + [p + str(l) for l in range(1, N + 1) for p in "kxyawvds"]
    return {n: sp.Symbol(n, positive=True) for n in names}


def thetas(N):
    return {(l, m): sp.Symbol("t%d%d" % (l, m), positive=True) for l in range(1, N + 1) for m in range(l + 1, N + 1)}


results = []


def report(name, ok):
    results.append(ok)
    print(("PASS  " if ok else "FAIL  ") + name, flush=True)


# (1) kappa-forms (4.19) for symbolic theta
for N in (2, 3, 4):
    S = symbols(N)
    T = thetas(N)
    P, aux = sysN(N, T, S)
    th = lambda l, m: T[(min(l, m), max(l, m))]  # noqa: E731
    L = range(1, N + 1)
    ok = True
    for l in L:
        oth = [m for m in L if m != l]
        r1 = S["k0"] * S["x%d" % l] - (S["d%d" % l] + 4 * S["s0"] * S["y%d" % l] + 4 * S["v%d" % l] * aux["xi"][l])
        r2 = S["k%d" % l] * S["v%d" % l] - (S["d%d" % l] + 4 * S["x%d" % l] * aux["eta"][l]
                                            + 4 * sum(th(l, m) * S["s%d" % m] * (aux["eta"][l] - S["v%d" % m]) for m in oth))
        r3 = S["k%d" % l] * S["w%d" % l] - (S["d0"] + 4 * sum(S["w%d" % m] * (S["x%d" % m] + S["y%d" % m]) for m in oth)
                                            + 4 * sum(th(m, mm) * S["w%d" % m] * S["w%d" % mm] for m in oth for mm in oth if m < mm)
                                            + 4 * sum(S["s%d" % m] * (aux["xi"][m] - th(l, m) * S["w%d" % l]) for m in oth))
        ok &= sp.expand(P["L0_%d" % l] - r1) == 0
        ok &= sp.expand(P["Le%d" % l] - r2) == 0
        ok &= sp.expand(P["Lp%d" % l] - r3) == 0
        for m in oth:
            ok &= sp.expand(aux["eta"][l] - S["v%d" % m] - (S["z3"] + sum(S["v%d" % q] for q in L if q not in (l, m)))) == 0
            ok &= sp.expand(aux["xi"][m] - th(l, m) * S["w%d" % l]
                            - (S["y%d" % m] + sum(th(m, q) * S["w%d" % q] for q in L if q not in (m, l)))) == 0
    report("(1) kappa-forms (4.19) == line equations with sigma = kappa + 4H, symbolic theta, N = %d" % N, ok)

# (2) N = 2 reduction to (4.23), c-form
S = symbols(2)
c = sp.Symbol("c", positive=True)
P, aux = sysN(2, {(1, 2): 1}, S, cform=True, c=c)
one = {S["s0"]: 1, S["s1"]: 1, S["s2"]: 1}
# C-notation symbols
aC = {i: sp.Symbol("A_%d" % i) for i in (1, 2, 3)}  # placeholders not used
a = {i: sp.Symbol("a%d_" % i, positive=True) for i in (1, 2, 3)}
z = {i: sp.Symbol("z%d_" % i, positive=True) for i in (1, 2, 3)}
dd = {i: sp.Symbol("d%d_" % i, positive=True) for i in (1, 2, 3)}
w = {(i, j): sp.Symbol("w%d%d_" % (i, j), positive=True) for i in (1, 2, 3) for j in (1, 2, 3) if i != j}
mp = {S["a0"]: a[3], S["d0"]: dd[3], S["z3"]: z[3], S["x1"]: w[3, 2], S["x2"]: w[3, 1], S["y1"]: z[2], S["y2"]: z[1],
      S["a1"]: a[2], S["a2"]: a[1], S["w1"]: w[2, 1], S["w2"]: w[1, 2], S["v1"]: w[2, 3], S["v2"]: w[1, 3],
      S["d1"]: dd[1], S["d2"]: dd[2]}
mp.update(one)


def oth3(i):
    return [x for x in (1, 2, 3) if x != i]


A3, H3, sg3 = {}, {}, {}
for i in (1, 2, 3):
    j, kk = oth3(i)
    A3[i] = a[i] + 4 * w[i, j] + 4 * w[i, kk] + 4
    H3[i] = z[i] + w[j, i] + w[kk, i] + 1
    sg3[i] = c / (4 * A3[i])
nu = lambda i, j: z[j] + w[i, j]  # noqa: E731
E423 = {}
for i in (1, 2, 3):
    j, kk = oth3(i)
    E423["A%d" % i] = c - (16 * (a[i] + dd[i]) + 16 * (A3[j] * nu(i, j) + A3[kk] * nu(i, kk)) + 4 * A3[j] * A3[kk])
    E423["D%d" % i] = c * z[i] - (sg3[i] ** 2 * a[i] - 16 * (a[i] + dd[i]) + 16 * sg3[i] * (nu(kk, i) * w[i, j] + nu(j, i) * w[i, kk])
                                  + 64 * nu(kk, i) * nu(j, i))
    for jj in oth3(i):
        k3 = 6 - i - jj
        kap = sg3[i] - 4 * H3[i]
        E423["L%d%d" % (i, jj)] = kap * w[i, jj] - (dd[k3] + 4 * w[jj, i] * nu(k3, jj) + 4 * z[jj])
corr = {"At0": "A3", "At1": "A1", "At2": "A2", "L0_1": "L32", "L0_2": "L31", "Lp1": "L21", "Le1": "L23", "Lp2": "L12",
        "Le2": "L13", "D0": "D3", "D1": "D2", "D2": "D1"}
ok = True
for gk, ck in corr.items():
    diff = sp.simplify(sp.together(P[gk].subs(mp) - E423[ck]))
    if diff != 0:
        ok = False
        print("   mismatch", gk, ck, diff)
report("(2) Proposition 4.18 at N = 2 (masses 1, p1 = e1, p2 = e2) equals the twelve conditions (4.23), c-form, identically", ok)
report("(2') the correspondence of the 12 equations is a bijection", sorted(corr.values()) == sorted(E423.keys()))

# (3) Lemma 4.30
def rescale_check(N, symbolic=True, trials=3):
    L = list(range(1, N + 1))
    S = symbols(N)
    if symbolic:
        T = thetas(N)
        rho = {l: sp.Symbol("r%d" % l, positive=True) for l in L}
        cases = [(T, rho)]
    else:
        cases = []
        rng = random.Random(1234 + N)
        for _ in range(trials):
            T = {(l, m): sp.Rational(rng.randint(1, 30), rng.randint(1, 30)) for l in L for m in L if l < m}
            rho = {l: sp.Rational(rng.randint(1, 20), rng.randint(1, 20)) for l in L}
            cases.append((T, rho))
    allok = True
    for T, rho in cases:
        P, _ = sysN(N, T, S)
        Th = {(l, m): T[(l, m)] * rho[l] * rho[m] for (l, m) in T}
        new = {n: sp.Symbol(n + "_n", positive=True) for n in S}
        Pn, _ = sysN(N, Th, new)
        sub = {S["s0"]: new["s0"], S["k0"]: new["k0"], S["a0"]: new["a0"], S["d0"]: new["d0"], S["z3"]: new["z3"]}
        for l in L:
            sub.update({S["s%d" % l]: rho[l] * new["s%d" % l], S["x%d" % l]: new["x%d" % l] / rho[l],
                        S["y%d" % l]: new["y%d" % l] / rho[l], S["w%d" % l]: rho[l] * new["w%d" % l],
                        S["a%d" % l]: rho[l] * new["a%d" % l], S["d%d" % l]: new["d%d" % l] / rho[l],
                        S["k%d" % l]: new["k%d" % l] / rho[l], S["v%d" % l]: new["v%d" % l]})
        for key, pol in P.items():
            if key.startswith("At") and key != "At0":
                f = rho[int(key[2:])]
            elif key.startswith("L0_"):
                f = 1 / rho[int(key[3:])]
            elif key.startswith("Le"):
                f = 1 / rho[int(key[2:])]
            elif key.startswith("D") and key != "D0":
                f = 1 / rho[int(key[1:])]
            else:
                f = 1
            if sp.expand(pol.subs(sub, simultaneous=True) - f * Pn[key]) != 0:
                allok = False
                print("   Lemma 4.30 mismatch", N, key)
    return allok


report("(3) Lemma 4.30, symbolic theta and rho, N = 2", rescale_check(2, True))
report("(3) Lemma 4.30, symbolic theta and rho, N = 3", rescale_check(3, True))
report("(3) Lemma 4.30, random rational theta and rho, N = 4 (3 trials)", rescale_check(4, False, 3))
report("(3) Lemma 4.30, random rational theta and rho, N = 5 (2 trials)", rescale_check(5, False, 2))
# second statement of Lemma 4.30 for N = 3
t12, t13, t23 = sp.symbols("t12 t13 t23", positive=True)
r1 = sp.sqrt(t23 / (t12 * t13))
r2 = sp.sqrt(t13 / (t12 * t23))
r3 = sp.sqrt(t12 / (t13 * t23))
report("(3') Lemma 4.30, N = 3: rho_1^2 = theta_23/(theta_12 theta_13) and cyclically gives Theta = 1",
       all(sp.simplify(e) == 1 for e in (t12 * r1 * r2, t13 * r1 * r3, t23 * r2 * r3)))

# (4) Remark 4.22: prisms
for N in (2, 3, 4):
    S = symbols(N)
    T = thetas(N)
    P, aux = sysN(N, T, S)
    L = range(1, N + 1)
    sub = {S["z3"]: 0, S["d0"]: 0, S["k0"]: 0}
    for l in L:
        sub.update({S["y%d" % l]: 0, S["d%d" % l]: 0, S["a%d" % l]: 0, S["w%d" % l]: 0, S["v%d" % l]: 0})
    # kappa_l from (C_l): A_l sigma_l = A_0 sigma_0
    A0 = aux["A0"].subs(sub)
    sig0 = aux["sig0"].subs(sub)
    for l in L:
        Al = aux["A"][l].subs(sub)
        Hl = aux["H"][l].subs(sub)
        sub[S["k%d" % l]] = sp.simplify(A0 * sig0 / Al - 4 * Hl)
    ok = all(sp.simplify(pol.subs(sub)) == 0 for pol in P.values())
    c_val = sp.simplify((4 * aux["A0"] * aux["sig0"]).subs(sub))
    ok2 = sp.simplify(c_val - 16 * S["s0"] * A0) == 0
    kl = [sp.simplify(sub[S["k%d" % l]] * S["s%d" % l]) for l in L]
    report("(4) Remark 4.22, N = %d: prisms solve all %d residuals with kappa_0 = 0 and c = 16 s0 A0 (kappa_l s_l = %s)"
           % (N, len(P), kl[0]), ok and ok2)

# (5) Remark 4.29(d)
I3 = (1, 2, 3)
eps = sp.Symbol("eps", positive=True)
kk = {i: sp.Symbol("k%d" % i) for i in I3}
aa = {i: sp.Symbol("a%d" % i) for i in I3}
zz = {i: sp.Symbol("z%d" % i) for i in I3}
dd3 = {i: sp.Symbol("d%d" % i) for i in I3}
ww = {(i, j): sp.Symbol("w%d%d" % (i, j)) for i in I3 for j in I3 if i != j}
A_, H_, s_ = {}, {}, {}
for i in I3:
    j, k3 = oth3(i)
    A_[i] = aa[i] + 4 * ww[i, j] + 4 * ww[i, k3] + 4
    H_[i] = zz[i] + ww[j, i] + ww[k3, i] + 1
    s_[i] = kk[i] + 4 * H_[i]
Dres, Lres, Kres = {}, {}, {}
for i in I3:
    j, k3 = oth3(i)
    Dres[i] = (aa[i] * (s_[i] ** 2 - 16) + 16 * s_[i] * (ww[k3, i] * ww[i, j] + ww[j, i] * ww[i, k3]) + 64 * ww[k3, i] * ww[j, i]
               - 16 * dd3[i] - zz[i] * (16 * kk[i] + 64 + 4 * aa[i] * s_[i]))
    Kres[i] = (16 * (aa[i] + dd3[i]) + 16 * (A_[j] * (zz[j] + ww[i, j]) + A_[k3] * (zz[k3] + ww[i, k3])) + 4 * A_[j] * A_[k3]
               - 4 * A_[i] * s_[i])
    for jj in oth3(i):
        k4 = 6 - i - jj
        Lres[i, jj] = kk[i] * ww[i, jj] - dd3[k4] - 4 * zz[jj] * (1 + ww[jj, i]) - 4 * ww[jj, i] * ww[k4, jj]
wsub = {}
for i in I3:
    wsub[kk[i]] = eps * kk[i]
    wsub[aa[i]] = eps * aa[i]
    wsub[zz[i]] = eps ** 2 * zz[i]
    wsub[dd3[i]] = eps ** 2 * dd3[i]
for key in ww:
    wsub[ww[key]] = eps * ww[key]
# lowest-weight part of K_i
okK = True
kappa_low = {}
for i in I3:
    j, k3 = oth3(i)
    e = sp.expand(Kres[i].subs(wsub, simultaneous=True))
    c0 = e.coeff(eps, 0)
    c1 = e.coeff(eps, 1)
    sol = sp.solve(c1, kk[i])
    kappa_low[i] = sol[0]
    okK &= (c0 == 0) and sp.expand(sol[0] - (aa[j] + aa[k3] + 4 * ww[j, k3] + 4 * ww[k3, j])) == 0
report("(5) weight-0 part of K_i vanishes and its weight-1 part gives kappa_i = a_j + a_k + 4w^j_k + 4w^k_j", okK)
comb = sum(Dres[i] for i in I3) - 8 * sum(Lres[key] for key in Lres)
e = sp.expand(comb.subs(wsub, simultaneous=True))
low = [e.coeff(eps, m) for m in range(0, 3)]
lw = sp.expand(low[2].subs({kk[i]: kappa_low[i] for i in I3}))
target = (16 * sum(aa[i] * aa[j] for i in I3 for j in I3 if i < j)
          + 24 * sum(aa[i] * sum(ww[p, q] for p in I3 if p != i for q in I3 if q != p) for i in I3)
          + 64 * sum(ww[p, q] * ww[q, r] for (p, q, r) in itertools.permutations(I3)))
report("(5) Remark 4.29(d): weights 0, 1 vanish; weight-2 part after substitution equals the displayed polynomial (%d terms)"
       % len(sp.Add.make_args(lw)), low[0] == 0 and low[1] == 0 and sp.expand(lw - target) == 0)
report("(5) the variables d, z cancel in the weight-2 part",
       all(sym not in lw.free_symbols for sym in list(zz.values()) + list(dd3.values())))
# directions in which the weight-2 part vanishes (so the computation alone does not decide)
probe = {aa[i]: 0 for i in I3}
probe.update({ww[key]: 0 for key in ww})
probe[ww[1, 2]] = 1
report("(5') the displayed weight-2 part vanishes for a = 0 and w = (w^1_2 = 1, others 0)  [info]", lw.subs(probe) == 0)

print("ALL PASS" if all(results) else "SOME CHECK FAILED")
