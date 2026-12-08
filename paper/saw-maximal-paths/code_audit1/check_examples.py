"""Independent recheck (paper audit 1) of Examples 7.3, 7.5, 7.8, Remark 5.2 and Remark 7.7.
Own enumerator; does not import any project code."""
import itertools

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def saws(n, start=(0, 0), allowed=None):
    path = [start]
    seen = {start}
    out = []

    def rec():
        if len(path) == n + 1:
            out.append(tuple(path))
            return
        x, y = path[-1]
        for dx, dy in DIRS:
            z = (x + dx, y + dy)
            if z in seen or (allowed is not None and z not in allowed):
                continue
            seen.add(z)
            path.append(z)
            rec()
            path.pop()
            seen.remove(z)

    rec()
    return out


def weight(p, om):
    return sum(om.get(z, 0) for z in p)


def maxset(paths, om):
    ws = [weight(p, om) for p in paths]
    m = max(ws)
    return m, [p for p, w in zip(paths, ws) if w == m]


def switches(tau):
    """all (z, tau^z) over free turns z of tau"""
    res = []
    s = set(tau)
    for k in range(1, len(tau) - 1):
        a, b, c = tau[k - 1], tau[k], tau[k + 1]
        if (b[0] - a[0], b[1] - a[1]) == (c[0] - b[0], c[1] - b[1]):
            continue
        st = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
        if st in s:
            continue
        res.append((b, tau[:k] + (st,) + tau[k + 1:]))
    return res


def box(c, r):
    return {(c[0] + i, c[1] + j) for i in range(-r, r + 1) for j in range(-r, r + 1)}


def consecutive(p, a, b, c):
    for j in range(1, len(p) - 1):
        if p[j] == b and {p[j - 1], p[j + 1]} == {a, c}:
            return True
    return False


print("#SAW_8 =", len(saws(8)), " #SAW_10 =", len(saws(10)), " #SAW_12 =", len(saws(12)))

# ---------------- Example 7.3 (E1)
n = 8
pi = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2))
om = {z: 1 for z in pi[:7]}
y, ys = pi[3], (2, 1)
P8 = saws(8)
M, PM = maxset(P8, om)
print("E1: M_8 =", M, "|Pimax(om)| =", len(PM), "pi maximal:", pi in PM)
for V in (box(y, 1), {z for z in box(y, 2) if abs(z[0] - y[0]) + abs(z[1] - y[1]) <= 2}):
    omD = dict(om)
    for z in V:
        omD[z] = 1 if (z in pi or z == ys) else 0
    changed = sorted(z for z in set(om) | set(omD) if om.get(z, 0) != omD.get(z, 0))
    MD, PMD = maxset(P8, omD)
    print("   V size", len(V), "changed sites", changed, "M'_8 =", MD, "|Pimax(om')| =", len(PMD),
          "pi in Pimax(om'):", pi in PMD)
sig = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (2, 1), (2, 2), (3, 2), (4, 2))
print("   sigma is SAW_8:", sig in set(P8), "W'_sigma =", weight(sig, omD))

# ---------------- Example 7.5 (E2)
n = 10
pi = ((0, 0), (1, 0), (2, 0), (3, 0)) + tuple((3, j) for j in range(1, 8))
ones = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 2), (3, 3)]
om = {z: 1 for z in ones}
y, ys = (3, 0), (2, 1)
k = 3
V = box(y, 1)
omN = dict(om)
for z in V:
    if z in (y, ys):
        omN[z] = 0
    elif z in pi:
        omN[z] = 1
    else:
        omN[z] = 0
P10 = saws(10)
M, PM = maxset(P10, om)
MN, PMN = maxset(P10, omN)
PMset = set(PM)
print("E2: M_10(om) =", M, "|Pimax(om)| =", len(PM), "pi max:", pi in PMset)
print("    ones of om' :", sorted(z for z in omN if omN[z] == 1))
print("    M_10(om') =", MN, "|Pimax(om')| =", len(PMN), "pi max in om':", pi in set(PMN))
cy = [s for s in PMN if y in s]
ce = [s for s in PMN if y not in s and consecutive(s, pi[k - 1], ys, pi[k + 1])]
cf = [s for s in PMN if y not in s and not consecutive(s, pi[k - 1], ys, pi[k + 1])]
print("    through y:", len(cy), " (e):", len(ce), " class (f):", len(cf),
      " (d) paths all om-maximal:", all(s in PMset for s in cy))
# (e): each is a switch at y of an om-maximal path through pi_2, y, pi_4
ok_e = True
for s in ce:
    j = s.index(ys)
    t = s[:j] + (y,) + s[j + 1:]
    ok_e &= (t in PMset)
print("    (e) paths are switches of om-maximal paths through (pi2,y,pi4):", ok_e)
# class (f) analysis
sigma = ((0, 0), (1, 0), (2, 0), (2, -1), (3, -1), (4, -1), (4, 0), (4, 1), (3, 1), (3, 2), (3, 3))
print("    sigma in class (f):", sigma in set(cf), " W_sigma =", weight(sigma, om))
through_ys = [s for s in cf if ys in s]
print("    class (f) through y*:", len(through_ys), " avoiding y*:", [s for s in cf if ys not in s] == [sigma])
# which class-(f) paths are tau^z for some om-maximal tau and free turn z of tau
sw = {}
for tau in PM:
    for z, t2 in switches(tau):
        sw.setdefault(t2, []).append((tau, z))
expl = [s for s in cf if s in sw]
print("    class (f) paths that are single switches of om-maximal paths:", len(expl),
      "; non-switches:", len(cf) - len(expl))
for s in expl:
    print("       ", s, "<-", [(z, t[1:5]) for t, z in sw[s]])
taus_sigma = [t for t, z in sw.get(sigma, []) if z == y]
print("    sigma = tau^y for", len(taus_sigma), "om-maximal tau; corners:",
      sorted({sigma[[i for i in range(11) if sigma[i] not in t][0]] for t in taus_sigma}))
tau_given = ((0, 0), (1, 0), (2, 0), (3, 0), (3, -1), (4, -1), (4, 0), (4, 1), (3, 1), (3, 2), (3, 3))
print("    given tau is one of them:", tau_given in taus_sigma)
ex14 = ((0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 2), (3, 1))
print("    displayed 14-example in class (f) and not a switch:", ex14 in set(cf) and ex14 not in sw)
print("    all 16 class (f) have om-weight 5 and miss exactly y among om-ones:",
      all(weight(s, om) == 5 and [z for z in ones if z not in s] == [y] for s in cf))
# Remark 7.7: for the 15 through y*: subpath between visits of pi_2 and pi_4 contains y* and pi-sites in interior
ok77 = True
entries = {}
for s in through_ys:
    a, b = s.index(pi[2]), s.index(pi[4])
    lo, hi = min(a, b), max(a, b)
    interior = s[lo + 1:hi]
    ok77 &= (ys in interior) and any(z in pi for z in interior)
    j = s.index(ys)
    entries.setdefault(s[j - 1], []).append(s)
    # not consecutive pi2, y*, pi4
    ok77 &= not consecutive(s, pi[2], ys, pi[4])
print("    Remark 7.7 claim (y* and pi-sites inside the pi_2--pi_4 subpath) for all 15:", ok77)
print("    predecessor of y* among the 15:", {k_: len(v) for k_, v in entries.items()})
for k_, v in entries.items():
    if k_ != pi[2]:
        print("       entering from", k_, ":", v)
# Lemma 7.6 applicability (gamma interior in V minus pi minus y*) for class (f)
app = []
for s in cf:
    a, b = s.index(pi[2]), s.index(pi[4])
    lo, hi = min(a, b), max(a, b)
    inter = s[lo + 1:hi]
    if all(z in V and z not in pi and z != ys for z in inter):
        app.append(s)
print("    class (f) paths with pi_2--pi_4 subpath interior in V minus (pi u {y*}):", len(app), app == [sigma])

# ---------------- Example 7.8 (H1)
for R in (2, 3, 4):
    a = 3
    n = a + 2 * R + 1
    pi = [(x, 0) for x in range(a + 1)] + [(a, -j) for j in range(1, R + 1)]
    while len(pi) < n + 1:
        pi.append((pi[-1][0] - 1, -R))
    pi = tuple(pi)
    sg = tuple([(x, 0) for x in range(a + 1)] + [(a, j) for j in range(1, n - a + 1)])
    u = (a - 1, 0)
    om = {z: 1 for z in set(pi) | set(sg) if z != u}
    y = (a, -R)
    assert pi[a + R] == y
    ys = (pi[a + R - 1][0] + pi[a + R + 1][0] - y[0], pi[a + R - 1][1] + pi[a + R + 1][1] - y[1])
    V = box(y, R)
    omN = dict(om)
    for z in V:
        if z in (y, ys):
            omN[z] = 0
        elif z in pi:
            omN[z] = 1
        else:
            omN[z] = 0
    P = saws(n)
    M, PM = maxset(P, om)
    MN, PMN = maxset(P, omN)
    g = sum(1 - om.get(z, 0) for z in V if z in pi and z != y)
    print(f"H1 R={R} n={n}: M(om)={M} pi,sig max: {pi in PM},{sg in PM}; y*={ys} om_y*={om.get(ys,0)}; g={g};"
          f" M(om')={MN} pi max in om': {pi in PMN}; W'_sig-W'_pi={weight(sg, omN)-weight(pi, omN)}")

# ---------------- Remark 5.2
pi = ((0, 0), (1, 0), (1, 1), (2, 1)) + tuple((2, j) for j in range(2, 11))
assert len(pi) == 13
opn = set(pi) | {(0, 1), (2, 0), (1, 2)}
stars = [(pi[j - 1][0] + pi[j + 1][0] - pi[j][0], pi[j - 1][1] + pi[j + 1][1] - pi[j][1]) for j in (1, 2, 3)]
P12 = saws(12, allowed=opn)
ends = {}
for p in P12:
    j = p.index((2, 2))
    ends[j] = ends.get(j, 0) + 1
print("Remark 5.2: stars", stars, " N_12 =", len(P12), " by step of reaching (2,2):", ends)
