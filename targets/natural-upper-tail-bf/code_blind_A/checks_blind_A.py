# Curated by Paata Ivanisvili
# Evidence only (never proof) for blind_reconstruction_A.md.
# (A) Determinant bound (Lemma 3.2): for the Bargmann-Fock field on R^2 and clustered configurations with
#     prescribed exponents j_i, compare -1/2 log det Cov(F, grad F)(y_i) with sum_i j_i/8 and with the energy.
# (B) Energy bound (Lemma 4.2 (II)): the closed-form majorant stays bounded for k>=3 and grows like a logarithm for k=2.
import math, random
import mpmath as mp

mp.mp.dps = 80
random.seed(7)


def cov_matrix(pts):
    n = len(pts)
    A = mp.matrix(3 * n, 3 * n)
    for i, (x1, x2) in enumerate(pts):
        for k, (y1, y2) in enumerate(pts):
            u = (mp.mpf(x1) - mp.mpf(y1), mp.mpf(x2) - mp.mpf(y2))
            e = mp.e ** (-(u[0] ** 2 + u[1] ** 2) / 2)
            A[3 * i, 3 * k] = e
            for q in range(2):
                A[3 * i, 3 * k + 1 + q] = u[q] * e      # Cov(F(x), d_q F(y))
                A[3 * i + 1 + q, 3 * k] = -u[q] * e     # Cov(d_q F(x), F(y))
                for p in range(2):
                    A[3 * i + 1 + p, 3 * k + 1 + q] = ((1 if p == q else 0) - u[p] * u[q]) * e
    return A


def half_neg_logdet(pts):
    L = mp.cholesky(cov_matrix(pts))
    return -sum(mp.log(L[i, i]) for i in range(L.rows))


def total_energy(pts, js, R0=6.0 * 5):
    # R = 60*a with a = 1/2 for Bargmann-Fock; energies as in Definition 3.1 (one plane, k = m = 2)
    E = 0.0
    for i, p in enumerate(pts):
        Ri = math.sqrt(R0 * js[i])
        for k, q in enumerate(pts):
            if k != i and js[k] <= 2 * js[i]:
                d = math.dist(p, q)
                if d <= Ri:
                    E += math.log(math.e * Ri / d)
    return E


def majorant(k, K, lam):
    s = 0.0
    l = 1.0
    while l <= 6 * lam:
        Y = (lam * l) ** (k / 2)
        s += (min(l ** k, K ** (1 - 1 / k) * l) + min(K, Y) * (1 + max(0.0, math.log(Y / K)))) / l
        l *= 2
    return K ** (2 / k - 1) * s / lam


if __name__ == "__main__":
    print("(A) n, scale, -1/2 log det, energy sum, ratio")
    worst = 0
    for n in (2, 3, 4, 6, 8):
        for scale in (1.0, 1e-1, 1e-3, 1e-6):
            for trial in range(3):
                centres = [(random.random(), random.random()) for _ in range(max(1, n // 3))]
                pts = []
                for i in range(n):
                    c = random.choice(centres)
                    pts.append((c[0] + scale * random.random(), c[1] + scale * random.random()))
                js = [10] * n
                h = float(half_neg_logdet(pts))
                E = total_energy(pts, js)
                worst = max(worst, h / E)
                if trial == 0:
                    print(n, scale, round(h, 2), round(E, 2), round(h / E, 3))
    print("largest ratio (-1/2 log det)/energy:", round(worst, 3), " (Lemma 3.2 needs it bounded)")
    print("(B) sup over K, lambda of the majorant in Lemma 4.2(II), by k")
    for k in (2, 3, 4, 5, 6):
        row = []
        for top in (1e3, 1e6, 1e9, 1e12):
            best = 0
            K = 1.0
            while K <= top:
                lam = 1.0
                while lam <= top:
                    best = max(best, majorant(k, K, lam))
                    lam *= 3
                K *= 3
            row.append(round(best, 2))
        print("k =", k, row)
