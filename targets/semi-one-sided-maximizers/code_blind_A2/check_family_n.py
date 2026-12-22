# Curated by Paata Ivanisvili
# Section 11: K = {2,...,n}, two equal atoms exp(+-i psi), cos psi = k M^(-1/2), h_{n-1}(2k) = y M^(-1/2) near a positive zero of h_{n-1},
# exp(aw - 2w^2) = sum h_j(a) w^j. Quotient (|v|^2-||v||^2)/(Psi_{n-1}-||v||^2), which should grow like M^{n/(2(n-1)) - 1/2}.
import mpmath as mp
mp.mp.dps = 80
def h(j, a):
    c = [mp.mpf(1), a]
    for i in range(2, j + 1): c.append((a * c[i - 1] - 4 * c[i - 2]) / i)
    return c[j]
def run(n, root, M):
    M = mp.mpf(M); a0 = mp.findroot(lambda a: h(n - 1, a), root); p = h(n - 2, a0); y = -mp.sign(p) * abs(p) * mp.mpf("0.8")
    a = mp.findroot(lambda a: h(n - 1, a) - y / mp.sqrt(M), a0); kap = a / 2 / mp.sqrt(M); psi = mp.acos(kap)
    cs = [mp.cos(q * psi) for q in range(n + 1)]; m2 = [2 * M * c for c in cs]
    f = [mp.mpf(1)]
    for j in range(1, n + 1): f.append(sum(q * m2[q] * f[j - q] for q in range(1, j + 1)) / j)
    eta = -sum(f[j - 1] * f[j] for j in range(1, n + 1)) / sum(f[j - 1] ** 2 for j in range(1, n + 1))
    v = [mp.mpf(1)] + [f[j] + eta * f[j - 1] for j in range(1, n + 1)]
    s = sum(w * w for w in v); val = sum(v[i] * v[j] * cs[abs(i - j)] for i in range(n + 1) for j in range(n + 1))
    def E(t):
        e = [mp.mpf(1)]
        for i in range(1, n): e.append(2 * t * sum(l * e[i - l] for l in range(1, i + 1)) / i)
        return e
    lo, hi = mp.mpf(0), M * 4
    for _ in range(260):
        t = (lo + hi) / 2
        if sum(e * e for e in E(t)) > s: hi = t
        else: lo = t
    Ps = sum(E(hi)) ** 2; k0 = a0 / 2; S = p * p + y * y; ff = h(n, a0)
    lead = -ff ** 2 * p ** 3 * y * k0 / S ** 2 * M ** (n - mp.mpf(1) / 2)
    return val / Ps, (val - s) / (Ps - s), (val - s) / lead
for n, root in ((3, 2), (4, 3.46), (5, 1.48), (5, 4.67), (6, 2.7)):
    for M in (10 ** 3, 10 ** 5, 10 ** 8, 10 ** 12):
        r = run(n, root, M); print(f"n={n} zero near {root}: M={M:.0e}  |v|^2/Psi = {mp.nstr(r[0], 9)}, quotient of the differences = {mp.nstr(r[1], 6)}, (|v|^2-||v||^2)/(leading term) = {mp.nstr(r[2], 6)}")
