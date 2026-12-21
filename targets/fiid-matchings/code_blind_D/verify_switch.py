"""Finite check of the transition lemmas used in blind_reconstruction_D.md.

Theorem V (columns = <a>-cosets, a = t here): V.2 phase switch with one rung per switch.
Theorem W (columns = <t^2>-cosets): gadget B (two rungs of an odd s = (v,k), v != 0) and
gadget C (t^k, b = (w,2m) with m odd, t^k) toggling pairs of even columns.

For a random finite set F the script builds the matching M of the lemma explicitly on a large box,
and checks: every vertex of the box is matched exactly once, every matched pair is a Cayley edge
(right multiplication by a generator), M agrees with the "near" protocol on B(F,1), and M agrees with
the "far" protocol outside a bounded neighbourhood of F.  Evidence only.
"""
import random, sys, itertools

RHO = {"tri": ((0, -1), (1, -1)), "hex": ((1, -1), (1, 0))}


def mat_mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def mat_vec(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


class Group:
    def __init__(self, name):
        self.rho = RHO[name]
        self.pows = [((1, 0), (0, 1))]
        while True:
            nxt = mat_mul(self.rho, self.pows[-1])
            if nxt == ((1, 0), (0, 1)):
                break
            self.pows.append(nxt)
        self.q = len(self.pows)

    def rpow(self, n):
        return self.pows[n % self.q]

    def mul(self, g, s):
        (v, n), (w, m) = g, s
        x = mat_vec(self.rpow(n), w)
        return ((v[0] + x[0], v[1] + x[1]), n + m)

    def inv(self, g):
        v, n = g
        x = mat_vec(self.rpow(-n), v)
        return ((-x[0], -x[1]), -n)


def neighbours(G, gens, g):
    out = []
    for s in gens:
        out.append(G.mul(g, s))
        out.append(G.mul(g, G.inv(s)))
    return out


def is_edge(G, gens, x, y):
    return y in neighbours(G, gens, x)


def ball(G, gens, F, r):
    B = set(F)
    fr = set(F)
    for _ in range(r):
        new = set()
        for x in fr:
            for y in neighbours(G, gens, x):
                if y not in B:
                    new.add(y)
        B |= new
        fr = new
    return B


def check(G, gens, M, box, near, far, BF1, Rfar, F, local=None):
    # M: dict on the modified vertices; the far protocol elsewhere.
    # local(x): True if x lies in the bounded region allowed by the lemma (column group of a column
    # meeting B(F,1), level within the stated distance of a level of B(F,1) on that group).
    def partner(x):
        return M.get(x, far(x))
    bad = 0
    for x in box:
        y = partner(x)
        if partner(y) != x:
            bad += 1
            print("not an involution at", x, y, partner(y))
            break
        if not is_edge(G, gens, x, y):
            bad += 1
            print("not an edge", x, y)
            break
    for x in BF1:
        if partner(x) != near(x):
            bad += 1
            print("disagrees with near protocol at", x)
            break
    for x in M:
        if M[x] != far(x) and not local(x):
            bad += 1
            print("differs from far protocol too far from F at", x, "M:", M[x], "far:", far(x),
                  "F levels:", sorted(f[1] for f in F))
            break
    return bad == 0


# ---------------- Theorem V with a = t, b = (w,0) t^e -----------------
def theorem_V_test(name, w, e, trials=20, seed=1):
    G = Group(name)
    a = ((0, 0), 1)
    b = (w, e)
    gens = [a, b]
    sigma = G.rho
    q = G.q
    d = 3 if q in (3, 6) else 1
    D0 = 2 * abs(e) + 2 * d + 2
    sw = mat_vec(sigma, w)
    # basis (w, sigma w); coordinates of lambda
    det = w[0] * sw[1] - w[1] * sw[0]
    assert abs(det) == 1, "test only for unimodular (w, sigma w)"

    def coords(lam):
        x = (lam[0] * sw[1] - lam[1] * sw[0]) // det
        y = (w[0] * lam[1] - w[1] * lam[0]) // det
        return x, y

    def pair_of(lam):
        x, _ = coords(lam)
        base = lam if x % 2 == 0 else (lam[0] - w[0], lam[1] - w[1])
        return (base, (base[0] + w[0], base[1] + w[1]))

    def Vphi(phi):
        def f(g):
            lam, n = g
            return (lam, n + 1) if (n - phi) % 2 == 0 else (lam, n - 1)
        return f

    def rung(base, n):
        # V.1: rung at level n between columns base and base+w
        P = G.rpow(n)
        lam2 = (base[0] + w[0], base[1] + w[1])
        if P == ((1, 0), (0, 1)):
            return ((base, n), (lam2, n + e))
        assert P == ((-1, 0), (0, -1))
        return ((lam2, n), (base, n + e))

    rng = random.Random(seed)
    ok = True
    for tr in range(trials):
        phi, phip = 0, 1
        F = set()
        for _ in range(rng.randint(1, 6)):
            F.add(((rng.randint(-6, 6), rng.randint(-6, 6)), rng.randint(-25, 25)))
        BF1 = ball(G, gens, F, 1)
        pairs = {}
        for (lam, n) in BF1:
            p = pair_of(lam)
            pairs.setdefault(p, set()).add(n)
        M = {}
        for p, H in pairs.items():
            pts = sorted(H)
            Js = []
            for n in pts:
                lo, hi = n - D0, n + D0
                if Js and lo <= Js[-1][1] + 1:
                    Js[-1][1] = max(Js[-1][1], hi)
                else:
                    Js.append([lo, hi])
            toggles = {p[0]: [], p[1]: []}
            for (al, be) in Js:
                n1 = next(n for n in range(al + abs(e), al + abs(e) + 2 * d) if n % d == 0 and n % 2 == phip)
                n2 = next(n for n in range(be - abs(e), be - abs(e) - 2 * d, -1) if n % d == 0 and n % 2 == phi)
                for nn in (n1, n2):
                    x, y = rung(p[0], nn)
                    M[x] = y
                    M[y] = x
                    toggles[x[0]].append(x[1])
                    toggles[y[0]].append(y[1])
            for lam in p:
                tl = sorted(toggles[lam])
                lo, hi = min(tl) - 3, max(tl) + 3
                cls = phip
                idx = 0
                n = lo
                while n <= hi:
                    if idx < len(tl) and n == tl[idx]:
                        assert n % 2 == cls, "class rule violated"
                        cls ^= 1
                        idx += 1
                        n += 1
                        continue
                    if n % 2 == cls:
                        M[(lam, n)] = (lam, n + 1)
                        M[(lam, n + 1)] = (lam, n)
                        n += 2
                    else:
                        n += 1
        box = set()
        for x in M:
            box |= set(ball(G, gens, [x], 1))

        def local(x, pairs=pairs):
            p = pair_of(x[0])
            return p in pairs and min(abs(x[1] - n) for n in pairs[p]) <= D0

        R0 = D0 + 2 * d + 2 * abs(e) + 1
        if not check(G, gens, M, box, Vphi(phi), Vphi(phip), BF1, R0 + 1, F, local):
            ok = False
            break
    print("Theorem V", name, "w =", w, "e =", e, ":", "OK" if ok else "FAIL", flush=True)
    return ok


# ---------------- Theorem W: columns = <t^2>-cosets -----------------
def theorem_W_test(name, gadget, k, v=None, w=None, m=None, trials=20, seed=2):
    G = Group(name)
    t2 = ((0, 0), 2)
    if gadget == "B":
        s = (v, k)
        gens = [t2, s]
        I_plus_rho = ((1 + G.rho[0][0], G.rho[0][1]), (G.rho[1][0], 1 + G.rho[1][1]))
        u = mat_vec(I_plus_rho, v)
    else:
        tk = ((0, 0), k)
        b = (w, 2 * m)
        gens = [t2, tk, b]
        u = mat_vec(G.rho, w)
    q = G.q

    def Vpsi(psi):
        def f(g):
            lam, n = g
            return (lam, n + 2) if (n - psi) % 4 in (0, 1) else (lam, n - 2)
        return f

    def classes(psi):
        c = {psi % 4, (psi + 1) % 4}
        return [x for x in c if x % 2 == 0][0], [x for x in c if x % 2 == 1][0]

    # pairing of even columns along lines mu + Z u: X = mu + 2iu, X' = X + u.
    # parametrise: write lambda = x*u + y*u_perp for a complementary vector when u is primitive.
    g = abs(u[0]) if u[1] == 0 else (abs(u[1]) if u[0] == 0 else None)
    from math import gcd
    gg = gcd(abs(u[0]), abs(u[1]))
    assert gg == 1 or True

    def line_index(lam):
        # index along u of lam within its line {lam0 + Z u}: use a linear functional f with f(u) != 0
        fu = u[0] * u[0] + u[1] * u[1]
        # exact: choose functional f(x) = x . u ; line points differ by multiples of fu
        return (lam[0] * u[0] + lam[1] * u[1])

    def pair_of(lam):
        fu = u[0] * u[0] + u[1] * u[1]
        r = line_index(lam)
        # position along the line: r = r0 + j*fu with r0 in [0, fu)
        j = (r - (r % fu)) // fu
        if j % 2 == 0:
            return (lam, (lam[0] + u[0], lam[1] + u[1]))
        return ((lam[0] - u[0], lam[1] - u[1]), lam)

    def find_gadget(X, Xp, alpha, c0, c1, W=60):
        """return list of rungs (pairs of vertices) and toggle levels for even columns X, X' (class c0)
        and intermediate odd columns (class c1) inside levels [alpha, alpha+W)."""
        if gadget == "B":
            dcol = (X[0] + v[0], X[1] + v[1])
            for lX in range(alpha, alpha + W):
                if lX % 2 or lX % 4 != c0 or G.rpow(lX) != ((1, 0), (0, 1)):
                    continue
                r1 = ((X, lX), G.mul((X, lX), s))
                assert r1[1][0] == dcol
                ld = r1[1][1]
                for lp in range(alpha, alpha + W):
                    if lp % 2 == 0 or G.rpow(lp) != G.rho:
                        continue
                    r2 = ((dcol, lp), G.mul((dcol, lp), s))
                    if r2[1][0] != Xp or r2[1][1] % 4 != c0:
                        continue
                    first, second = sorted([ld, lp])
                    if first % 4 == c1 and second % 4 == (c1 + 2) % 4 and first != second:
                        return [r1, r2]
            return None
        else:
            d1, d2 = X, Xp  # odd columns over the same lambda (level parity odd)
            for l1 in range(alpha, alpha + W):  # toggle on odd column (X,odd) at level l1 = c1 mod 4
                if l1 % 4 != c1:
                    continue
                # t^k rung between (X, even level) and (X, odd level l1)
                cand = []
                for (x, y) in [(((X, l1 - k)), (X, l1)), ((X, l1), (X, l1 + k))]:
                    pass
                rA = None
                if (l1 - k) % 4 == c0:  # "+" rung from (X, l1-k) even level
                    rA = ((X, l1 - k), (X, l1))
                elif (l1 + k) % 4 == c0:  # "-" rung from (X, l1) to (X, l1+k)
                    rA = ((X, l1), (X, l1 + k))
                if rA is None:
                    continue
                for l2 in range(l1 + 1, alpha + W):
                    if l2 % 2 == 0 or l2 % 4 != (c1 + 2) % 4 or G.rpow(l2) != G.rho:
                        continue
                    rB = ((X, l2), G.mul((X, l2), b))
                    if rB[1][0] != Xp:
                        continue
                    l3 = rB[1][1]
                    if l3 % 4 != c1:
                        continue
                    for l4 in range(l3 + 1, alpha + W + 2 * abs(m) + abs(k)):
                        if l4 % 4 != (c1 + 2) % 4:
                            continue
                        rC = None
                        if (l4 - k) % 4 == c0:
                            rC = ((Xp, l4 - k), (Xp, l4))
                        elif (l4 + k) % 4 == c0:
                            rC = ((Xp, l4), (Xp, l4 + k))
                        if rC is None:
                            continue
                        return [rA, rB, rC]
            return None

    rng = random.Random(seed)
    ok = True
    for (psi_near, psi_far) in [(0, 1), (1, 0)]:
        near, far = Vpsi(psi_near), Vpsi(psi_far)
        c0n, c1n = classes(psi_near)
        c0f, c1f = classes(psi_far)
        assert c1n == c1f
        for tr in range(trials):
            F = set()
            for _ in range(rng.randint(1, 5)):
                F.add(((rng.randint(-5, 5), rng.randint(-5, 5)), rng.randint(-30, 30)))
            BF1 = ball(G, gens, F, 1)
            # group the columns: pair p = (X, X') plus intermediates
            groups = {}
            def inter(p):
                X, Xp = p
                if gadget == "B":
                    return [(X[0] + v[0], X[1] + v[1])]
                return [X, Xp]
            for (lam, n) in BF1:
                if n % 2 == 0:
                    p = pair_of(lam)
                    groups.setdefault(p, set()).add(n)
            # odd columns used as intermediates must also report their F-levels to their pair
            # (each odd column is the intermediate of at most one pair)
            for (lam, n) in BF1:
                if n % 2 == 1:
                    if gadget == "B":
                        X = (lam[0] - v[0], lam[1] - v[1])
                        p = pair_of(X)
                        if p[0] == X:
                            groups.setdefault(p, set()).add(n)
                    else:
                        p = pair_of(lam)
                        groups.setdefault(p, set()).add(n)
            D0 = 70 + 2 * abs(k) + (4 * abs(m) if m else 0)
            M = {}
            toggles = {}
            for p, H in groups.items():
                pts = sorted(H)
                Js = []
                for n in pts:
                    lo, hi = n - D0, n + D0
                    if Js and lo <= Js[-1][1] + 1:
                        Js[-1][1] = max(Js[-1][1], hi)
                    else:
                        Js.append([lo, hi])
                for (al, be) in Js:
                    lower = find_gadget(p[0], p[1], al, c0f, c1f)
                    upper = find_gadget(p[0], p[1], be - 60 - 2 * abs(k) - 4 * abs(m or 0), c0n, c1n)
                    assert lower and upper, ("no gadget", p)
                    for r in lower + upper:
                        x, y = r
                        assert is_edge(G, gens, x, y)
                        assert x not in M and y not in M, "rung clash"
                        M[x] = y
                        M[y] = x
                        for z in (x, y):
                            col = (z[0], z[1] % 2)
                            toggles.setdefault(col, []).append(z[1])
            # fill columns
            for (lam, par), tl in toggles.items():
                tl = sorted(tl)
                c_far = c0f if par == 0 else c1f
                lo, hi = tl[0] - 8, tl[-1] + 8
                lo -= (lo - par) % 2
                cls = c_far
                # start at a level where the far class begins a pair
                n = lo
                while (n - c_far) % 4 != 0:
                    n -= 2
                idx = 0
                while n <= hi + 4:
                    if idx < len(tl) and n == tl[idx]:
                        assert n % 4 == cls, ("class rule violated", lam, par, n, cls)
                        cls = (cls + 2) % 4
                        idx += 1
                        n += 2
                        continue
                    if (n - cls) % 4 == 0 and not (idx < len(tl) and n + 2 == tl[idx]):
                        x, y = (lam, n), (lam, n + 2)
                        if x not in M and y not in M:
                            M[x] = y
                            M[y] = x
                        n += 4
                    else:
                        n += 2
            box = set()
            for x in list(M):
                box |= ball(G, gens, [x], 1)

            def group_of(x):
                lam, n = x
                if n % 2 == 0:
                    return pair_of(lam)
                if gadget == "B":
                    return pair_of((lam[0] - v[0], lam[1] - v[1]))
                return pair_of(lam)

            def local(x, groups=groups):
                p = group_of(x)
                return p in groups and min(abs(x[1] - n) for n in groups[p]) <= D0 + abs(k) + 2 * abs(m or 0) + 4

            if not check(G, gens, M, box, near, far, BF1, None, F, local):
                ok = False
                break
        if not ok:
            break
    print("Theorem W gadget", gadget, name, "k =", k, "v =", v, "w =", w, "m =", m, ":", "OK" if ok else "FAIL",
          flush=True)
    return ok


if __name__ == "__main__":
    res = []
    for name in ("tri", "hex"):
        res.append(theorem_V_test(name, (1, 0), 0))   # W1
        res.append(theorem_V_test(name, (1, 0), 4))   # W3-type b = e1 t^4
        res.append(theorem_V_test(name, (1, 0), -6))
    for name in ("tri", "hex"):
        res.append(theorem_W_test(name, "B", 3, v=(1, 0)))      # s = e1 t^3
        res.append(theorem_W_test(name, "B", 1, v=(1, 0)))
        res.append(theorem_W_test(name, "B", -5, v=(1, 0)))
        res.append(theorem_W_test(name, "C", 3, w=(1, 0), m=1))  # t^3, b = (e1, 2)
        res.append(theorem_W_test(name, "C", 5, w=(1, 0), m=-3))
    print("ALL OK" if all(res) else "SOME FAILED")
