"""Self-similar half-line configurations with a general period cell (numerical evidence).

Atoms at a*lam^{-j}, weights w*lam^{-j kap}, j in Z, (a, w) in `cell`, 1/lam < a <= 1.
field_diff(x, y) = W(x) - W(y) = sum_i w_i [k(x - p_i) - k(y - p_i)]  (k(0) = 0), computed exactly up to
geometric tails summed in closed form via binomial series (near 0 and near infinity).

(1) independent check of the one-atom roots kappa*(lam) of selfsimilar.py: W equal at many atoms;
(2) two atoms per period: continuation of the solution family in the second position a, tracking kappa.
"""
import mpmath as mp
import sys

mp.mp.dps = 30
B = mp.mpf("0.5")


def kk(x):
    if x > 0:
        return x ** (-B)
    if x < 0:
        return -((-x) ** (-B))
    return mp.mpf(0)


def cn(n):
    return mp.rf(B, n) / mp.factorial(n)  # (1-u)^{-B} = sum cn u^n


def field_diff(x, y, lam, kap, cell, NT=60):
    x, y, lam, kap = mp.mpf(x), mp.mpf(y), mp.mpf(lam), mp.mpf(kap)
    lo, hi = min(x, y), max(x, y)
    J1 = int(mp.ceil(mp.log(4 / lo) / mp.log(lam))) + 1  # a lam^{-j} <= lam^{-J1} < lo/4
    M1 = int(mp.ceil(mp.log(4 * hi * lam) / mp.log(lam))) + 1  # a lam^{m} >= lam^{M1-1} > 4 hi
    tot = mp.mpf(0)
    for a, w in cell:
        a, w = mp.mpf(a), mp.mpf(w)
        for j in range(-M1 + 1, J1):
            p = a * lam ** (-j)
            tot += w * lam ** (-j * kap) * (kk(x - p) - kk(y - p))
        # near zero: j >= J1
        tot += w * mp.fsum(cn(n) * a ** n * (x ** (-B - n) - y ** (-B - n)) * lam ** (-J1 * (kap + n)) / (1 - lam ** (-(kap + n)))
                           for n in range(NT))
        # far: j = -m, m >= M1
        tot += w * mp.fsum(cn(n) * (y ** n - x ** n) * a ** (-B - n) * lam ** (M1 * (kap - B - n)) / (1 - lam ** (kap - B - n))
                           for n in range(1, NT))
    return tot


if __name__ == "__main__":
    if len(sys.argv) > 1:
        B = mp.mpf(sys.argv[1])
    print(f"beta = {B}")
    # (1) one-atom roots
    sys.path.insert(0, ".")
    from selfsimilar import delta0
    for lam in ["1.5", "2", "5"]:
        r = mp.findroot(lambda kp: delta0(lam, kp, B), 1 + B / 2 + 0.05)
        cell = [(1, 1)]
        diffs = [field_diff(mp.mpf(lam) ** (-j), 1, lam, r, cell) for j in (-3, -1, 1, 2, 5, 9)]
        ctrl = field_diff(mp.mpf(lam) ** (-2), 1, lam, r + mp.mpf("0.01"), cell)
        print(f"lam={lam}: kappa*={mp.nstr(r, 15)};  W(p_j)-W(p_0), j=-3,-1,1,2,5,9: {[mp.nstr(d, 3) for d in diffs]};"
              f"  control (kappa*+0.01, j=2): {mp.nstr(ctrl, 6)}")
    # (2) two atoms per period, lam fixed; parameters (w, kap) solved for each a
    for lam in [mp.mpf(4), mp.mpf(16)]:
        lam1 = mp.sqrt(lam)
        k1 = mp.findroot(lambda kp: delta0(lam1, kp, B), 1 + B / 2 + 0.05)
        guess = (lam1 ** (-k1), k1)  # equally spaced in log scale = one-atom config with lam^{1/2}
        print(f"lam={mp.nstr(lam,3)}: one-atom config with lam^(1/2) has kappa={mp.nstr(k1, 12)}")
        a_vals = [lam ** (-mp.mpf(t) / 20) for t in range(2, 19)]
        a_vals.sort(key=lambda a: abs(mp.log(a) + mp.log(lam) / 2))  # continue from the middle outwards
        sols = {}
        prev_lo, prev_hi = guess, guess
        for a in a_vals:
            side = 1 if a > lam ** (-mp.mpf(1) / 2) else -1
            g = prev_hi if side > 0 else prev_lo
            cell_f = lambda w, kp: [(1, 1), (a, w)]
            F = lambda w, kp: [field_diff(1, a, lam, kp, cell_f(w, kp)), field_diff(1, 1 / lam, lam, kp, cell_f(w, kp))]
            try:
                w_s, k_s = mp.findroot(F, g)
                sols[a] = (w_s, k_s)
                if side > 0:
                    prev_hi = (w_s, k_s)
                else:
                    prev_lo = (w_s, k_s)
            except Exception as e:  # noqa
                sols[a] = None
        for a in sorted(sols):
            s = sols[a]
            pos = -mp.log(a) / mp.log(lam)
            if s is None:
                print(f"   a = lam^-{mp.nstr(pos,3)}: no convergence")
            else:
                print(f"   a = lam^-{mp.nstr(pos,3)}: w = {mp.nstr(s[0], 8)}, kappa = {mp.nstr(s[1], 10)}   (1+beta/2 = {mp.nstr(1 + B/2, 4)})")
