"""Audit 2: independent numerical check of Lemma 2.4.

K = finite union of disjoint closed intervals [a_i, b_i]; sigma(x) = |K cap (-inf, x]|; tau = generalized inverse;
nu = tau_* lambda_[0,k].  On [a_i, b_i] the measure nu is the arcsine law of [0,k] restricted to
[s_i, s_i + (b_i - a_i)] (s_i = sigma(a_i)) and shifted by a_i - s_i.  U^nu(z) is computed by tanh-sinh quadrature in
the angle variable t = k(1 - cos phi)/2, with a breakpoint where tau(t) = Re z (log singularity when z is real).
Claim checked: U^nu(z) >= log(k/4) for all z, with equality on K iff K is an interval (up to null sets).
"""
import random
import mpmath as mp

mp.mp.dps = 30


def make_K(intervals):
    intervals = sorted(intervals)
    s, out = mp.mpf(0), []
    for a, b in intervals:
        out.append((mp.mpf(a), mp.mpf(b), s))
        s += mp.mpf(b) - mp.mpf(a)
    return out, s


def U_nu(z, K, k):
    x = mp.re(z)
    total = mp.mpf(0)
    for a, b, s in K:
        t0, t1 = s, s + (b - a)
        ph0 = mp.acos(1 - 2 * t0 / k)
        ph1 = mp.acos(1 - 2 * t1 / k)
        pts = [ph0, ph1]
        if a < x < b:
            tx = x - a + s
            pts = [ph0, mp.acos(1 - 2 * tx / k), ph1]
        # tanh-sinh nodes can coincide with the log singularity in 30-digit arithmetic; clamping the distance at
        # 1e-60 changes the integral by far less than the 1e-20 tolerance used below
        f = lambda ph: mp.log(max(abs(z - (a + k * (1 - mp.cos(ph)) / 2 - s)), mp.mpf(10) ** -60))
        total += mp.quad(f, pts) / mp.pi
    return total


def sample_points(K, rng):
    a0, b1 = K[0][0], K[-1][1]
    L = b1 - a0
    pts = []
    for a, b, s in K:
        for u in (1e-9, 0.13, 0.5, 0.87, 1 - 1e-9):
            pts.append(mp.mpf(a) + (b - a) * u)
    for (a, b, s), (a2, b2, s2) in zip(K, K[1:]):
        pts.append((b + a2) / 2)
    for _ in range(6):
        pts.append(a0 - L * rng.random() * 2)
        pts.append(b1 + L * rng.random() * 2)
    out = []
    for p in pts:
        out.append(mp.mpc(p, 0))
        out.append(mp.mpc(p, L * 10 ** (-rng.uniform(0, 3))))
    return out


def fat_cantor(stage):
    ivs = [(0.0, 1.0)]
    for n in range(1, stage + 1):
        new = []
        for a, b in ivs:
            mid, gap = (a + b) / 2, 4.0 ** (-n)
            new += [(a, mid - gap / 2), (mid + gap / 2, b)]
        ivs = new
    return ivs


def run():
    rng = random.Random(20261208)
    cases = []
    cases.append(("one interval [0.2,0.5]", [(0.2, 0.5)]))
    for nint in (2, 3, 10, 40):
        cuts = sorted(rng.random() for _ in range(2 * nint))
        cases.append((f"{nint} random intervals", [(cuts[2 * i], cuts[2 * i + 1]) for i in range(nint)]))
    cases.append(("two tiny far-apart intervals", [(0.0, 1e-4), (0.9, 0.9 + 1e-4)]))
    cases.append(("fat Cantor stage 5 (32 intervals)", fat_cantor(5)))
    print("Lemma 2.4: min over sample points of U^nu(z) - log(|K|/4)  (must be >= 0 up to quadrature error)")
    allok = True
    for name, ivs in cases:
        K, k = make_K(ivs)
        lo = mp.log(k / 4)
        diffs_on_K, diffs = [], []
        for z in sample_points(K, rng):
            d = U_nu(z, K, k) - lo
            diffs.append(d)
            if mp.im(z) == 0 and any(a <= mp.re(z) <= b for a, b, s in K):
                diffs_on_K.append(d)
        mn = min(diffs)
        allok &= mn > -1e-20
        print(f"  {name:36s} |K| = {mp.nstr(k, 6):>10s}  points {len(diffs):3d}  min = {mp.nstr(mn, 4):>10s}"
              f"   max on K = {mp.nstr(max(diffs_on_K), 4)}")
    # the pointwise inequality |x - tau(t)| >= |sigma(x) - t| used in the proof
    K, k = make_K(cases[4][1])
    def sigma(x):
        return sum(max(mp.mpf(0), min(x, b) - a) for a, b, s in K)
    def tau(t):
        for a, b, s in K:
            if t <= s + (b - a):
                return a + (t - s)
        return K[-1][1]
    worst = mp.inf
    for _ in range(20000):
        x = mp.mpf(rng.uniform(-0.5, 1.5)); t = k * rng.random()
        worst = min(worst, abs(x - tau(t)) - abs(sigma(x) - t))
    print(f"  pointwise |x - tau(t)| - |sigma(x) - t| over 20000 samples (40 intervals): min = {mp.nstr(worst, 4)}"
          " (>= 0 up to rounding)")
    print("all Lemma 2.4 checks passed:", allok and worst > -1e-25)


if __name__ == "__main__":
    run()
