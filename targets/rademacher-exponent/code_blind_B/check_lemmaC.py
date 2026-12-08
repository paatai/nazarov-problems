r"""Exact check (integer arithmetic on the discrete circle Z_N) of the combinatorial Lemma C of
blind_reconstruction_B.md.  Evidence only; Lemma C has a short complete proof in the .md file.

Discrete model: a section F is a subset of Z_N (N = 2^K cells).  For a shift t >= 1 (in cells) and n >= 1:
  A = {x : x + k t in F for k = 0..n},  exit(x) = x + kappa(x) t,  kappa(x) = first k in 1..n with x + k t not in F.
Partition Z_N into dyadic blocks J of length lam = 2^r >= n t.  J is white if 6 |J cap F| >= |J| (gamma = 1/6).
Inside each black block take the maximal dyadic sub-blocks I with 6 |I cap F| >= |I| (stopping intervals).
W1 = union of white blocks; W = W1 union stopping intervals.  Checked:
  (i)   |W1 \ F| >= |S| / n,  S = {x in F \ A : exit(x) in W1}
  (ii)  |(F \ A) \ S| <= |F cap B| + n t * N_wb   (N_wb = # white blocks whose cyclic successor is black)
  (iii) N_wb <= |F| / (gamma lam)
  (iv)  stopping intervals cover F cap B, have density in [1/6, 1/3), and their deficit is >= 2 |F cap B|
  (v)   |W \ F| >= (1/n) (|F \ A| - |F cap B| - n t N_wb) + 2 |F cap B|      (the general inequality)
  (vi)  if lam >= 48 n t:  |W \ F| >= (1/n) (|F \ A| - |F| / 8)
  (vii) at the first t with |A_t| <= |F|/2 and lam the least power of 2 >= 48 n t: |W \ F| >= 3 |F| / (8 n)
"""
import numpy as np

rng = np.random.default_rng(20261208)
K = 15
N = 1 << K


def gen_intervals():
    F = np.zeros(N, dtype=bool)
    for _ in range(rng.integers(1, 60)):
        L = int(np.exp(rng.uniform(0, np.log(N / 4))))
        a = rng.integers(0, N)
        idx = (a + np.arange(L)) % N
        F[idx] = True
    return F


def gen_cantor():
    F = np.ones(N, dtype=bool)
    if rng.random() < 0.5:
        L = rng.integers(N // 64, N // 2)
        F[:] = False
        F[:L] = True
    levels = rng.integers(1, 6)
    for _ in range(levels):
        p = 1 << rng.integers(3, K - 1)
        eta = rng.uniform(0.02, 0.5)
        h = max(1, int(eta * p))
        ph = rng.integers(0, p)
        x = (np.arange(N) - ph) % p
        F &= x >= h
    return F


def gen_dust():
    F = np.zeros(N, dtype=bool)
    L = rng.integers(N // 200, N // 4)
    a = rng.integers(0, N)
    F[(a + np.arange(L)) % N] = True
    p = 10 ** rng.uniform(-4, -1)
    F |= rng.random(N) < p
    return F


def gen_bernoulli():
    p = 10 ** rng.uniform(-3, -0.05)
    return rng.random(N) < p


def gen_multiscale():
    # random recursive: each dyadic block is kept, removed, or split
    F = np.zeros(N, dtype=bool)
    stack = [(0, N)]
    pk, pr = rng.uniform(0.05, 0.4), rng.uniform(0.05, 0.4)
    while stack:
        a, L = stack.pop()
        u = rng.random()
        if L == 1 or u < pk:
            F[a:a + L] = True
        elif u < pk + pr:
            pass
        else:
            stack.append((a, L // 2))
            stack.append((a + L // 2, L // 2))
    return F


CANTOR_N = [8]


def gen_cantor_eta_n():
    # holes of relative size eta = c / n at several levels (the Cantor-type sets of the paper's heuristic)
    n = CANTOR_N[0]
    F = np.ones(N, dtype=bool)
    for _ in range(rng.integers(1, 5)):
        p = 1 << rng.integers(4, K - 2)
        eta = rng.uniform(1.0, 6.0) / n
        h = max(1, int(round(eta * p)))
        ph = rng.integers(0, p)
        F &= ((np.arange(N) - ph) % p) >= h
    return F


GENS = [gen_intervals, gen_cantor, gen_dust, gen_bernoulli, gen_multiscale, gen_cantor_eta_n]


def A_and_exit(F, t, n):
    """Return boolean A and integer array kappa (0 for x in A or x not in F)."""
    alive = F.copy()
    kappa = np.zeros(N, dtype=np.int64)
    for k in range(1, n + 1):
        ok = np.roll(F, -k * t)  # ok[x] = F[x + k t]
        newly = alive & ~ok
        kappa[newly] = k
        alive &= ok
    return alive, kappa


def stopping_intervals(Fc, a, L, out):
    """Fc = prefix sums of F; maximal dyadic sub-blocks of [a, a+L) with 6*count >= length (block itself black)."""
    half = L // 2
    for b in (a, a + half):
        c = Fc[b + half] - Fc[b]
        if 6 * c >= half:
            out.append((b, half))
        elif half > 1 and c > 0:
            stopping_intervals(Fc, b, half, out)


def analyse(F, t, n, lam):
    mF = int(F.sum())
    A, kappa = A_and_exit(F, t, n)
    FA = F & ~A
    Fc = np.concatenate([[0], np.cumsum(F.astype(np.int64))])
    nb = N // lam
    counts = Fc[lam::lam] - Fc[0:N:lam]
    white = 6 * counts >= lam
    W1 = np.repeat(white, lam)
    B = ~W1
    xs = np.nonzero(FA)[0]
    ex = (xs + kappa[xs] * t) % N
    assert not F[ex].any()
    S = W1[ex]
    mS = int(S.sum())
    gainW1 = int((W1 & ~F).sum())
    N_wb = int((white & ~np.roll(white, -1)).sum())
    mFB = int((F & B).sum())
    ok = {}
    ok['i'] = n * gainW1 >= mS
    ok['ii'] = (len(xs) - mS) <= mFB + n * t * N_wb
    ok['iii'] = 6 * mF >= N_wb * lam
    stops = []
    for j in np.nonzero(~white)[0]:
        if counts[j] > 0:
            stopping_intervals(Fc, j * lam, lam, stops)
    cover = np.zeros(N, dtype=bool)
    deficit = 0
    dens_ok = True
    for (b, L) in stops:
        c = Fc[b + L] - Fc[b]
        dens_ok &= (6 * c >= L) and (3 * c < L)
        assert not cover[b:b + L].any()
        cover[b:b + L] = True
        deficit += L - c
    ok['iv'] = dens_ok and (not (F & B & ~cover).any()) and deficit >= 2 * mFB
    gain = gainW1 + deficit
    ok['v'] = n * gain >= (len(xs) - mFB - n * t * N_wb) + 2 * n * mFB
    if lam >= 48 * n * t:
        ok['vi'] = 8 * n * gain >= 8 * len(xs) - mF
    return ok, gain, mF, len(xs)


def first_failure_t(F, n):
    mF = F.sum()
    for t in range(1, N // (48 * n) + 1):
        A, _ = A_and_exit(F, t, n)
        if 2 * A.sum() <= mF:
            return t
    return None


def main():
    tally = {}
    worst_vii = {}
    trials = 0
    for trial in range(3000):
        gi = trial % len(GENS)
        n = int(rng.integers(2, 33))
        CANTOR_N[0] = n
        F = GENS[gi]()
        if F.sum() == 0 or F.all():
            continue
        tmax = N // (n)
        if trial % 3 == 1:
            t = int(rng.integers(1, max(2, N // (48 * n))))
            lam = 1 << int(np.ceil(np.log2(48 * n * t)))
            if lam > N:
                continue
        else:
            t = int(rng.integers(1, max(2, tmax // 2)))
            lam_min = 1 << int(np.ceil(np.log2(n * t)))
            r = int(rng.integers(int(np.log2(lam_min)), K + 1))
            lam = 1 << r
        ok, gain, mF, mFA = analyse(F, t, n, lam)
        trials += 1
        for k, v in ok.items():
            tally.setdefault(k, [0, 0])
            tally[k][0] += int(v)
            tally[k][1] += 1
        if trial % 3 == 0 or gi == 5:
            ts = first_failure_t(F, n)
            if ts is not None:
                lam2 = 1 << int(np.ceil(np.log2(48 * n * ts)))
                if lam2 <= N:
                    ok2, gain2, mF2, _ = analyse(F, ts, n, lam2)
                    ratio = gain2 * 8 * n / (3 * mF2)
                    name = GENS[gi].__name__
                    worst_vii[name] = min(worst_vii.get(name, np.inf), ratio)
                    tally.setdefault('vii', [0, 0])
                    tally['vii'][0] += int(ratio >= 1)
                    tally['vii'][1] += 1
    lines = [f"N = 2^{K}, trials = {trials}"]
    for k in sorted(tally):
        lines.append(f"check ({k}): passed {tally[k][0]} / {tally[k][1]}")
    for name in sorted(worst_vii):
        lines.append(f"(vii) {name}: worst ratio gain / (3|F|/(8n)) at the AP-failure step = {worst_vii[name]:.3f}")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
