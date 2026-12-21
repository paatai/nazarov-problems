"""Numerical evidence (not proof) for three explicit inequalities of blind_reconstruction_A.md.

L31: Lemma 3.1(ii)   n log|z.z'|, n log|z.conj(z')|  <=  2|w|^2 + 2|w'|^2 - n delta(c,c')^2/pi^2
L32: Lemma 3.2       max |E V_p(x) V_q(y)|  <=  9 exp(-n delta(x,y)^2/pi^2)   (n >= 3)
L34: Lemma 3.4       the displayed binomial bound  <=  C exp(-n delta^2/(2 pi^2)) with C independent of n, delta

Usage: OMP_NUM_THREADS=1 nice -n 10 python3 check_lemmas.py   (prints a short summary)
"""
import numpy as np

rng = np.random.default_rng(20261221)


def proj_angle(x, y):
    return np.arccos(min(1.0, abs(x @ y) / (np.linalg.norm(x) * np.linalg.norm(y))))


def rand_isometry(dim, k, c):
    """Linear isometry R^k -> c^perp in R^dim (columns orthonormal, orthogonal to c)."""
    a = rng.standard_normal((dim, k + 1))
    a[:, 0] = c
    q, _ = np.linalg.qr(a)
    return q[:, 1:k + 1]


def check_31(trials=20000):
    worst = -np.inf
    for _ in range(trials):
        m = int(rng.integers(2, 6))
        dim = m + 1
        n = int(rng.choice([1, 2, 5, 20, 100, 1000, 10000]))
        c = rng.standard_normal(dim); c /= np.linalg.norm(c)
        c2 = rng.standard_normal(dim); c2 /= np.linalg.norm(c2)
        if rng.random() < 0.7:  # put c2 at a controlled angle from c
            t = rng.uniform(0, 6) / np.sqrt(n)
            u = rng.standard_normal(dim); u -= (u @ c) * c; u /= np.linalg.norm(u)
            c2 = np.cos(t) * c + np.sin(t) * u
        k1, k2 = int(rng.integers(1, m + 1)), int(rng.integers(1, m + 1))
        O1, O2 = rand_isometry(dim, k1, c), rand_isometry(dim, k2, c2)
        scale = rng.uniform(0, 3)
        w1 = scale * (rng.standard_normal(k1) + 1j * rng.standard_normal(k1))
        w2 = scale * (rng.standard_normal(k2) + 1j * rng.standard_normal(k2))
        lim = np.sqrt(n)
        w1 = w1.real + 1j * np.clip(w1.imag, -lim / np.sqrt(k1), lim / np.sqrt(k1))
        w2 = w2.real + 1j * np.clip(w2.imag, -lim / np.sqrt(k2), lim / np.sqrt(k2))
        z1 = c + O1 @ w1 / np.sqrt(n)
        z2 = c2 + O2 @ w2 / np.sqrt(n)
        rhs = 2 * np.sum(abs(w1) ** 2) + 2 * np.sum(abs(w2) ** 2) - n * proj_angle(c, c2) ** 2 / np.pi ** 2
        for val in (np.sum(z1 * z2), np.sum(z1 * np.conj(z2))):
            lhs = n * np.log(abs(val)) if abs(val) > 0 else -np.inf
            worst = max(worst, lhs - rhs)
    return worst


def check_32(trials=20000):
    worst = 0.0
    for _ in range(trials):
        m = int(rng.integers(2, 6))
        dim = m + 1
        n = int(rng.choice([3, 4, 10, 50, 300, 3000]))
        x = rng.standard_normal(dim); x /= np.linalg.norm(x)
        t = rng.uniform(0, np.pi / 2) if rng.random() < 0.3 else rng.uniform(0, 5) / np.sqrt(n)
        u = rng.standard_normal(dim); u -= (u @ x) * x; u /= np.linalg.norm(u)
        y = np.cos(t) * x + np.sin(t) * u
        a = rand_isometry(dim, 1, x)[:, 0]
        b = rand_isometry(dim, 1, y)[:, 0]
        xy = x @ y
        e00 = xy ** n
        e_a0 = np.sqrt(n) * xy ** (n - 1) * (a @ y)
        e_0b = np.sqrt(n) * xy ** (n - 1) * (x @ b)
        e_ab = (n - 1) * xy ** (n - 2) * (a @ y) * (x @ b) + xy ** (n - 1) * (a @ b)
        d = proj_angle(x, y)
        top = max(abs(e00), abs(e_a0), abs(e_0b), abs(e_ab))
        if top > 0:
            worst = max(worst, np.exp(np.log(top) - np.log(9) + n * d ** 2 / np.pi ** 2))
    return worst


def log_sum(terms):
    terms = np.asarray(terms)
    mx = np.max(terms)
    return mx + np.log(np.sum(np.exp(terms - mx)))


def lemma34_log_bound(n, delta, B):
    a0, b0 = np.cos(delta / 2) ** 2, np.sin(delta / 2) ** 2
    la, lb = np.log(a0), (np.log(b0) if b0 > 0 else -np.inf)
    j = np.arange(n)

    def log_S(N):
        jj = np.arange(N + 1)
        return log_sum(jj * la + (N - jj) * lb) if b0 > 0 else N * la

    if b0 > 0:
        t1 = log_sum(j * la + (n - 1 - j) * lb + np.log(b0 * (j + 1) + a0 * (n - j)))
    else:
        t1 = (n - 1) * la + np.log(a0 * 1.0)
    return log_sum([np.log(4 + 4 * B) + t1, np.log(2 + 2 * B) + log_S(n - 1), np.log(2 * B + B * B) + log_S(n)])


def check_34():
    out = {}
    for B in (1.0, 10.0):
        per_n = {}
        for n in (1, 2, 3, 5, 10, 30, 100, 300, 1000, 3000, 10000, 30000):
            worst = -np.inf
            for delta in np.linspace(0, np.pi / 2, 400):
                worst = max(worst, lemma34_log_bound(n, delta, B) + n * delta ** 2 / (2 * np.pi ** 2))
            per_n[n] = round(float(np.exp(worst)), 2)
        out[B] = per_n
    return out


if __name__ == '__main__':
    w31 = check_31()
    print(f'L31: max over trials of [lhs - rhs] (should be <= 0): {w31:.4f}')
    w32 = check_32()
    print(f'L32: max over trials of |entry| / (9 exp(-n d^2/pi^2)) (should be <= 1): {w32:.4f}')
    w34 = check_34()
    print('L34: per n, sup over delta in [0,pi/2] of bound * exp(n delta^2/(2 pi^2)) (should stay bounded in n):')
    for B, per_n in w34.items():
        print(f'  B={B}: {per_n}')
