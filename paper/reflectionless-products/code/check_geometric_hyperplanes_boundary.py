"""Paper numbering: Proposition 4.4 = Remark rem:L(a); B3 = Theorem K.

Hostile audit B: Proposition 4.4 probe. kappa = beta/2: field equal at all atoms (delta0 = 0), (H1) fails at 0,
B3 says not k-reflectionless. Direct pairing ell(g) from (local1) for g with g(0) != 0 and with g(0) = 0,
for increasing truncation N of the atoms accumulating at 0.
"""
import mpmath as mp
import check_geometric_hyperplanes_pairing as S

mp.mp.dps = 25


def pairing_general(lam, kap, b, N, gfun_factory):
    lam, kap, b = mp.mpf(lam), mp.mpf(kap), mp.mpf(b)
    jmin = -int(mp.floor(mp.log(3) / mp.log(lam))) - 1
    idx = [j for j in range(jmin, N + 1) if lam ** (-j) < 3]
    p = {j: lam ** (-j) for j in idx}
    w = {j: lam ** (-j * kap) for j in idx}
    g = gfun_factory(idx, p, w)
    near = mp.mpf(0)
    for a in range(len(idx)):
        i = idx[a]
        for c in range(a + 1, len(idx)):
            j = idx[c]
            near += w[i] * w[j] * (p[i] - p[j]) ** (-b) * (g[j] - g[i])
    m0 = 1
    while lam ** m0 < 3:
        m0 += 1
    far = mp.mpf(0)
    for n in range(1, 400):
        cn = mp.rf(b, n) / mp.factorial(n)
        Mn = mp.fsum(w[j] * g[j] * p[j] ** n for j in idx)
        r = lam ** (kap - b - n)
        term = cn * Mn * r ** m0 / (1 - r)
        far += term
        if n > 5 and abs(term) < mp.mpf(10) ** (-22):
            break
    mean = mp.fsum(w[j] * g[j] for j in idx)
    return near + far, mean


def g_nonzero_at_0(idx, p, w):
    S0 = mp.fsum(w[j] * S.bump(p[j]) for j in idx)
    S1 = mp.fsum(w[j] * S.bump(p[j]) * p[j] for j in idx)
    m = S1 / S0
    return {j: S.bump(p[j]) * (p[j] - m) for j in idx}


def g_zero_at_0(idx, p, w):
    S1 = mp.fsum(w[j] * S.bump(p[j]) * p[j] for j in idx)
    S2 = mp.fsum(w[j] * S.bump(p[j]) * p[j] ** 2 for j in idx)
    m = S2 / S1
    return {j: S.bump(p[j]) * p[j] * (p[j] - m) for j in idx}


if __name__ == "__main__":
    b = mp.mpf("0.5")
    for lam in ["2", "4"]:
        for name, fac in [("g(0) != 0", g_nonzero_at_0), ("g(0) = 0", g_zero_at_0)]:
            for N in [150, 250, 350]:
                ell, mean = pairing_general(lam, b / 2, b, N, fac)
                print(f"lam={lam}, kappa=beta/2, {name}, N={N}: ell(g) = {mp.nstr(ell, 12)}   (mean {mp.nstr(mean, 2)})")
