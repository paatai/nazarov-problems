"""Laplace mixture for kappa = -1/m:  V^{-(m+1)} = (1/Gamma(m+1)) int_0^inf s^m e^{-sV} ds,
so mu = int rho_s W(ds) with rho_s = e^{-sV}/Z(s) log-concave (V convex) and W(ds) = s^m Z(s) ds / (Gamma(m+1) int V^{-(m+1)}).
Value  val = int rho_s([b,hi))^delta W(ds)  versus the target phi_kappa(mu([b,hi))).
V = max_k (c_k + s_k x) piecewise linear on (lo, hi); all integrals of e^{-sV} in closed form (mpmath)."""
import sys
import mpmath as mp

mp.mp.dps = 30


def pieces(pairs, lo, hi):
    """linear pieces (u, v, c, k) of V = max_k(c_k + k_k x) on [lo, hi]"""
    bps = {mp.mpf(lo), mp.mpf(hi)}
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            (ci, ki), (cj, kj) = pairs[i], pairs[j]
            if ki != kj:
                z = mp.mpf(cj - ci) / (ki - kj)
                if lo < z < hi:
                    bps.add(z)
    bps = sorted(bps)
    out = []
    for u, v in zip(bps[:-1], bps[1:]):
        mid = (u + v) / 2
        c, k = max(pairs, key=lambda ck: ck[0] + ck[1] * mid)
        out.append((u, v, mp.mpf(c), mp.mpf(k)))
    return out


def int_exp(s, u, v, c, k):
    """int_u^v e^{-s(c + k x)} dx"""
    if k == 0:
        return mp.e ** (-s * c) * (v - u)
    a = -s * k
    # e^{-sc} (e^{a v} - e^{a u}) / a, stable
    if a > 0:
        return mp.e ** (-s * c + a * v) * (-mp.expm1(a * (u - v))) / a
    return mp.e ** (-s * c + a * u) * mp.expm1(a * (v - u)) / a


def int_pow(u, v, c, k, m):
    """int_u^v (c + k x)^{-(m+1)} dx"""
    if k == 0:
        return (v - u) * c ** (-(m + 1))
    return ((c + k * u) ** (-m) - (c + k * v) ** (-m)) / (k * m)


def split(pcs, b):
    left, right = [], []
    for (u, v, c, k) in pcs:
        if v <= b:
            left.append((u, v, c, k))
        elif u >= b:
            right.append((u, v, c, k))
        else:
            left.append((u, b, c, k))
            right.append((b, v, c, k))
    return left, right


def run(pairs, lo, hi, m, b, delta):
    m = mp.mpf(m)
    pcs = pieces(pairs, lo, hi)
    left, right = split(pcs, mp.mpf(b))
    Zp = sum(int_pow(u, v, c, k, m) for (u, v, c, k) in pcs)
    G = sum(int_pow(u, v, c, k, m) for (u, v, c, k) in right) / Zp
    kappa = -1 / m
    target = (delta * G ** kappa + 1 - delta) ** (1 / kappa)

    def integrand(s, power):
        Zl = sum(int_exp(s, *q) for q in left)
        Zr = sum(int_exp(s, *q) for q in right)
        Z = Zl + Zr
        w = s ** m * Z / (mp.gamma(m + 1) * Zp)
        g = Zr / Z
        return w * g ** power

    # W has total mass 1; check, then val
    cuts = [mp.mpf(0)] + [mp.mpf(10) ** e for e in range(-8, 6)] + [mp.inf]
    mass = mp.quad(lambda s: integrand(s, 0), cuts)
    Gchk = mp.quad(lambda s: integrand(s, 1), cuts)
    val = mp.quad(lambda s: integrand(s, delta), cuts)
    return dict(G=G, Gchk=Gchk, mass=mass, target=target, val=val, Gdelta=G ** delta)


CASES = {
    "CE1(R=5)": ([(1, 0), (1, -1)], -1000, 5, 1, 0.0),
    "CE2": ([(1, -1), (1, 0.01)], -1000, 10, 1, 0.01),
    "abs": ([(1, -1), (1, 1)], -300, 300, 1, None),
    "P1": ([(-1.5, -3), (1, -0.5), (1, 0.3), (-2.4, 2)], -1000, 1000, 1, 1.0),
    "P2": ([(-0.8, -1), (1, -0.1), (1, 0.5), (-6.5, 3)], -1000, 1000, 2, 2.0),
    "P3": ([(1, -5), (1, 0.1)], -1000, 1000, 1, 5.0),
}

if __name__ == "__main__":
    rows = []
    for name, (pairs, lo, hi, m, b) in CASES.items():
        for delta in (0.5, 0.1, 0.01):
            bs = [0.5, 1.0, 3.0] if b is None else [b]
            for bb in bs:
                r = run(pairs, lo, hi, m, bb, delta)
                print(f"{name:10s} m={m} b={bb} delta={delta}: G={mp.nstr(r['G'], 8)} (chk {mp.nstr(r['Gchk'], 8)}, "
                      f"mass {mp.nstr(r['mass'], 8)}) target={mp.nstr(r['target'], 10)} val={mp.nstr(r['val'], 10)} "
                      f"val-target={mp.nstr(r['val'] - r['target'], 4)}", flush=True)
    for (m, eps, b, delta) in [(1, 0.3, 1, 0.5), (1, 3, 1, 0.5), (1, 10, 1, 0.5), (1, 30, 1, 0.5), (1, 100, 1, 0.5),
                               (1, 1000, 1, 0.5), (1, 3, 0.3, 0.1), (1, 100, 0.3, 0.1), (1, 30, 3, 0.02),
                               (1, 100, 1, 0.01), (2, 30, 0.3, 0.01)]:
        pairs = [(1, -eps), (1, 1.0 / m)]
        r = run(pairs, -1000, 1000, m, b, delta)
        print(f"vee m={m} eps={eps} b={b} delta={delta}: target={mp.nstr(r['target'], 10)} val={mp.nstr(r['val'], 10)} "
              f"val-target={mp.nstr(r['val'] - r['target'], 4)} (mass {mp.nstr(r['mass'], 8)})", flush=True)
