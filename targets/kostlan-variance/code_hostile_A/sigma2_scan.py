"""Hostile audit A, check (b): high-precision scan of the two-point conditional covariance S(rho) for Kostlan.

S is built directly from the ambient covariance formulas (C0)-(C2) (not from the block formulas of Lemma 6.1) at 40 digits,
with p = sqrt(n) e0, q = sqrt(n)(cos th e0 + sin th e1), and the geodesic frames. For each n and each rho on a grid it records
  - sigma_2(S)/rho^2 on (0, rho_*]           (Lemma 6.2 claims >= 1/6),
  - sigma_2(S) on [rho_*, pi sqrt(n)/2]       (Lemma 6.3 claims >= c_* ~ 1.415e-3),
  - (S_2)_22/rho^2 and tau/rho^2 on (0, rho_*] (intermediate claims >= 1/3 and >= 14/25),
  - the antipodal symmetry rho -> pi sqrt(n) - rho of the spectrum (Lemma 6.1(c)),
  - det S > 0 on (0, pi sqrt(n)) (Z_n empty; audit section 2.3), normalized by min(1, rho)^(2m+6).
Also the Bargmann-Fock limit kernel exp(-rho^2/2).
Run: nice -n 10 python3 sigma2_scan.py > sigma2_scan_output.txt
"""
import math
import mpmath as mp

mp.mp.dps = 40
RHO_STAR = mp.sqrt(mp.mpf(2) / 7)
XS = mp.mpf(16) / (21 * mp.pi ** 2)
C_STAR = (1 - (1 + XS) * mp.e ** (-XS)) / 2


def S_ambient(n, m, rho):
    n = mp.mpf(n)
    th = rho / mp.sqrt(n)
    d = m + 1
    e = [[mp.mpf(1) if i == j else mp.mpf(0) for j in range(d)] for i in range(d)]
    p = [mp.sqrt(n) * x for x in e[0]]
    q = [mp.sqrt(n) * (mp.cos(th) * e[0][i] + mp.sin(th) * e[1][i]) for i in range(d)]
    fp = [e[i] for i in range(1, d)]
    fq = [[-mp.sin(th) * e[0][i] + mp.cos(th) * e[1][i] for i in range(d)]] + [e[i] for i in range(2, d)]
    dot = lambda a, b: mp.fsum(a[i] * b[i] for i in range(d))

    def cov(x, fx, y, fy):
        r = dot(x, y) / n
        M = mp.matrix(d, d)
        M[0, 0] = r ** n
        for j, w in enumerate(fy):
            M[0, j + 1] = r ** (n - 1) * dot(x, w)
        for i, u in enumerate(fx):
            M[i + 1, 0] = r ** (n - 1) * dot(u, y)
            for j, w in enumerate(fy):
                M[i + 1, j + 1] = (n - 1) / n * r ** (n - 2) * dot(u, y) * dot(x, w) + r ** (n - 1) * dot(u, w)
        return M

    A = cov(p, fp, p, fp)
    Aq = cov(q, fq, q, fq)
    B = cov(p, fp, q, fq)
    S = Aq - B.T * mp.inverse(A) * B
    return A, S


def S_bf(m, rho):
    k = mp.e ** (-rho ** 2 / 2)
    k1 = -rho * k
    k2 = (rho ** 2 - 1) * k
    S = mp.zeros(m + 1, m + 1)
    S[0, 0] = 1 - k * k - k1 * k1
    S[0, 1] = S[1, 0] = -k1 * (k + k2)
    S[1, 1] = 1 - k1 * k1 - k2 * k2
    for j in range(2, m + 1):
        S[j, j] = 1 - k * k
    return S


def spectrum(S):
    S = (S + S.T) / 2
    ev, _ = mp.eigsy(S)
    return sorted([ev[i] for i in range(ev.rows)])


def grid(n):
    half = mp.pi * mp.sqrt(n) / 2 if n != 'BF' else mp.mpf(60)
    g1 = [mp.mpf(10) ** (-3 + 3 * (i / 59.0)) * RHO_STAR for i in range(60)]
    top = min(mp.mpf(8), half)
    g2 = [RHO_STAR + (top - RHO_STAR) * i / 299 for i in range(300)]
    g3 = []
    if half > 8:
        g3 = [mp.mpf(8) * (half / 8) ** (mp.mpf(i) / 40) for i in range(1, 41)]
    return g1, g2 + g3, half


def scan(n, m):
    g1, g2, half = grid(n)
    res = dict(r_near=mp.inf, s22_near=mp.inf, tau_near=mp.inf, s_mid=mp.inf, rho_mid=None, sym=mp.mpf(0), detn=mp.inf, dev_A=mp.mpf(0))
    for rho in g1:
        if n == 'BF':
            S = S_bf(m, rho); A = mp.eye(m + 1)
        else:
            A, S = S_ambient(n, m, rho)
        ev = spectrum(S)
        res['r_near'] = min(res['r_near'], ev[1] / rho ** 2)
        res['s22_near'] = min(res['s22_near'], S[1, 1] / rho ** 2)
        res['tau_near'] = min(res['tau_near'], S[2, 2] / rho ** 2)
        res['detn'] = min(res['detn'], mp.det(S) / min(1, rho) ** (2 * m + 6))
        res['dev_A'] = max(res['dev_A'], mp.mnorm(A - mp.eye(m + 1), 1))
    for i, rho in enumerate(g2):
        if n == 'BF':
            S = S_bf(m, rho)
        else:
            A, S = S_ambient(n, m, rho)
        ev = spectrum(S)
        if ev[1] < res['s_mid']:
            res['s_mid'], res['rho_mid'] = ev[1], rho
        res['detn'] = min(res['detn'], mp.det(S) / min(1, rho) ** (2 * m + 6))
        if n != 'BF' and i % 7 == 0:
            _, S2 = S_ambient(n, m, mp.pi * mp.sqrt(n) - rho)
            ev2 = spectrum(S2)
            res['sym'] = max(res['sym'], max(abs(a - b) for a, b in zip(ev, ev2)))
            res['detn'] = min(res['detn'], mp.det(S2) / min(1, rho) ** (2 * m + 6))
    if n != 'BF':
        for rho in g1[::6]:
            _, S2 = S_ambient(n, m, mp.pi * mp.sqrt(n) - rho)
            res['detn'] = min(res['detn'], mp.det(S2) / min(1, rho) ** (2 * m + 6))
    return res


def main():
    ns = list(range(3, 31)) + [40, 50, 64, 100, 128, 256, 500, 1000, 4096, 10 ** 4, 10 ** 5, 10 ** 6, 'BF']
    print(f"rho_* = {mp.nstr(RHO_STAR, 8)}, c_* = {mp.nstr(C_STAR, 8)}; grid: 60 log-spaced points in [1e-3 rho_*, rho_*], 300 linear in [rho_*, min(8, pi sqrt(n)/2)],")
    print("40 geometric in [8, pi sqrt(n)/2]; mirrored points rho -> pi sqrt(n) - rho for symmetry and det checks.")
    print("columns: n | min sigma2/rho^2 on (0,rho*] (>=1/6?) | min (S2)_22/rho^2 (>=1/3?) | min tau/rho^2 (>=14/25?) | min sigma2 on [rho*, pi sqrt n/2] (>= c*?) at rho | max |spec(rho)-spec(pi sqrt n - rho)| | min det S/min(1,rho)^(2m+6) | max|A-I|")
    allok = True
    for m in (2, 3):
        print(f"--- m = {m}")
        for n in ns:
            r = scan(n, m)
            ok = r['r_near'] >= mp.mpf(1) / 6 and r['s_mid'] >= C_STAR and r['detn'] > 0 and r['s22_near'] >= mp.mpf(1) / 3 and r['tau_near'] >= mp.mpf(14) / 25
            allok &= bool(ok)
            print(f"n={str(n):>7} | {mp.nstr(r['r_near'], 6):>9} | {mp.nstr(r['s22_near'], 6):>9} | {mp.nstr(r['tau_near'], 6):>9} | {mp.nstr(r['s_mid'], 6):>9} at {mp.nstr(r['rho_mid'], 4):>6} |"
                  f" {mp.nstr(r['sym'], 3):>9} | {mp.nstr(r['detn'], 4):>10} | {mp.nstr(r['dev_A'], 3)} {'OK' if ok else 'FAIL'}")
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
