# Curated by Paata Ivanisvili
# Random and adversarial dust sets: blocks, clusters, trees of Section 4 and the sets E_b of Section 5, built from the definitions in
# main.tex (exact integer/rational arithmetic); every claim of Lemmas 4.1, 4.2, 5.1, of (P1)-(P4), of (5.1), (5.6), (5.7) and of the
# chain argument in Lemma 5.2 is tested.   Usage: python3 dust_sets.py [runs] [seed]
import random, sys, bisect
from fractions import Fraction as F
from collections import Counter
T = {"a": (2, 2**10, 10, F(5, 2), F(25, 24), F(1, 1000), F(1, 1000), F(13, 3)), "b": (8, 8, 1, F(5, 2), F(25, 24), F(19, 16), F(5, 16), F(13, 12)),
     "c": (256, 256, 1, F(4), F(21, 10), F(7), F(1, 30), F(13, 384))}
TH = F(1, 10**7)
def union(iv):
    out = []
    for p, q in sorted(iv):
        if out and p <= out[-1][1]: out[-1][1] = max(out[-1][1], q)
        else: out.append([p, q])
    return out
def size(iv): return sum(q - p for p, q in union(iv))
def inside(p, q, un, st):
    k = bisect.bisect_right(st, p) - 1
    return k >= 0 and un[k][1] >= q
def wrap(iv, U):                                     # intervals on the line -> intervals in [0,U]
    out = []
    for p, q in iv:
        if q - p >= U: return [(0, U)]
        s = p // U; p, q = p - s * U, q - s * U
        out += [(p, q)] if q <= U else [(p, U), (0, q - U)]
    return out
def dist(A, B, U): return min(max(0, b[0] + s - a[1], a[0] - b[1] - s) for a in A for b in B for s in (-U, 0, U))
S = Counter(); worst = {}
def ck(name, ok, val=None):
    S[name] += 1
    if not ok: S["FAIL " + name] += 1
    if val is not None: worst[name] = max(worst.get(name, 0), float(val))
def run(rng):
    c = rng.choice("abbcc"); Q, M, m0, g_, lam, om, eta, al = T[c]
    L = rng.randint(1, 7 if c != "c" else 4); dL = 2**70
    small = rng.random() < 0.6; tiny = rng.random() < 0.35
    rat = [rng.choice([Q, Q, Q, Q + 1, 3 * Q, Q**2] + ([2**10, 2**12, 2**21, 40] if c == "a" else [M**2, M**2 * Q])) for _ in range(L - 1)]
    d = [dL]
    for r in rat: d.append(d[-1] * r)
    d = [None] + d[::-1]                             # d[1] > ... > d[L]
    rmax = {"a": TH, "b": F(1, 64), "c": F(1, 2)}[c]; rho = [None]
    for j in range(1, L + 1):
        r = rng.choice([rmax, rmax, rmax / 3, rmax * F(rng.randint(1, 1000), 1000)] + ([F(1, 10**9), F(1, 10**11), F(1, 10**13)] * 2 if small else []))
        if tiny and rng.random() < 0.85: r = F(1, 10**rng.randint(9, 14))
        rho.append(F(int(r * d[j]), d[j]))
    k = rng.choice([1, 1, 2, 2, 3, 4, 7, 20]); lI = k * d[1]
    circle = rng.random() < 0.35; U = lI if circle else lI + rng.choice([1, d[L], d[1] // 7, d[1], lI, 10 * lI])
    R = F(rng.choice([1, 1, 2, 5]) * rng.randint(4, 8), 4)
    # holes
    cap = rng.choice([60, 200, 400]); lev = [None]; un = []; mu = [lI]
    for j in range(1, L + 1):
        nc = lI // d[j]; cells = set(range(nc)) if nc <= cap else set(rng.randrange(nc) for _ in range(cap // 3))
        ends = [e for q in un for e in q]
        if nc > cap:
            for e in rng.sample(ends, min(len(ends), cap // 4)):
                for s in (-1, 0, 1):
                    if 0 <= e // d[j] + s < nc: cells.add(e // d[j] + s)
        sel = []; st = [q[0] for q in un]; dens = rng.choice([1, 1, 0.5]); mode = rng.choice(["r", "ends", "mix", "pair"])
        for z in sorted(cells):
            if rng.random() > dens: continue
            ln = int(rho[j] * d[j]) if rng.random() < 0.7 else rng.randint(1, max(1, int(rho[j] * d[j])))
            if ln < 1 or ln > rho[j] * d[j]: continue
            lo, hi = z * d[j], (z + 1) * d[j] - ln
            p = rng.randint(lo, hi)
            if mode == "ends" or (mode == "mix" and rng.random() < 0.5): p = rng.choice([lo, hi])
            if mode == "pair": p = hi if z % 2 == 0 else lo
            if ends and mode != "pair" and rng.random() < 0.7:           # close to an end point of a coarser hole
                i0 = bisect.bisect(ends, lo); near = [e for e in ends[max(0, i0 - 1): i0 + 3]]
                e = rng.choice(near); p = min(max(e - rng.choice([0, ln, ln // 2, ln + rng.randint(0, d[j] // 8), -rng.randint(0, d[j] // 8)]), lo), hi)
            if not inside(p, p + ln, un, st): sel.append((p, p + ln))
        lev.append(sel); un = union([tuple(x) for x in un] + sel); mu.append(lI - sum(q - p for p, q in un))
    if mu[L] <= 0: return
    N = [1]
    for j in range(1, L + 1): N.append(N[-1] + len(lev[j]))
    # blocks
    B = []; i = L; vt = [F(0)]
    while True:
        nu = 10 * R * U / mu[i]; e = d[i]
        gb = next((g for g in range(0, i) if nu * (sum(rho[g + 1:i + 1]) + vt[-1]) <= TH), i)
        light = gb < i and d[gb + 1] >= M**2 * e
        h = gb if light else max([x for x in range(1, i) if d[x] >= M * e], default=0)
        D = d[h + 1]; sig = sum(rho[h + 1:i + 1]); u = F(D, M) if light else F(e)
        B.append(dict(i=i, h=h, g=gb, light=light, nu=nu, e=e, D=D, m=i - h, s=sig, u=u, r=u / 6)); vt.append(al * sig + F(5, 8) * vt[-1])
        if h == 0: break
        i = h
    nB = len(B); S["blocks light" if any(b["light"] for b in B) else "only heavy"] += 1; S["sets, case " + c] += 1; S["block count %d" % nB] += 1
    for x, b in enumerate(B):
        i, h = b["i"], b["h"]
        if x + 1 < nB: ck("P1", B[x + 1]["e"] >= Q * b["D"])
        ck("P1", (b["D"] >= max(M**2, Q**(b["m"] - 1)) * b["e"]) if b["light"] else (b["D"] <= M * b["e"] and b["m"] <= m0))
        ck("P2", b["u"] <= b["D"] <= M * b["u"] and (x == 0 or b["u"] >= M * B[x - 1]["u"]))
        if c == "a" or b["light"]: ck("P3", all(1000 * (q - p) <= b["r"] for j in range(h + 1, i + 1) for p, q in lev[j]))
        ck("P4", vt[x + 1] <= F(1, 20))
        for j in range(h + 1, i + 1):
            ck("4.1 (i) number", len(lev[j]) * d[j] <= mu[h] + 2 * (N[h] - 1) * d[j], F(len(lev[j]) * d[j], mu[h] + 2 * (N[h] - 1) * d[j]))
            ck("4.1 (i) measure", mu[j - 1] - mu[j] <= F(7, 2) * rho[j] * mu[h]); ck("8 rho", mu[j - 1] - mu[j] <= 8 * rho[j] * mu[j - 1])
        ck("4.1 (ii) mu", mu[h] <= (F(25, 24) if b["light"] else lam) * mu[i], F(mu[h], mu[i]) / lam); ck("4.1 (ii) N", N[i] * b["e"] <= g_ * mu[i], N[i] * b["e"] / (g_ * mu[i]))
        own = lambda j: next(y for y, bb in enumerate(B) if bb["h"] < j <= bb["i"])
        if b["g"] >= 1: ck("levels g..i in blocks b..b+2", all(own(j) <= x + 2 for j in range(b["g"], i + 1)))
        else: ck("g = 0 only in the last two blocks", x >= nB - 2)
    # clusters
    cl = []
    for x, b in enumerate(B):
        for j in range(b["h"] + 1, b["i"] + 1):
            H = lev[j]; used = set()
            if not b["light"] and c != "a":
                prs = [(y, (y + 1) % len(H)) for y in range(len(H)) if len(H) > 1 and dist([H[y]], [H[(y + 1) % len(H)]], U) <= b["r"]]
                deg = Counter(z for pr in set(tuple(sorted(pr)) for pr in prs) for z in pr); ck("no hole joined with two", all(v == 1 for v in deg.values()))
                for y, z in set(tuple(sorted(pr)) for pr in prs): cl.append([x, j, [H[y], H[z]], None]); used |= {y, z}; S["joined pairs"] += 1
            cl += [[x, j, [H[y]], None] for y in range(len(H)) if y not in used]
    Y0 = None if circle else [(lI, U)]
    P = {j: ([p for p, q in lev[j]], [q for p, q in lev[j]]) for j in range(1, L + 1)}
    idx = {}
    for y, H in enumerate(cl):
        for q in H[2]: idx[(H[1], q)] = y
    for y, H in enumerate(cl):
        r = B[H[0]]["r"]; cand = []
        if Y0 and dist(H[2], Y0, U) <= r: cand.append(-1)
        for j in range(1, B[H[0]]["h"] + 1):
            for p, q in H[2]:
                for s in ((-U, 0, U) if circle else (0,)):
                    lo = bisect.bisect_left(P[j][1], p - r + s); hi = bisect.bisect_right(P[j][0], q + r + s)
                    cand += [idx[(j, lev[j][z])] for z in range(lo, hi)]
        H[3] = rng.choice(cand) if cand else None
    S["attached" ] += sum(H[3] is not None for H in cl); S["free"] += sum(H[3] is None for H in cl)
    def root(y, b):                                  # first ancestor of a block >= b, or Y_0 (= -1), or None
        z = cl[y][3]
        while z is not None and z != -1 and cl[z][0] < b: z = cl[z][3]
        return z
    prev = None
    for b in range(nB, -1, -1):                      # paper: block b+1; T_{b+1}(Y), D_{b+1}
        tr = {}
        if Y0: tr[-1] = []
        for y, H in enumerate(cl):
            if H[0] >= b: tr[y] = []
        for y, H in enumerate(cl):
            if H[0] < b:
                z = root(y, b)
                if z is not None: tr[z] += H[2]
        dl = (1 + om) * sum(B[a]["r"] for a in range(b))
        for y, hs in tr.items():
            Y = Y0 if y == -1 else cl[y][2]
            for q in hs:
                near = min(max(max(0, a[0] + s - q[0]), max(0, q[1] - a[1] - s)) for a in Y for s in (-U, 0, U)); ck("4.2 (i)", near <= dl, near / dl if dl else 0)
            if b < nB:
                ex = size(hs + Y) - size(Y); ck("4.2 (ii)", ex <= vt[b] * B[b]["e"], F(ex) / (vt[b] * B[b]["e"]) if ex else 0)
        if b < nB: ck("delta_b <= eta r_b", dl <= eta * B[b]["r"], dl / (eta * B[b]["r"]))
        DD = union([q for y, hs in tr.items() for q in hs + (Y0 if y == -1 else cl[y][2])]); sD = sum(q - p for p, q in DD)
        if b == nB and Y0:
            x0 = sorted(DD); gaps = [x0[z + 1][0] - x0[z][1] for z in range(len(x0) - 1)] + [x0[0][0] + U - x0[-1][1]]; ck("4.2 (iii)", 10 * max(gaps) >= lI, F(lI, 10 * max(gaps)))
        if b == nB and not Y0: ck("E_{B+1} = T", not DD)
        if prev is not None:
            st = [q[0] for q in DD]; ck("E_b in E_b+1", all(inside(p, q, DD, st) for p, q in prev[0]))
            fr = union([q for y, hs in tr.items() if y != -1 and cl[y][0] == b and cl[y][3] is None for q in hs + cl[y][2]])
            ck("(5.1) covering", size([tuple(q) for q in DD]) == size([tuple(q) for q in prev[0]] + [tuple(q) for q in fr]))
        if b < nB:
            bb = B[b]; r = bb["r"]; mi = mu[bb["i"]]; Eb = U - sD; ck("5.1 (i)", 5 * Eb >= 4 * mi, F(4 * mi, 5 * Eb))
            nb = int(8 * R * U / Eb); ck("8 <= n_b <= nu_b", 8 <= nb <= bb["nu"]); heavy2 = not bb["light"] and c != "a"
            free = [y for y in tr if y != -1 and cl[y][0] == b and cl[y][3] is None]
            for y in rng.sample(free, min(len(free), 12)):
                H0 = cl[y][2]; W = [(p - F(3, 5) * r, q + F(3, 5) * r) for p, q in H0]; Wu = union(wrap(W, U)); YY = []; part = []
                for z, hs in tr.items():
                    Yz = Y0 if z == -1 else cl[z][2]; hit = [(max(p, a), min(q, e)) for p, q in hs + Yz for a, e in Wu if max(p, a) <= min(q, e)]
                    if hit: ck("5.1 (ii) Y in calY", z != -1 and cl[z][0] == b and dist(Yz, H0, U) <= r); part += hit
                    if z != -1 and cl[z][0] == b and dist(Yz, H0, U) <= r: YY.append(z)
                if heavy2: ck("calY = {H0}", YY == [y])
                else: ck("5.1 (ii) number", all(v * d[j] <= 3 * r + 2 * d[j] for j, v in Counter(cl[z][1] for z in YY).items()))
                bd = (12 * bb["s"] + 6 * vt[b]) * r if heavy2 else (3 * r + 2 * bb["D"]) * bb["s"] + vt[b] * (6 * r + 2 * bb["m"] * bb["e"])
                ck("5.1 (ii) measure", size(part) <= bd, F(size(part)) / bd if part else 0)
                # chains (Lemma 5.2), on the line
                tau = r / 10**4 / nb; sets = [q for q in tr[y] + H0]; q0 = rng.choice(sets); x = q0[0] + (q0[1] - q0[0]) * F(rng.randint(0, 1000), 1000)
                lift = sorted((p + s, q + s) for p, q in DD for s in (-U, 0, U)); lift = union(lift); pl = [q[0] for q in lift]
                Wl = union([(p + s, q + s) for p, q in W for s in (-U, 0, U)]); comp = next(w for w in Wl if w[0] <= x <= w[1])
                for _ in range(4):
                    t = tau * (F(1, 2) + F(rng.randint(0, 10**6), 2 * 10**6)); hits = []
                    for p, q in lift[max(0, bisect.bisect(pl, comp[0]) - 1): bisect.bisect(pl, comp[1])]:
                        a = -((x - max(p, comp[0])) // t); e = (min(q, comp[1]) - x) // t
                        if a <= e: hits.append((a, e))
                    z = sum(e - a + 1 for a, e in hits) - 1; lo = hi = 0; k0 = next(k for k, (a, e) in enumerate(hits) if a <= 0 <= e); cnt = hits[k0][1] - hits[k0][0] + 1; lo, hi = hits[k0]
                    k = k0 + 1
                    while k < len(hits) and hits[k][0] - hi <= nb: hi = hits[k][1]; cnt += hits[k][1] - hits[k][0] + 1; k += 1
                    k = k0 - 1
                    while k >= 0 and lo - hits[k][1] <= nb: lo = hits[k][0]; cnt += hits[k][1] - hits[k][0] + 1; k -= 1
                    half = union([(p + s - r / 2, q + s + r / 2) for p, q in H0 for s in (-U, 0, U)]); ck("chain stays within r_b/2 of H0", any(w[0] <= x + lo * t and x + hi * t <= w[1] for w in half))
                    if c == "a" and not bb["light"]: ck("chain (a): within r_b/10 of x", max(-lo, hi) * t <= r / 10, max(-lo, hi) * t / (r / 10))
                    ck("#G <= 1 + z", cnt <= 1 + z)
                    if z == 0: ck("z = 0: G = {0}", cnt == 1 and lo == hi == 0)
            if len(DD) * nb < 60000:                 # Lemma 5.1 (iii)
                t = r / 10**4 / nb * F(rng.randint(1, 1000), 1000); sh = []
                for p, q in DD: sh += [(p - nb * t, q)] if q - p >= t else [(p - k * t, q - k * t) for k in range(nb + 1)]
                ck("5.1 (iii)", 2 * (U - size(wrap(sh, U))) >= Eb, F(Eb) / (2 * (U - size(wrap(sh, U)))))
        prev = (DD,)
runs = int(sys.argv[1]) if len(sys.argv) > 1 else 200; rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
for _ in range(runs): run(rng)
for k in sorted(S): print("%-38s %9d%s" % (k, S[k], "   largest quotient %.4f" % worst[k] if k in worst else ""))
print("failures:", sum(v for k, v in S.items() if k.startswith("FAIL")))
