# Curated by Paata Ivanisvili
# Hostile audit A of constructor_A.md (N032). The chain (5.3), (5.4), Step 4, Step 5 of Proposition 2 on the integer grid (N = 1, J = 3),
# with exact geometry (three lattices of intervals of length 3*2^k with the 1/3-shift, all end points integers), for operators WITHOUT structure:
# random matrices, a non-local rank-one operator, a far "transport" operator, discretized Hilbert transform, sibling shift, identity,
# and a sublinear maximum of linear operators.  Hypothesis (H) is used exactly as in the proof: for the 2^m functions g_G only, with the
# smallest constant C for which |T g_G| <= C sum_j A_{S_j}|g_G| on P with explicit 1/2-sparse principal-cube families S_j(g_G).
# Second pass (ARB = True): the same with sparse families of ARBITRARY intervals (each interval is enlarged at random by a factor <= 2, so the
# families are 1/4-sparse and lie in no lattice); this is the hypothesis in the form of the source paper (Definition 2.2 there).
# Run: nice -n 10 python3 check_prop2_chain.py
import itertools
import numpy as np

rng = np.random.default_rng(32)
J, KMAX = 3, 12      # sparse families start at generation KMAX
KTOP = KMAX + 6      # generations available for R*


def lattice_interval(a, k, x):
    """The interval of generation k (length 3*2^k) of lattice a in {0,1,2} that contains the cell [x, x+1)."""
    L = 3 * 2 ** k
    s = OFF[a][k]      # nested version of the 1/3-shift: s_{k+1} = s_k mod 3*2^k
    m = (x - s) // L
    return s + m * L, L


OFF = [[0] * (KTOP + 1) for _ in range(3)]


def make_offsets():
    """Search offsets with the covering property: every integer interval of length l lies in a lattice interval of length <= 6 l."""
    # generation k of lattice a: end points = s_k + 3*2^k Z, nested: s_{k+1} in {s_k, s_k + 3*2^k} mod 3*2^{k+1}.
    # start: s_0 = 0,1,2 for a = 0,1,2; keep the three residues s_k / 2^k distinct mod 3 with gaps 1.
    for a in range(3):
        OFF[a][0] = a
    for k in range(KTOP):
        L = 3 * 2 ** k
        for combo in itertools.product((0, 1), repeat=3):
            c = [(OFF[a][k] + combo[a] * L) % (2 * L) for a in range(3)]
            srt = sorted(c)
            gaps = [srt[1] - srt[0], srt[2] - srt[1], srt[0] + 2 * L - srt[2]]
            if min(gaps) == 2 * L // 3:
                for a in range(3):
                    OFF[a][k + 1] = c[a]
                break
        else:
            raise RuntimeError("no nested offsets")


make_offsets()


def star(lo, hi):
    """(3.2): lattice index and interval R* containing 3R = [2lo-hi, 2hi-lo), length <= 18 |R|."""
    l = hi - lo
    a0, b0 = lo - l, hi + l
    for k in range(KTOP + 1):
        if 3 * 2 ** k < 3 * l:
            continue
        for a in range(3):
            s, L = lattice_interval(a, k, a0)
            if s + L >= b0:
                assert L <= 18 * l
                return a, (s, s + L)
    raise RuntimeError


class Avg:
    def __init__(self, g, x0):
        self.x0, self.n = x0, len(g)
        self.c = np.concatenate([[0.0], np.cumsum(np.abs(g))])

    def __call__(self, lo, hi):
        a = min(max(lo - self.x0, 0), self.n)
        b = min(max(hi - self.x0, 0), self.n)
        return (self.c[b] - self.c[a]) / (hi - lo)


def principal(g, x0, a):
    """1/2-sparse family in lattice a: principal intervals of |g| with factor 2, from a generation that covers supp g."""
    av = Avg(g, x0)
    n = len(g)
    fam = []
    tops = {lattice_interval(a, KMAX, x) for x in (x0, x0 + n - 1)}
    stack = [(s, L, KMAX, None) for s, L in tops]
    while stack:
        s, L, k, ref = stack.pop()
        v = av(s, s + L)
        if v == 0:
            continue
        if ref is None or v > 2 * ref:
            fam.append((s, s + L))
            ref = v
        if k > 0:
            stack.append((s, L // 2, k - 1, ref))
            stack.append((s + L // 2, L // 2, k - 1, ref))
    return fam


def sparse_sum(fams, g, x0, p0, np_):
    av = Avg(g, x0)
    out = np.zeros(np_)
    for fam in fams:
        for lo, hi in fam:
            a, b = max(lo - p0, 0), min(hi - p0, np_)
            if a < b:
                out[a:b] += av(lo, hi)
    return out


def covering_selftest():
    for _ in range(4000):
        l = int(rng.integers(1, 200))
        lo = int(rng.integers(-2000, 2000))
        ok = False
        for k in range(KMAX + 1):
            if 3 * 2 ** k > 6 * l:
                break
            for a in range(3):
                s, L = lattice_interval(a, k, lo)
                ok |= s + L >= lo + l
        assert ok, (l, lo)
        for a in range(3):  # nestedness
            k = int(rng.integers(0, KMAX))
            s, L = lattice_interval(a, k, lo)
            S, LL = lattice_interval(a, k + 1, lo)
            assert S <= s and s + L <= S + LL


def operators(p0, npts, x0, n):
    """Matrices from cells of 3P to cells of P."""
    yy = x0 + np.arange(n)
    xx = p0 + np.arange(npts)
    d = xx[:, None] - yy[None, :]
    H = np.where(d != 0, 1.0 / np.where(d == 0, 1, d), 0.0) / np.pi
    yield "random signs matrix/|3P|", rng.choice([-1.0, 1.0], size=(npts, n)) / n
    yield "random kernel sign/|x-y|", H * rng.choice([-1.0, 1.0], size=d.shape)
    yield "Hilbert", H
    yield "identity + far transport", 1.0 * (d == 0) + 0.3 * (d == npts // 2 + 3)
    yield "rank one, separated supports", np.outer(xx < p0 + 8, (yy > p0 + npts // 2) * rng.normal(size=n)) / n
    B = np.zeros((npts, n))
    for k in range(1, int(np.log2(npts)) + 1):   # sibling shift in D(P)
        L = 2 ** k
        for s in range(p0, p0 + npts, L):
            i = np.arange(s, s + L) - p0
            u = np.where(np.arange(L) < L // 2, 1.0, -1.0)
            B[np.ix_(i, i + p0 - x0)] += np.outer(rng.choice([-1, 1]) * u, np.roll(u, L // 4)) / L
    yield "random dyadic shift", B


def perturb(fam):
    out = set()
    for lo, hi in fam:
        l = hi - lo
        a = int(rng.integers(0, l + 1)); b = int(rng.integers(0, l - a + 1))
        out.add((lo - a, hi + b))
    return sorted(out)


covering_selftest()
print("covering and nestedness self-test passed")
worst = {}
for rep in range(12):
    ARB = rep >= 6
    ETA = 0.25 if ARB else 0.5
    lev = 6
    npts = 2 ** lev
    p0 = int(rng.integers(-50, 50))
    x0, n = p0 - npts, 3 * npts
    ops = dict(operators(p0, npts, x0, n))
    ops["sublinear max(Hilbert, shift)"] = None
    for name, T in ops.items():
        def app(v, name=name, T=T):
            if T is None:
                return np.maximum(np.abs(ops["Hilbert"] @ v), np.abs(ops["random dyadic shift"] @ v))
            return T @ v
        kind = rep % 3
        g = np.zeros(n)
        if kind == 0:
            g = rng.normal(size=n)
        elif kind == 1:
            idx = rng.choice(n, size=12, replace=False)
            g[idx] = rng.normal(size=12) * 10
        else:
            g = np.exp(3 * rng.normal(size=n)) * rng.choice([-1, 1], size=n)
        # all dyadic W of P and ess sup_W |T(g 1_{(3W)^c})|
        info = []
        for k in range(lev + 1):
            l = 2 ** k
            for s in range(p0, p0 + npts, l):
                gg = g.copy()
                gg[max(s - l - x0, 0):min(s + 2 * l - x0, n)] = 0
                info.append((l, s, np.abs(app(gg)[s - p0:s - p0 + l]).max()))
        M = np.zeros(npts)
        for l, s, v in info:
            M[s - p0:s - p0 + l] = np.maximum(M[s - p0:s - p0 + l], v)
        for q in (0.3, 0.6, 0.85, 0.95):
            lam = np.quantile(M, q) * 0.999
            if lam <= 0:
                continue
            bad = sorted([(l, s, v) for l, s, v in info if v > lam], key=lambda t: -t[0])
            W = []
            for l, s, v in bad:
                if all(s + 2 * l <= s2 - l2 or s2 + 2 * l2 <= s - l for l2, s2, _ in W):
                    W.append((l, s, v))
            uni = len({c for l, s, v in bad for c in range(s, s + l)})
            assert uni <= 9 * sum(l for l, _, _ in W)                     # Step 1
            W = W[:7]
            m = len(W)
            Gs = [G for r in range(m + 1) for G in itertools.combinations(range(m), r)]
            fam, Tg, C = {}, {}, 0.0
            for G in Gs:
                gG = g.copy()
                for k in G:
                    l, s, _ = W[k]
                    gG[max(s - l - x0, 0):min(s + 2 * l - x0, n)] = 0
                fam[G] = [principal(gG, x0, a) for a in range(3)]
                if ARB:
                    fam[G] = [perturb(z) for z in fam[G]]
                Tg[G] = app(gG)
                A = sparse_sum(fam[G], gG, x0, p0, npts)
                t = np.abs(Tg[G])
                assert not np.any((A == 0) & (t > 1e-13))
                C = max(C, (t[A > 0] / A[A > 0]).max() if np.any(A > 0) else 0.0)
            avg = Avg(g, x0)
            full = tuple(range(m))
            nG = {}
            for G in Gs:
                cnt = {}
                for a in range(3):
                    for lo, hi in fam[G][a]:
                        key = star(lo, hi)
                        cnt[key] = cnt.get(key, 0) + 1
                nG[G] = cnt
            aQ = {}
            for G in Gs:
                w = 2.0 ** (2 - m) + (1.0 if G == full else 0.0)
                for key, c in nG[G].items():
                    aQ[key] = aQ.get(key, 0.0) + w * c
            r53 = r54 = 0.0
            for k, (l, s, v) in enumerate(W):
                for G in Gs:
                    if k in G:
                        lhs = np.abs(Tg[G][s - p0:s - p0 + l]).max()
                        rhs = 18 * C * sum(c * avg(*Q) for (a, Q), c in nG[G].items() if Q[0] <= s and s + l <= Q[1])
                        assert lhs <= rhs * (1 + 1e-9) + 1e-12, "(5.3) fails"
                        if rhs > 0:
                            r53 = max(r53, lhs / rhs)
                rhs = 18 * C * sum(c * avg(*Q) for (a, Q), c in aQ.items() if Q[0] <= s and s + l <= Q[1])
                assert v <= rhs * (1 + 1e-9) + 1e-12, "(5.4) fails"
                r54 = max(r54, v / rhs)
            # Step 4: Carleson constant (eta = 1/2): 5*18*J/eta = 540
            car = 0.0
            for (a, Q0) in aQ:
                tot = sum(c * (Q[1] - Q[0]) for (b, Q), c in aQ.items() if b == a and Q0[0] <= Q[0] and Q[1] <= Q0[1])
                car = max(car, tot / (Q0[1] - Q0[0]))
            assert car <= 5 * 18 * 3 / ETA
            # final inequality for the selected cubes, J = 3, eta = 1/2: sum |W_k| <= 45*18^2*27*C/eta * ||g||_1/lambda
            ratio = sum(l for l, _, _ in W) * lam / (C * np.abs(g).sum())
            assert ratio <= 45 * 18 ** 2 * 27 / ETA
            w = worst.setdefault(name + (" [arbitrary intervals]" if ARB else ""), [0, 0, 0, 0])
            for i, z in enumerate((r53, r54, car, ratio)):
                w[i] = max(w[i], z)
print("operator: max (5.3) lhs/rhs, max (5.4) lhs/rhs, max Carleson constant of a (bound 540; 1080 for arbitrary intervals), max lambda*sum|W_k|/(C ||g||_1)")
for name, w in worst.items():
    print(f"  {name:54s} {w[0]:.4f} {w[1]:.4f} {w[2]:7.2f} {w[3]:.3f}")
print("all assertions passed: (5.3), (5.4), Step 1, Step 4, Step 5")
