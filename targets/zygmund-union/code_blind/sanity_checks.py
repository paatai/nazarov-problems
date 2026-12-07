"""Numerical sanity checks for the blind reconstruction of B1-B6 (evidence only, not proofs).

Conventions: T = R/Z with Lebesgue measure; e_r(x) = exp(2 pi i r x); chi_hat(r) = int_E exp(-2 pi i r x) dx.
"""
import itertools
import math
import numpy as np

rng = np.random.default_rng(12345)


def rep_function(A, B=None):
    """Return dict r -> #{(a,b) in A x B: a - b = r, a != b}."""
    if B is None:
        B = A
    cnt = {}
    for a in A:
        for b in B:
            if a != b:
                cnt[a - b] = cnt.get(a - b, 0) + 1
    return cnt


def R_of(A):
    c = rep_function(A)
    return max(c.values()) if c else 0


def random_ZR_set(size, span, R, tries=20000):
    """Greedy random subset of [0, span] with R(A) <= R."""
    A = []
    cnt = {}
    for _ in range(tries):
        if len(A) >= size:
            break
        x = int(rng.integers(0, span + 1))
        if x in A:
            continue
        new = {}
        ok = True
        for a in A:
            for d in (x - a, a - x):
                new[d] = new.get(d, 0) + 1
                if cnt.get(d, 0) + new[d] > R:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            A.append(x)
            for d, v in new.items():
                cnt[d] = cnt.get(d, 0) + v
    return sorted(A)


def check_B1_gluing(R=2, nblocks=6, trials=30):
    worst = 0
    for _ in range(trials):
        blocks1, blocks2 = [], []
        for _ in range(nblocks):
            A1 = random_ZR_set(int(rng.integers(2, 7)), 40, R)
            A2 = [a for a in random_ZR_set(int(rng.integers(2, 7)), 40, R) if a not in A1]
            blocks1.append(A1)
            blocks2.append(A2)
        D = 1
        L1, L2 = [], []
        for A1, A2 in zip(blocks1, blocks2):
            allv = A1 + A2
            c = 1 - min(allv)
            Lj = max(allv) + c
            L1 += [D * (a + c) for a in A1]
            L2 += [D * (a + c) for a in A2]
            D = 2 * D * Lj + 1
        worst = max(worst, R_of(L1), R_of(L2))
        assert R_of(L1) <= R and R_of(L2) <= R, (L1, L2)
    return worst


def check_B2_clusters(R=2, J=3, trials=20):
    worst_ratio = 0.0
    for _ in range(trials):
        G = random_ZR_set(12, 300, R)
        s = sorted(rng.choice(np.arange(-50, 51), size=J, replace=False).tolist())
        Lam = sorted(set(g + sj for g in G for sj in s))
        # cluster label: gamma(lambda) with minimal j
        lab = {}
        for lam in Lam:
            for sj in s:
                if lam - sj in G:
                    lab[lam] = lam - sj
                    break
        cnt = {}
        for a in Lam:
            for b in Lam:
                if a != b and lab[a] != lab[b]:
                    cnt[a - b] = cnt.get(a - b, 0) + 1
        mx = max(cnt.values())
        worst_ratio = max(worst_ratio, mx / (J * J * R))
        assert mx <= J * J * R
    return worst_ratio


def check_B3_clusters(q0=1.3, trials=40):
    K = 1 + math.ceil(1 / (math.sqrt(q0) - 1))
    R0 = math.floor(1 + math.log(q0 / (q0 - 1)) / math.log(q0))
    Rp = 2 * R0 + 4 * (1 + math.log(K) / math.log(q0))
    worst = 0
    for _ in range(trials):
        def lac():
            x = float(rng.integers(1, 6))
            out = []
            while x < 1e6:
                out.append(int(round(x)))
                x = max(x * (q0 + rng.random() * 0.5), out[-1] * q0 + 1)
            seq = sorted(set(out))
            # enforce ratio >= q0 exactly
            res = [seq[0]]
            for v in seq[1:]:
                if v >= q0 * res[-1]:
                    res.append(v)
            return res
        L1 = lac()
        L2 = [v for v in lac() if v not in L1]
        # optionally plant near-coincidences
        L2 = sorted(set(L2 + [v + int(rng.integers(-3, 4)) for v in L1[5::3] if v > 20]) - set(L1))
        res = [L2[0]]
        for v in L2[1:]:
            if v >= q0 * res[-1]:
                res.append(v)
        L2 = res
        assert R_of(L1) <= R0 and R_of(L2) <= R0
        close = {}
        for a in L1:
            for b in L2:
                if abs(a - b) < max(a, b) / K:
                    assert a not in close and ('b', b) not in close
                    close[a] = b
                    close[('b', b)] = a
        lab = {a: ('c', a) for a in L1}
        for b in L2:
            lab[b] = ('c', close[('b', b)]) if ('b', b) in close else ('s', b)
        Lam = L1 + L2
        cnt = {}
        for a in Lam:
            for b in Lam:
                if a != b and lab[a] != lab[b]:
                    cnt[a - b] = cnt.get(a - b, 0) + 1
        worst = max(worst, max(cnt.values()))
        assert max(cnt.values()) <= Rp
    return worst, Rp


def chi_hat_arcs(arcs, r):
    """arcs: list of (a, b) with 0 <= a < b <= 1 (disjoint). r: integer array."""
    r = np.asarray(r, dtype=float)
    out = np.zeros(r.shape, dtype=complex)
    nz = r != 0
    for a, b in arcs:
        out[~nz] += b - a
        out[nz] += (np.exp(-2j * np.pi * r[nz] * a) - np.exp(-2j * np.pi * r[nz] * b)) / (2j * np.pi * r[nz])
    return out


def random_arcs(k, m):
    """Random union of k disjoint arcs of total measure m in [0,1]."""
    lengths = rng.dirichlet(np.ones(k)) * m
    gaps = rng.dirichlet(np.ones(k)) * (1 - m)
    x = rng.random()
    arcs = []
    for l, g in zip(lengths, gaps):
        arcs.append((x, x + l))
        x += l + g
    # wrap to [0,1)
    out = []
    for a, b in arcs:
        a0 = a % 1.0
        b0 = a0 + (b - a)
        if b0 <= 1:
            out.append((a0, b0))
        else:
            out.append((a0, 1.0))
            out.append((0.0, b0 - 1))
    return out


def gram(Lam, arcs):
    Lam = np.asarray(Lam)
    diff = Lam[None, :] - Lam[:, None]  # entry (row lam', col lam) = lam - lam'?  use chi_hat(lam' - lam)
    return chi_hat_arcs(arcs, -diff)  # <T e_lam, e_lam'> = chi_hat(lam' - lam)


def c_J(m, J):
    return (m / 2) * (m / 28) ** (2 * (J - 1))


def check_turan(trials=200):
    worst = np.inf
    for _ in range(trials):
        J = int(rng.integers(2, 5))
        k = int(rng.integers(1, 6))
        m = float(rng.uniform(0.05, 0.9))
        freqs = sorted(rng.choice(np.arange(-40, 41), size=J, replace=False).tolist())
        arcs = random_arcs(k, m)
        G = gram(freqs, arcs)
        lam_min = np.linalg.eigvalsh((G + G.conj().T) / 2)[0]
        worst = min(worst, lam_min / c_J(m, J))
        assert lam_min >= c_J(m, J) * (1 - 1e-9)
    return worst


def check_lemmaC(R=1, trials=25):
    """Lemma C: on L^2_{Lambda^0}, <T_E g,g> >= (mu - s - 2 sqrt(1+R) ||chi - sigma_L chi||_2) ||g||^2."""
    worst_margin = np.inf
    for _ in range(trials):
        L1 = [2 ** j for j in range(3, 40)]
        L2 = []
        for j in range(3, 40):
            if rng.random() < 0.7:
                L2.append(2 ** j + int(rng.integers(-6, 7)) or 2 ** j + 7)
        L2 = sorted(set(L2) - set(L1))
        # make sure L2 is Sidon-like (R<=1): differences of distinct 2^j+d are distinct for j>=3 and |d|<=7 mostly
        if R_of(L2) > R or R_of(L1) > R:
            continue
        k = int(rng.integers(1, 5))
        m = float(rng.uniform(0.1, 0.8))
        arcs = random_arcs(k, m)
        Lsc = 8
        B = set()
        for A in (L1, L2):
            for a in A:
                if any(0 < abs(a - b) <= 2 * Lsc for b in A):
                    B.add(a)
        Lam0 = sorted((set(L1) | set(L2)) - B)
        G = gram(Lam0, arcs)
        lam_min = np.linalg.eigvalsh((G + G.conj().T) / 2)[0]
        rr = np.arange(1, 20001)
        ch = chi_hat_arcs(arcs, rr)
        s = np.max(np.abs(ch))
        mult = np.minimum(1, rr / (Lsc + 1))
        err = math.sqrt(2 * np.sum(np.abs(ch) ** 2 * mult ** 2))  # +-r symmetric; tail beyond 20000 negligible-ish
        bound = m - s - 2 * math.sqrt(1 + R) * err
        worst_margin = min(worst_margin, lam_min - bound)
        assert lam_min >= bound - 1e-9
        assert m - s >= c_J(m, 2) - 1e-12
    return worst_margin


def check_psi_lower_bound(trials=300):
    worst = np.inf
    for _ in range(trials):
        k = int(rng.integers(1, 8))
        m = float(rng.uniform(0.05, 0.95))
        arcs = random_arcs(k, m)
        s0 = m / (2 * k)
        rr = np.arange(1, 200001)
        ch2 = np.abs(chi_hat_arcs(arcs, rr)) ** 2
        x = 2 * np.pi * rr * s0
        avg = 2 * np.sum(ch2 * (1 - np.sin(x) / x))
        lower = (1 / 12) * min(4 * np.pi ** 2 * s0 ** 2, 1) * m * (1 - m)
        worst = min(worst, avg / lower)
        assert avg >= lower * (1 - 1e-6)
    return worst


def check_bathtub_arcs(trials=200):
    worst = 0
    xs = np.linspace(0, 1, 20001, endpoint=False)
    for _ in range(trials):
        N = int(rng.integers(1, 8))
        a = int(rng.integers(-20, 20))
        coeffs = rng.normal(size=N + 1) + 1j * rng.normal(size=N + 1)
        f = sum(c * np.exp(2j * np.pi * (a + j) * xs) for j, c in enumerate(coeffs))
        u = np.abs(f) ** 2
        m = float(rng.uniform(0.05, 0.95))
        c = np.quantile(u, m)
        ind = u <= c
        # count arcs on the circle (number of 0->1 transitions cyclically)
        trans = np.sum(ind & ~np.roll(ind, 1))
        worst = max(worst, trans / N)
        assert trans <= N, (trans, N)
    return worst


def check_B5(trials=10):
    """High-frequency compressions of T_E: eigenvalues should lie in [mu - s - eps, mu + s + eps] (eps -> 0 with height)."""
    out = []
    for _ in range(trials):
        k = int(rng.integers(1, 30))
        m = float(rng.uniform(0.1, 0.8))
        arcs = random_arcs(k, m)
        L1 = [3 ** j for j in range(20, 34)]
        L2 = sorted(set(3 ** j + int(rng.integers(1, 6)) for j in range(20, 34)) | set(2 * 3 ** j + 1 for j in range(20, 34)))
        Lam = sorted(set(L1) | set(L2))
        G = gram(Lam, arcs)
        ev = np.linalg.eigvalsh((G + G.conj().T) / 2)
        rr = np.arange(1, 100001)
        s = np.max(np.abs(chi_hat_arcs(arcs, rr)))
        out.append((ev[0] - (m - s), (m + s) - ev[-1]))
        assert ev[0] >= m - s - 1e-3 and ev[-1] <= m + s + 1e-3
    return min(o[0] for o in out), min(o[1] for o in out)


if __name__ == "__main__":
    print("B5 high-frequency eigenvalue margins (low, high):", check_B5())
    print("B1 gluing: max R of glued sets (R=2):", check_B1_gluing())
    print("B2 cross-cluster N'(r)/(J^2 R) max:", check_B2_clusters())
    print("B3 cross-cluster N'(r) max vs bound R'(q0):", check_B3_clusters())
    print("Turan c_J: min over trials of lambda_min / c_J:", check_turan())
    print("Lemma C: min margin (lambda_min - bound):", check_lemmaC())
    print("psi average / lower bound, min:", check_psi_lower_bound())
    print("B6(b) sublevel arcs / N, max:", check_bathtub_arcs())
