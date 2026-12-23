# Curated by Paata Ivanisvili
# Elementary checks of the constants in Sections 4, 6, 8 of main.tex (one core, a few seconds).
import math, random

random.seed(1)
bad = []

# --- Lemma 4.3: (4.3) and the final bounds, for many n, m, t ---------------------------------
def floor_root(n, m):
    """floor((n/4)^(1/m)) computed exactly."""
    v = int(round((n / 4) ** (1.0 / m)))
    while 4 * v ** m > n:
        v -= 1
    while 4 * (v + 1) ** m <= n:
        v += 1
    return v

for m in range(2, 9):
    for n in list(range(4, 3000)) + [random.randrange(3000, 10 ** 9) for _ in range(2000)]:
        d1 = floor_root(n, m)                      # d+1
        if d1 < 1 or 0.25 * n ** (1 / m) > d1 * (1 + 1e-12) or 4 * d1 ** m > n:
            bad.append(("4.3", m, n))
        for t in (0, 1, 2, 5, 17):
            L = math.log(16) + t * math.log(2)     # log(r0/rho), case (B)
            G = d1 * L - math.log(4)
            if G < (1 + t) * n ** (1 / m) / 16 - 1e-12:
                bad.append(("4.3B", m, n, t))
    for n in (2, 3):
        for t in range(0, 60):
            L = math.log(16) + t * math.log(2)
            if 2 * L - math.log(4) < (1 + t) * n ** (1 / m) / 16:
                bad.append(("4.3B small n", m, n, t))

# case (A): worst K for given n,t is K = n e^{t/2}; r is maximal, K^{1/m} = A1 r^2
for m in range(2, 9):
    for kap in (1e-6, 1e-3, 0.1, 0.5, 1, 2, 5, 20):
        A3 = 2 ** 19 * math.exp(1 + kap) * (1 + kap)
        A1 = 9 * math.e * A3
        for n in [2, 3, 4, 5, 7, 16, 100, 1000, 10 ** 5, 10 ** 8]:
            for t in range(0, 40):
                K = max(n, n * math.exp(t / 2)) if t else n
                r2 = K ** (1 / m) / A1
                rho2 = 9 * r2 * 4.0 ** (-t)
                lam = math.log(n ** (1 / m) / (A3 * rho2))
                if lam < 1 + t * (math.log(4) - 1 / (2 * m)) - 1e-9 or lam < 1 + t - 1e-9:
                    bad.append(("lam", m, kap, n, t))
                if n >= 4:
                    d1 = floor_root(n, m)
                    s2 = d1 / (2 * kap)
                    if rho2 > s2 / 4 * (1 + 1e-12):
                        bad.append(("rho<=s/2", m, kap, n, t))
                    G = -math.log(4) - d1 / 2 + d1 * 0.5 * math.log(s2 / rho2)
                else:
                    G = -math.log(4 * math.exp(kap) * rho2)
                if G < n ** (1 / m) * lam / 8 - 1e-9 or G < (1 + t) * n ** (1 / m) / 16:
                    bad.append(("4.3A", m, kap, n, t))

# --- Proposition 6.2, Step 1: exponents  -1/2 + 3/16 <= -1/4; -Y/8 = -(a0/16) k K^{1/m} --------
assert -0.5 + 3 / 16 <= -0.25
# --- Section 8.4: probabilities and the budget ------------------------------------------------
for _ in range(10000):
    nu, eta = random.uniform(1e-3, 5), random.uniform(1e-4, 5)
    q1 = eta / (4 * (nu + 2 * eta))
    if abs((nu + eta) / (nu + 2 * eta) - (1 - 4 * q1)) > 1e-12 or 2 * q1 > 1:
        bad.append(("q1", nu, eta))
# tiles that use one lattice cube, s >= 6
for s in range(6, 40):
    for u in range(-3 * s, 3 * s):
        cnt = sum(1 for j in range(-6, 7) if s * j - 2 <= u <= s * j + s + 1)
        if cnt > 2:
            bad.append(("2^m", s, u))
# --- Section 9: sign pattern -------------------------------------------------------------------
for m in range(2, 50):
    if (m - 1) - (m - 0.5) * (1 - 1 / (8 * m)) > -3 / 8 + 1e-15:
        bad.append(("sec9", m))
# --- Lemma 4.1, Step 4: constants exist ---------------------------------------------------------
for m in range(2, 50):
    th = (m - 1) / (2 * m); ps = 1 / (1 - th)
    assert abs(ps - 2 * m / (m + 1)) < 1e-12 and abs(1 + ps * th - ps) < 1e-12 and ps > 1
    A = 1.0
    while max(1 + 2 * A ** th, A ** th * (2 ** (ps * th) + 1)) > A:
        A *= 2
print("violations:", len(bad), bad[:10])
