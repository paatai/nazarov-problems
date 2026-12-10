"""Paper audit 2 (version 3): the (P_n) system of Proposition 4.18 transcribed from main.tex (lines 656-689),
kappa-form, residuals 'left side minus right side' (Theorem 4.31), checked against the seven certificate
files of code/ (multipliers read as data only):

  cert_P4.json         (Theorem 4.31: theta == 1, masses free)
  cert_P4_slice.json   (Remark 4.34(b): theta == 1, all masses 1)
  cert_P5_slice_*.json (Proposition 4.36: Theta(u) of Lemma 4.35 scaled by q^2, all masses 1)

For each file: sum_r lambda_r P_r is expanded exactly; Q must be nonzero with positive integer coefficients.
For cert_P4.json all stated properties of Theorem 4.31 and Remark 4.34(a),(b) are checked; for all seven the
signs of Remark 4.34(c) are checked.
"""
import itertools
import json
import os
import sys
import time
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spoly import Ring  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, "..", "code")


def ring_names(N, with_masses):
    L = range(1, N + 1)
    names = ["k0"] + ["k%d" % l for l in L] + ["a0", "d0"] + ["x%d" % l for l in L] + ["y%d" % l for l in L] + ["z3"]
    names += ["a%d" % l for l in L] + ["w%d" % l for l in L] + ["v%d" % l for l in L] + ["d%d" % l for l in L]
    if with_masses:
        names += ["s0"] + ["s%d" % l for l in L]
    return names


def build_system(R, N, theta, masses=None):
    """Residuals of the kappa-form of Proposition 4.18 as typeset; theta[(l,m)] for l != m."""
    g = R.gens()
    L = list(range(1, N + 1))
    V = lambda s: g[s]  # noqa: E731
    k0, a0, d0, z3 = V("k0"), V("a0"), V("d0"), V("z3")
    k = {l: V("k%d" % l) for l in L}
    x = {l: V("x%d" % l) for l in L}
    y = {l: V("y%d" % l) for l in L}
    a = {l: V("a%d" % l) for l in L}
    w = {l: V("w%d" % l) for l in L}
    v = {l: V("v%d" % l) for l in L}
    d = {l: V("d%d" % l) for l in L}
    if masses is None:
        s0 = V("s0")
        s = {l: V("s%d" % l) for l in L}
    else:
        s0 = R.const(masses[0])
        s = {l: R.const(masses[l]) for l in L}
    th = lambda l, m: theta[(l, m)]  # noqa: E731
    others = lambda l: [m for m in L if m != l]  # noqa: E731
    pairs = [(m, mm) for m in L for mm in L if m < mm]

    H0 = z3 + sum((v[l] for l in L), R.zero()) + s0
    H = {l: y[l] + x[l] + sum((th(l, m) * (w[m] + s[m]) for m in others(l)), R.zero()) for l in L}
    sig0 = k0 + 4 * H0
    sig = {l: k[l] + 4 * H[l] for l in L}
    A0 = a0 + 4 * sum((s[l] * x[l] for l in L), R.zero()) + 4 * sum((th(l, m) * s[l] * s[m] for (l, m) in pairs), R.zero())
    A = {l: a[l] + 4 * s0 * w[l] + 4 * s[l] * v[l] + 4 * s0 * s[l] for l in L}
    zeta0 = a0 + d0
    zeta = {l: sum((th(l, m) * a[m] for m in others(l)), R.zero()) + d[l] for l in L}
    eta = {l: z3 + sum((v[m] for m in others(l)), R.zero()) for l in L}
    xi = {l: y[l] + sum((th(l, m) * w[m] for m in others(l)), R.zero()) for l in L}
    gam = {l: 4 * s0 * (x[l] + y[l]) for l in L}
    dlt = {l: 4 * s[l] * xi[l] for l in L}
    alp = {l: s0 + v[l] for l in L}
    bet = {l: x[l] + sum((th(l, m) * s[m] for m in others(l)), R.zero()) for l in L}
    S = {l: zeta[l] + 4 * alp[l] * xi[l] + 4 * bet[l] * eta[l] + 4 * alp[l] * bet[l] for l in L}
    h3 = (d0 + 4 * sum((w[m] * (x[m] + y[m]) for m in L), R.zero())
          + 4 * sum((th(m, mm) * w[m] * w[mm] for (m, mm) in pairs), R.zero()))
    c0 = 4 * A0 * sig0
    c = {l: 4 * A[l] * sig[l] for l in L}

    P = {}
    for l in L:
        P["C%d" % l] = A0 * sig0 - A[l] * sig[l]
    P["At0"] = c0 * s0 - (16 * s0 ** 2 * zeta0 + 16 * s0 * sum((A[m] * (x[m] + y[m]) for m in L), R.zero())
                          + 4 * sum((th(m, mm) * A[m] * A[mm] for (m, mm) in pairs), R.zero()))
    for l in L:
        P["At%d" % l] = c[l] * s[l] - (16 * s[l] ** 2 * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l]) + 4 * A0 * A[l])
    for l in L:
        P["L0_%d" % l] = sig0 * x[l] - (S[l] - sum((th(l, m) * (A[m] + 4 * s[m] * eta[m]) for m in others(l)), R.zero()))
    for l in L:
        P["Lp%d" % l] = sig[l] * w[l] - (h3 + 4 * sum((s[m] * xi[m] for m in others(l)), R.zero()))
    for l in L:
        P["Le%d" % l] = sig[l] * v[l] - (S[l] - sum((th(l, m) * A[m] for m in others(l)), R.zero()) - 4 * s0 * (x[l] + y[l]))
    P["D0"] = c0 * z3 - (sig0 ** 2 * a0 + 16 * sig0 * sum((s[m] * eta[m] * x[m] for m in L), R.zero())
                         + 64 * sum((th(m, mm) * s[m] * s[mm] * eta[m] * eta[mm] for (m, mm) in pairs), R.zero())
                         - 16 * s0 ** 2 * zeta0)
    for l in L:
        P["D%d" % l] = c[l] * y[l] - (sig[l] ** 2 * a[l] + 4 * sig[l] * (gam[l] * w[l] + dlt[l] * v[l]) + 4 * gam[l] * dlt[l]
                                      - 16 * sum((th(l, m) * s[m] ** 2 * zeta[m] for m in others(l)), R.zero()))
    aux = dict(H0=H0, H=H, sig0=sig0, sig=sig, A0=A0, A=A, zeta0=zeta0, zeta=zeta, eta=eta, xi=xi, S=S, h3=h3)
    return P, aux


def file_to_mine(name):
    if name == "sq":
        return "s0"
    if name[0] == "e" and name[1:].isdigit():
        return "d" + name[1:]
    return name


def load_multipliers(path, R):
    cert = json.load(open(path))
    fv = cert["variables"]
    pos = [R.index[file_to_mine(s)] for s in fv]
    lam = {}
    nterms = 0
    maxabs = 0
    for key, terms in cert["multipliers"].items():
        t = {}
        for e, cf in terms:
            ne = [0] * R.n
            for i, ex in enumerate(e):
                if ex:
                    ne[pos[i]] += ex
            cf = Fraction(cf) if isinstance(cf, str) else cf
            t[tuple(ne)] = t.get(tuple(ne), 0) + cf
            nterms += 1
            maxabs = max(maxabs, abs(cf))
        lam[key] = R.zero()
        lam[key].t = {e: c for e, c in t.items() if c != 0}
    return cert, lam, nterms, maxabs


def theta_from_lemma_klein(p, q):
    A = p * p + 2 * p * q
    B = p * p + 2 * p * q + 2 * q * q
    C = 2 * p * q + 2 * q * q
    th = {}
    for (l, m), val in {(1, 2): A, (3, 4): A, (1, 3): B, (2, 4): B, (1, 4): C, (2, 3): C}.items():
        th[(l, m)] = val
        th[(m, l)] = val
    return th


out = []


def report(name, ok, extra=""):
    line = ("PASS" if ok else "FAIL") + "  " + name + (("  " + extra) if extra else "")
    out.append(line)
    print(line, flush=True)


def check_file(fname, N, theta, masses_fixed):
    with_m = masses_fixed is None
    R = Ring(ring_names(N, with_m))
    t0 = time.time()
    P, aux = build_system(R, N, theta, None if with_m else masses_fixed)
    cert, lam, nterms, maxabs = load_multipliers(os.path.join(CODE, fname), R)
    assert set(lam) == set(P), (sorted(lam), sorted(P))
    if "theta" in cert:
        ft = cert["theta"]
        okth = all(ft[l - 1][m - 1] == theta[(l, m)] for l in range(1, N + 1) for m in range(1, N + 1) if l != m)
        report(fname + ": theta matrix in the file equals q^2 Theta(u) of Lemma 4.35", okth, str(ft))
    Q = R.zero()
    for key in P:
        Q = Q + lam[key] * P[key]
    coeffs = list(Q.t.values())
    okpos = (len(Q) > 0) and all(isinstance(cf, int) and cf > 0 for cf in coeffs)
    report(fname + ": sum lambda_r P_r (residuals from the typeset Prop. 4.18) has only positive integer coefficients",
           okpos, "Q: %d monomials, coefficients %s..%s; multipliers: %d terms, max |coef| %s; %.1fs"
           % (len(Q), min(coeffs) if coeffs else None, max(coeffs) if coeffs else None, nterms, maxabs, time.time() - t0))
    dsigns = all(all(cf <= 0 for cf in lam[kk].t.values()) for kk in lam if kk.startswith("D"))
    report(fname + ": every multiplier of D0, D_l has only nonpositive coefficients (Remark 4.34(c))", dsigns)
    return R, P, aux, lam, Q, nterms, maxabs


if __name__ == "__main__":
    # ---------------- Theorem 4.31 ----------------
    th1 = {(l, m): 1 for l in range(1, 4) for m in range(1, 4) if l != m}
    R, P, aux, lam, Q, nterms, maxabs = check_file("cert_P4.json", 3, th1, None)
    report("Thm 4.31: 2463 multiplier terms", nterms == 2463, str(nterms))
    report("Thm 4.31: multiplier coefficients of absolute value at most 46656", maxabs == 46656, str(maxabs))
    report("Thm 4.31: Q has 2229 monomials", len(Q) == 2229, str(len(Q)))
    cf = list(Q.t.values())
    report("Thm 4.31: coefficients between 64 and 420864", min(cf) == 64 and max(cf) == 420864, "%d..%d" % (min(cf), max(cf)))
    degs = sorted(set(sum(e) for e in Q.t))
    report("Thm 4.31: total degrees 3 to 6", degs == [3, 4, 5, 6], str(degs))
    # bidegree
    bid = {}
    for v in ["s1", "s2", "s3", "x1", "x2", "x3", "y1", "y2", "y3", "w1", "w2", "w3", "k1", "k2", "k3"]:
        bid[v] = (1, 0)
    for v in ["s0", "z3", "v1", "v2", "v3", "k0"]:
        bid[v] = (0, 1)
    for v in ["a0", "d0"]:
        bid[v] = (2, 0)
    for v in ["a1", "a2", "a3", "d1", "d2", "d3"]:
        bid[v] = (1, 1)
    assert set(bid) == set(R.names)
    bset = set()
    for e in Q.t:
        b0 = sum(ex * bid[R.names[i]][0] for i, ex in enumerate(e))
        b1 = sum(ex * bid[R.names[i]][1] for i, ex in enumerate(e))
        bset.add((b0, b1))
    report("Thm 4.31: Q bihomogeneous of bidegree (4,2)", bset == {(4, 2)}, str(bset))
    # each residual bihomogeneous (sanity of the grading)
    rb = {}
    for key, pol in P.items():
        bs = set()
        for e in pol.t:
            bs.add((sum(ex * bid[R.names[i]][0] for i, ex in enumerate(e)), sum(ex * bid[R.names[i]][1] for i, ex in enumerate(e))))
        rb[key] = bs
    report("every residual P_r is bihomogeneous for the grading of Section 4.9", all(len(b) == 1 for b in rb.values()),
           ", ".join("%s%s" % (kk, sorted(b)[0]) for kk, b in sorted(rb.items())))
    # symmetry under permutations of {1,2,3}
    okperm = True
    for p in itertools.permutations([1, 2, 3]):
        pm = dict(zip([1, 2, 3], p))
        idx = []
        for v in R.names:
            if v[-1].isdigit() and v not in ("k0", "a0", "d0", "z3", "s0"):
                idx.append(R.index[v[:-1] + str(pm[int(v[-1])])])
            else:
                idx.append(R.index[v])
        if Q.subs_perm(idx).t != Q.t:
            okperm = False
    report("Thm 4.31: Q invariant under permutations of {1,2,3}", okperm)
    # vanishing on prisms of Remark 4.22: Z = 0, D_l = 0, kappa_0 = 0
    zero = {v: 0 for v in ["z3", "y1", "y2", "y3", "d0", "d1", "d2", "d3", "a1", "a2", "a3", "w1", "w2", "w3",
                           "v1", "v2", "v3", "k0"]}
    report("Thm 4.31: Q vanishes on the prisms (Z = 0, D_l = 0, kappa_0 = 0)", Q.specialize(zero).is_zero())
    # Q_3 as typeset
    g = R.gens()
    a0, d0 = g["a0"], g["d0"]
    a1, a2, a3, d1, d2, d3 = (g[s] for s in ["a1", "a2", "a3", "d1", "d2", "d3"])
    Q3 = 16 * (568 * a0 * (a1 * a2 + a1 * a3 + a2 * a3) + 291 * a0 * (a1 * d1 + a2 * d2 + a3 * d3)
               + 244 * d0 * (a1 * a2 + a1 * a3 + a2 * a3))
    Q3act = {e: c for e, c in Q.t.items() if sum(e) == 3}
    report("Thm 4.31: part of degree 3 equals the typeset Q_3", Q3act == Q3.t, "(%d monomials)" % len(Q3act))
    # monomials in {a_l, k_l} or {a0, k0} alone
    found = []
    for e, c in Q.t.items():
        supp = {R.names[i] for i, ex in enumerate(e) if ex}
        for grp in [{"a1", "k1"}, {"a2", "k2"}, {"a3", "k3"}, {"a0", "k0"}]:
            if supp and supp <= grp:
                found.append((tuple((R.names[i], ex) for i, ex in enumerate(e) if ex), c))
    exp = {((("k1", 2), ("a1", 2))): 288, ((("k2", 2), ("a2", 2))): 288, ((("k3", 2), ("a3", 2))): 288,
           ((("k0", 2), ("a0", 2))): 480}
    fd = {}
    for mon, c in found:
        fd[tuple(sorted(mon, key=lambda t: t[0][0]))] = c
    expd = {tuple(sorted(m, key=lambda t: t[0][0])): c for m, c in exp.items()}
    report("Thm 4.31: only monomials in {a_l,k_l} or {a0,k0} alone are 288 a_l^2 k_l^2 and 480 a0^2 k0^2", fd == expd, str(found))
    # Remark 4.34(b): body degree of multipliers
    masses = {"s0", "s1", "s2", "s3"}
    okdeg = True
    maxbody = {}
    for key, pol in lam.items():
        mb = max(sum(ex for i, ex in enumerate(e) if R.names[i] not in masses) for e in pol.t)
        maxbody[key] = mb
        if mb > (1 if key.startswith("D") else 2):
            okdeg = False
    report("Rem 4.34(b): multipliers of body degree <= 2 (<= 1 for D0, D_l)", okdeg,
           str(sorted(set((kk.rstrip("0123456789_"), vv) for kk, vv in maxbody.items()))))

    # ---------------- Remark 4.34(b): slice certificate -------------
    R2, P2, _, lam2, Q2, nt2, _ = check_file("cert_P4_slice.json", 3, th1, {0: 1, 1: 1, 2: 1, 3: 1})
    report("Rem 4.34(b): slice certificate has 1731 multiplier terms and Q with 2829 monomials",
           nt2 == 1731 and len(Q2) == 2829, "%d terms, %d monomials" % (nt2, len(Q2)))

    # ---------------- Proposition 4.36 -------------
    expected = {"cert_P5_slice_u1o10.json": ((1, 10), 914), "cert_P5_slice_u1o4.json": ((1, 4), 976),
                "cert_P5_slice_u1o2.json": ((1, 2), 3608), "cert_P5_slice_u1.json": ((1, 1), 4350),
                "cert_P5_slice_u4o3.json": ((4, 3), 3197)}
    for fname, ((p, q), nmon) in expected.items():
        th = theta_from_lemma_klein(p, q)
        R5, P5, _, lam5, Q5, nt5, _ = check_file(fname, 4, th, {0: 1, 1: 1, 2: 1, 3: 1, 4: 1})
        report("Prop 4.36: %s: Q has %d monomials" % (fname, nmon), len(Q5) == nmon, str(len(Q5)))

    print("ALL PASS" if all(l.startswith("PASS") for l in out) else "SOME CHECK FAILED")
