"""Paper audit 2 (version 3): exact check of Theorem 4.25 / identity (4.26) from the TYPESET formulas.

Residuals C_ij, K_i, L_ij, D_i and the multipliers (4.24) are transcribed from main.tex section 4.8
(lines 710-730) and expanded exactly; the result is compared with the list of monomials of Q in
code/cert_F3.json (read as data only).  Also: the typeset multipliers against the file's multipliers,
the stated properties of Q and Q_2 (Theorem 4.25), the monomial used in Corollary 4.27, the
vanishing on the prism families (Remark 4.29(a)), and the signs used in Remark 4.29(e).
"""
import itertools
import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spoly import Ring, parse_expr  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, "..", "code")

I3 = (1, 2, 3)
names = (["k%d" % i for i in I3] + ["a%d" % i for i in I3]
         + ["w%d%d" % (i, j) for i in I3 for j in I3 if i != j]
         + ["z%d" % i for i in I3] + ["d%d" % i for i in I3])
R = Ring(names)
g = R.gens()
k = {i: g["k%d" % i] for i in I3}
a = {i: g["a%d" % i] for i in I3}
z = {i: g["z%d" % i] for i in I3}
d = {i: g["d%d" % i] for i in I3}
w = {(i, j): g["w%d%d" % (i, j)] for i in I3 for j in I3 if i != j}


def third(i, j):
    return 6 - i - j


def oth(i):
    return [x for x in I3 if x != i]


A, H, sig, zeta = {}, {}, {}, {}
for i in I3:
    j, kk = oth(i)
    A[i] = a[i] + 4 * w[i, j] + 4 * w[i, kk] + 4
    H[i] = z[i] + w[j, i] + w[kk, i] + 1
    sig[i] = k[i] + 4 * H[i]          # sigma_i := kappa_i + 4 H_i (kappa-form)
    zeta[i] = a[i] + d[i]


def nu(i, j):
    return z[j] + w[i, j]


# residuals, typeset after (4.23)
res = {}
for i in I3:
    for j in I3:
        if i < j:
            res[("C", i, j)] = A[i] * sig[i] - A[j] * sig[j]
for i in I3:
    j, kk = oth(i)
    res[("K", i)] = 16 * zeta[i] + 16 * (A[j] * nu(i, j) + A[kk] * nu(i, kk)) + 4 * A[j] * A[kk] - 4 * A[i] * sig[i]
for i in I3:
    for j in I3:
        if i != j:
            kk = third(i, j)
            res[("L", i, j)] = k[i] * w[i, j] - d[kk] - 4 * z[j] * (1 + w[j, i]) - 4 * w[j, i] * w[kk, j]
for i in I3:
    j, kk = oth(i)
    res[("D", i)] = (a[i] * (sig[i] ** 2 - 16) + 16 * sig[i] * (w[kk, i] * w[i, j] + w[j, i] * w[i, kk])
                     + 64 * w[kk, i] * w[j, i] - 16 * d[i] - z[i] * (16 * k[i] + 64 + 4 * a[i] * sig[i]))

# the equations (4.23) in kappa-form / with c = 4 A_i sigma_i, to check the residuals against them
chk = []
for i in I3:
    for j in I3:
        if i != j:
            kk = third(i, j)
            rhs = d[kk] + 4 * w[j, i] * nu(kk, j) + 4 * z[j]
            chk.append(("L%d%d == kappa w - rhs(L_ij)" % (i, j), res[("L", i, j)] == k[i] * w[i, j] - rhs))
for i in I3:
    j, kk = oth(i)
    c = 4 * A[i] * sig[i]
    rhs = (sig[i] ** 2 * a[i] - 16 * zeta[i] + 16 * sig[i] * (nu(kk, i) * w[i, j] + nu(j, i) * w[i, kk])
           + 64 * nu(kk, i) * nu(j, i))
    chk.append(("D%d == rhs(D_i) - c z_i  (c = 4 A_i sigma_i)" % i, res[("D", i)] == rhs - c * z[i]))
    rhsA = 16 * zeta[i] + 16 * (A[j] * nu(i, j) + A[kk] * nu(i, kk)) + 4 * A[j] * A[kk]
    chk.append(("K%d == rhs(A_i) - c" % i, res[("K", i)] == rhsA - c))

# multipliers (4.24)
lam = {}
for i in I3:
    lam[("D", i)] = 4 * A[i]
for i in I3:
    for j in I3:
        if i != j:
            kk = third(i, j)
            S = w[i, j] + w[j, kk] + w[kk, i]
            lam[("L", i, j)] = 8 * (4 * d[kk] - A[j] * k[j] - 16 * (1 + S))


def tau(i, j):
    kk = third(i, j)
    return (a[j] * (sig[j] + 4 + 4 * w[i, kk]) + 4 * d[i] + 4 * k[kk] * w[kk, i]
            + 16 * w[i, j] * w[j, kk] + 16 * w[i, kk])


for i in I3:
    for j in I3:
        if i < j:
            lam[("C", i, j)] = 2 * (tau(i, j) - tau(j, i))
half = Fraction(1, 2)
for i in I3:
    j, kk = oth(i)
    lam[("K", i)] = (4 * d[i] + 2 * a[i] * (w[j, i] + w[kk, i]) + half * a[j] * (sig[j] + 4)
                     + half * a[kk] * (sig[kk] + 4) - 2 * (k[j] + 4) * w[j, kk] - 2 * (k[kk] + 4) * w[kk, j])

assert set(lam) == set(res) and len(res) == 15
Q = R.zero()
for key in res:
    Q = Q + lam[key] * res[key]

# --- compare with the file ---------------------------------------------------------------------------
cert = json.load(open(os.path.join(CODE, "cert_F3.json")))
fv = cert["variables"]


def fname_to_mine(s):
    if s[0] in "kazd":
        return s[0] + str(int(s[1]) + 1)
    if s[0] == "w":
        return "w%d%d" % (int(s[1]) + 1, int(s[2]) + 1)
    raise ValueError(s)


Rf = Ring([fname_to_mine(s) for s in fv])
perm = [R.index[v] for v in Rf.names]  # file position -> my position
Qfile = {}
for e, c in cert["Q_terms"]:
    ne = [0] * R.n
    for pos, ex in enumerate(e):
        ne[perm[pos]] += ex
    Qfile[tuple(ne)] = Fraction(c)
Qfile = {e: (int(c) if c.denominator == 1 else c) for e, c in Qfile.items()}

out = []


def report(name, ok, extra=""):
    out.append(("PASS" if ok else "FAIL") + "  " + name + (("  " + extra) if extra else ""))


for nm, ok in chk:
    report("residual vs (4.23): " + nm, ok)
report("identity (4.26): typeset residuals x typeset multipliers == Q of cert_F3.json", Q.t == Qfile,
       "(%d vs %d monomials)" % (len(Q), len(Qfile)))

# file multipliers vs typeset
fm = cert["multipliers"]
Rparse = Ring(fv)
allm = True
for key_f, sexpr in fm.items():
    typ = key_f[0]
    idx = [int(ch) + 1 for ch in key_f[1:]]
    key = (typ,) + tuple(idx)
    pf = parse_expr(Rparse, sexpr)
    # re-index the parsed polynomial into my ring
    t = {}
    for e, c in pf.t.items():
        ne = [0] * R.n
        for pos, ex in enumerate(e):
            ne[R.index[fname_to_mine(fv[pos])]] += ex
        t[tuple(ne)] = c
    if t != lam[key].t:
        allm = False
        out.append("   multiplier mismatch for " + str(key))
report("typeset multipliers (4.24) == multipliers stored in cert_F3.json (15 of them)", allm and len(fm) == 15)

# properties of Q
coeffs = list(Q.t.values())
report("Q has 677 monomials", len(Q) == 677, str(len(Q)))
report("all coefficients positive integers", all(isinstance(c, int) and c > 0 for c in coeffs))
report("coefficient range 2..1536", min(coeffs) == 2 and max(coeffs) == 1536, "%s..%s" % (min(coeffs), max(coeffs)))
deg = {}
for e in Q.t:
    deg[sum(e)] = deg.get(sum(e), 0) + 1
report("degree counts 45, 266, 366 for degrees 2, 3, 4 (total degree 4)", deg == {2: 45, 3: 266, 4: 366}, str(sorted(deg.items())))

# S3 invariance: permute indices of all variables
inv = True
for p in itertools.permutations(I3):
    pm = dict(zip(I3, p))
    pidx = []
    for v in R.names:
        if v[0] in "kazd":
            nv = v[0] + str(pm[int(v[1])])
        else:
            nv = "w%d%d" % (pm[int(v[1])], pm[int(v[2])])
        pidx.append(R.index[nv])
    if Q.subs_perm(pidx).t != Q.t:
        inv = False
report("Q invariant under the six permutations of {1,2,3}", inv)

# Q_2 as typeset
Q2 = R.zero()
for (i, j, kk) in itertools.permutations(I3):
    Q2 = Q2 + 1024 * w[i, j] * w[j, kk] + 512 * w[i, j] * z[kk]
for i in I3:
    for j in I3:
        if i != j:
            Q2 = Q2 + 256 * d[i] * w[j, i] + 256 * a[i] * z[j] + 96 * a[i] * d[j]
            if i < j:
                Q2 = Q2 + 256 * a[i] * a[j]
for i in I3:
    inner = R.zero()
    for l in I3:
        if l != i:
            for q in I3:
                if q != l:
                    inner = inner + w[l, q]
    Q2 = Q2 + 384 * a[i] * inner
Q2act = R.zero()
Q2act.t = {e: c for e, c in Q.t.items() if sum(e) == 2}
report("Q_2 equals the typeset formula", Q2act.t == Q2.t, "(%d monomials)" % len(Q2act))
e12_23 = (w[1, 2] * w[2, 3])
mono = next(iter(e12_23.t))
report("monomial 1024 w^1_2 w^2_3 present (Corollary 4.27)", Q.t.get(mono) == 1024)

# Remark 4.29(a): prism families (one C_m nonzero, Z = 0, kappa_m = 0) are zeros of Q.
# Z = 0 means z = 0 and d = 0 except d_m = 0 too (d_m = |Z|E_m + C_m| - a_m = 0); the other C's vanish:
# a_i = w^i_* = 0 for i != m.  Remaining variables: a_m, w^m_*, kappa_i (i != m).
ok_prism = True
for m in I3:
    zero = {"k%d" % m: 0}
    for i in I3:
        zero["z%d" % i] = 0
        zero["d%d" % i] = 0
        if i != m:
            zero["a%d" % i] = 0
            for j in I3:
                if j != i:
                    zero["w%d%d" % (i, j)] = 0
    if not Q.specialize(zero).is_zero():
        ok_prism = False
report("Q vanishes identically on the prism families (Remark 4.29(a))", ok_prism)

# Remark 4.29(e): lambda_{D_i} = 4A_i has positive coefficients; D_i = rhs(D_i) - c z_i
report("lambda_{D_i} = 4A_i has only positive coefficients (Remark 4.29(e))",
       all(all(c > 0 for c in lam[("D", i)].t.values()) for i in I3))
report("lambda_{L_ij} nonzero constant term -128 (at the cube, Remark 4.29(d))",
       all(lam[("L", i, j)].t.get((0,) * R.n) == -128 for i in I3 for j in I3 if i != j))
report("lambda_{D_i} constant term 16 (at the cube, Remark 4.29(d))",
       all(lam[("D", i)].t.get((0,) * R.n) == 16 for i in I3))

# multiplier degrees (Remark 4.29(b))
report("multiplier degrees <= 2, and <= 1 for D_i (Remark 4.29(b))",
       all(lam[kk].degree() <= 2 for kk in lam) and all(lam[("D", i)].degree() <= 1 for i in I3),
       str(sorted(set((kk[0], lam[kk].degree()) for kk in lam))))

for line in out:
    print(line)
print("ALL PASS" if all(l.startswith("PASS") for l in out if not l.startswith("   ")) else "SOME CHECK FAILED")
