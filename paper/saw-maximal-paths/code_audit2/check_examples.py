"""Independent checks (auditor 2) of Remark 5.2, Examples 7.3, 7.5, 7.8 of main.tex.
Written from scratch; does not import the paper's code."""
import sys
sys.setrecursionlimit(10000)

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def all_saws(n):
    """All self-avoiding paths of n steps from the origin in Z^2, as tuples of sites."""
    out = []
    path = [(0, 0)]
    seen = {(0, 0)}

    def rec():
        if len(path) == n + 1:
            out.append(tuple(path))
            return
        x, y = path[-1]
        for dx, dy in DIRS:
            z = (x + dx, y + dy)
            if z not in seen:
                seen.add(z)
                path.append(z)
                rec()
                path.pop()
                seen.discard(z)
    rec()
    return out


def weight(p, w):
    return sum(w.get(z, 0) for z in p)


def maxset(saws, w):
    ws = [weight(p, w) for p in saws]
    M = max(ws)
    return M, [p for p, x in zip(saws, ws) if x == M]


def free_turns(p):
    """List of (k, corner) for free turns of p."""
    s = set(p)
    res = []
    for k in range(1, len(p) - 1):
        a, b, c = p[k - 1], p[k], p[k + 1]
        if (b[0] - a[0], b[1] - a[1]) != (c[0] - b[0], c[1] - b[1]):
            ystar = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
            if ystar not in s:
                res.append((k, ystar))
    return res


def switch(p, k, ystar):
    q = list(p)
    q[k] = ystar
    return tuple(q)


def contains_consecutive(p, a, b, c):
    for j in range(1, len(p) - 1):
        if p[j] == b and {p[j - 1], p[j + 1]} == {a, c}:
            return True
    return False


saws_cache = {}


def S(n):
    if n not in saws_cache:
        saws_cache[n] = all_saws(n)
    return saws_cache[n]


ok = True


def check(cond, msg):
    global ok
    print(("OK   " if cond else "FAIL ") + msg)
    ok = ok and cond


# ---------------- Remark 5.2 ----------------
pi = [(0, 0), (1, 0), (1, 1), (2, 1)] + [(2, j) for j in range(2, 11)]
check(len(pi) == 13, "Remark 5.2: pi has 12 steps")
openset = set(pi) | {(0, 1), (2, 0), (1, 2)}
w = {z: 1 for z in openset}
corners = {k: c for k, c in free_turns(tuple(pi))}
check(corners.get(1) == (0, 1) and corners.get(2) == (2, 0) and corners.get(3) == (1, 2),
      "Remark 5.2: (0,1),(2,0),(1,2) are pi_1*, pi_2*, pi_3*")
open_paths = [p for p in S(12) if all(z in openset for z in p)]
check(len(open_paths) == 7, f"Remark 5.2: N_12 = {len(open_paths)} (paper: 7)")
js = sorted(p.index((2, 2)) for p in open_paths)
check(js.count(4) == 5 and js.count(6) == 2, f"Remark 5.2: steps at which (2,2) is reached: {js}")

# ---------------- Example 7.3 (E1) ----------------
n = 8
pi = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2))
w = {z: 1 for z in pi[:7]}
M, PM = maxset(S(n), w)
check(M == 7 and pi in PM, f"E1: M_8(omega) = {M}, pi maximal")
check(len(PM) == 19, f"E1: |Pi_max(omega)| = {len(PM)} (paper: 19)")
y = pi[3]
ystar = dict(free_turns(pi)).get(3)
check(ystar == (2, 1), f"E1: y* = {ystar}")
for name, V in [("3x3 box", {(y[0] + a, y[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1)}),
                ("l1 ball radius 2", {(y[0] + a, y[1] + b) for a in range(-2, 3) for b in range(-2, 3) if abs(a) + abs(b) <= 2})]:
    w2 = dict(w)
    for z in V:
        w2[z] = 1 if (z in pi or z == ystar) else 0
    changed = {z for z in set(w) | set(w2) if w.get(z, 0) != w2.get(z, 0)}
    check(changed == {ystar}, f"E1 ({name}): Phi^D changes only y*: {changed}")
    M2, PM2 = maxset(S(n), w2)
    sigma = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (2, 1), (2, 2), (3, 2), (4, 2))
    check(M2 == 8 and sigma in PM2 and pi not in PM2 and len(PM2) == 2,
          f"E1 ({name}): M_8(omega') = {M2}, |Pi_max(omega')| = {len(PM2)} (paper: 2), sigma maximal, pi not")

# ---------------- Example 7.5 (E2) ----------------
n = 10
pi = ((0, 0), (1, 0), (2, 0), (3, 0)) + tuple((3, j) for j in range(1, 8))
check(len(pi) == 11, "E2: pi has 10 steps")
ones = {(0, 0), (1, 0), (2, 0), (3, 0), (3, 2), (3, 3)}
w = {z: 1 for z in ones}
y = (3, 0)
ystar = dict(free_turns(pi)).get(3)
check(ystar == (2, 1), f"E2: y* = {ystar}")
V = {(y[0] + a, y[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1)}
corr = (set(pi) & V) - {y}
g = sum(1 - w.get(z, 0) for z in corr)
check(set(pi) & V == {(2, 0), (3, 0), (3, 1)} and g == 1, f"E2: pi cap V = {sorted(set(pi) & V)}, g = {g}")
wN = dict(w)
for z in V:
    if z in (y, ystar):
        wN[z] = 0
    elif z in corr:
        wN[z] = 1
    else:
        wN[z] = 0
check({z for z, v in wN.items() if v == 1} == {(0, 0), (1, 0), (2, 0), (3, 1), (3, 2), (3, 3)},
      "E2: weight-1 sites after Phi^N")
saws = S(n)
M, PM = maxset(saws, w)
MN, PMN = maxset(saws, wN)
check(M == 6 and MN == 6 and pi in PM and pi in PMN, f"E2: M(omega) = {M}, M(omega') = {MN}, pi maximal in both")
check(len(PM) == 230 and len(PMN) == 364, f"E2: |Pi_max(omega)| = {len(PM)} (230), |Pi_max(omega')| = {len(PMN)} (364)")
PMset = set(PM)
pi2, pi4 = pi[2], pi[4]
classd = [s for s in PMN if y in s]
classe = [s for s in PMN if y not in s and contains_consecutive(s, pi2, ystar, pi4)]
classf = [s for s in PMN if y not in s and not contains_consecutive(s, pi2, ystar, pi4)]
check((len(classd), len(classe), len(classf)) == (210, 138, 16),
      f"E2: classes (d),(e),(f) = {len(classd)}, {len(classe)}, {len(classf)} (210, 138, 16)")
check(all(s in PMset for s in classd), "E2: Lemma 7.4(d) holds (all class-(d) paths are omega-maximal)")
ok_e = True
for s in classe:
    j = next(j for j in range(1, n) if s[j] == ystar and {s[j - 1], s[j + 1]} == {pi2, pi4})
    t = list(s); t[j] = y; t = tuple(t)
    ok_e = ok_e and t in PMset and switch(t, j, ystar) == s
check(ok_e, "E2: Lemma 7.4(e) holds for all 138 class-(e) paths")
# D + L = omega_y for class (f)
def Dval(s): return weight(pi, w) - weight(s, w)
def Lval(s):
    return (sum(1 - w.get(z, 0) for z in corr if z not in s) + (w.get(ystar, 0) if ystar in s else 0)
            + sum(w.get(z, 0) for z in s if z in V and z not in pi and z != ystar))
check(all(Dval(s) + Lval(s) == w[y] for s in classf), "E2: D + L = omega_y on class (f)")
sigma = ((0, 0), (1, 0), (2, 0), (2, -1), (3, -1), (4, -1), (4, 0), (4, 1), (3, 1), (3, 2), (3, 3))
check(sigma in classf and weight(sigma, w) == 5 and Dval(sigma) == 1 and Lval(sigma) == 0,
      "E2: sigma is of class (f), W_sigma = 5, D = 1, L = 0")
taus = [t for t in PM for (k, c) in free_turns(t) if t[k] == y and switch(t, k, c) == sigma]
check(len(taus) == 3, f"E2: sigma = tau^y for {len(taus)} omega-maximal tau (paper: three); corners "
      + str(sorted(dict(free_turns(t))[t.index(y)] for t in taus)))
tau = ((0, 0), (1, 0), (2, 0), (3, 0), (3, -1), (4, -1), (4, 0), (4, 1), (3, 1), (3, 2), (3, 3))
check(tau in taus and dict(free_turns(tau))[3] == (2, -1), "E2: the displayed tau works, corner (2,-1)")
through_ystar = [s for s in classf if ystar in s]
check(len(through_ystar) == 15 and not any(contains_consecutive(s, pi2, ystar, pi4) for s in through_ystar),
      f"E2: {len(through_ystar)} class-(f) paths pass through y* (paper: 15), none with pi_2,y*,pi_4 consecutive")
# switches of omega-maximal paths at any free turn
switch_images = set()
for t in PM:
    for (k, c) in free_turns(t):
        switch_images.add(switch(t, k, c))
not_switch = [s for s in classf if s not in switch_images]
check(len(not_switch) == 14, f"E2: {len(not_switch)} class-(f) paths are not tau^z for any maximal tau (paper: 14)")
ex = ((0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 2), (3, 1))
check(ex in not_switch, "E2: the displayed example is one of the 14")
check(all(weight(s, w) == 5 and y not in s and ones - {y} <= set(s) for s in classf),
      "E2: every class-(f) path has omega-weight 5 and misses exactly y among the weight-1 sites")
check(sigma not in through_ystar and sigma not in not_switch, "E2: sigma is the class-(f) path avoiding y*, and is a switch")
# Remark 7.7: for the 15 through y*, the subpath between visits to pi_2 and pi_4 contains y* and sites of pi in its interior
ok77 = True
for s in through_ystar:
    a, b = sorted((s.index(pi2), s.index(pi4)))
    inner = s[a + 1:b]
    ok77 = ok77 and (ystar in inner) and any(z in pi for z in inner)
check(ok77, "Remark 7.7: each of the 15 has y* and sites of pi strictly between its visits to pi_2 and pi_4")
# Remark 7.7: Lemma 7.6 applied to sigma gives pi
a, b = sigma.index(pi2), sigma.index(pi4)
xi = ((3, 4), (3, 5), (3, 6), (3, 7))
tilde = sigma[:a + 1] + (y,) + sigma[b:] + xi
check(tilde == pi and (b - a) == 6, "Remark 7.7: Lemma 7.6 with s = 2 maps sigma back to pi")

# ---------------- Example 7.8 (H1) ----------------
for (a, R, n) in [(3, 2, 8), (3, 3, 10), (3, 4, 12), (1, 2, 5), (2, 2, 7)]:
    P = [(x, 0) for x in range(a + 1)] + [(a, -j) for j in range(1, R + 1)]
    while len(P) < n + 1:
        P.append((P[-1][0] - 1, -R))
    P = tuple(P)
    Sg = tuple([(x, 0) for x in range(a + 1)] + [(a, j) for j in range(1, n - a + 1)])
    u = (a - 1, 0)
    w = {z: 1 for z in set(P) | set(Sg)}
    w[u] = 0
    yy = (a, -R)
    k = P.index(yy)
    c = dict(free_turns(P)).get(k)
    V = {(yy[0] + i, yy[1] + j) for i in range(-R, R + 1) for j in range(-R, R + 1)}
    corr = (set(P) & V) - {yy}
    g = sum(1 - w.get(z, 0) for z in corr)
    wN = dict(w)
    for z in V:
        wN[z] = 0 if z in (yy, c) else (1 if z in corr else 0)
    if n <= 12:
        sw = S(n)
        M, PM = maxset(sw, w)
        MN, PMN = maxset(sw, wN)
        Nopen = sum(1 for p in sw if all(w.get(z, 0) == 1 for z in p))
        inV = sorted(P.index(z) for z in set(P) & V)
        consec = inV == list(range(min(inV), max(inV) + 1))
        check(M == n and P in PM and Sg in PM and Nopen == 0 and c == (a - 1, 1 - R) and g == 1 and consec
              and P not in PMN and weight(Sg, wN) - weight(P, wN) == 1,
              f"H1 a={a} R={R} n={n}: M={M}, N_n={Nopen}, y*={c}, g={g}, single strand={consec}, "
              f"W'_sigma - W'_pi = {weight(Sg, wN) - weight(P, wN)}, pi not maximal after Phi^N")

print("ALL OK" if ok else "SOME CHECK FAILED")
