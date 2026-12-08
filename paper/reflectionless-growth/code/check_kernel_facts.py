"""Numerical sanity checks (evidence only, not proof) for the paper
"Isolated clusters and gaps in reflectionless measures for Riesz transforms".

C1  (K1): DK(z) = |z|^{-s-1}(I-(s+1) zz^T/|z|^2): finite-difference check, ||DK|| = s|z|^{-s-1} (s>=1).
C2  (K2): D^2K(z)[h,h] formula (finite differences) and sup_{|h|=1}|D^2K[h,h]| = s(s+1)|z|^{-s-2} (s>=1).
C3  (K3): tr(P DK(z)) >= (k-s-1)|z|^{-s-1} for rank-k projections P.
C4  The bound |psi(y)-psi(x)| |x+y-2m| <= 9|x-y| when |m-p| <= 2 rho, used in the proof of
    Proposition 7.1 (random search + local search).
C5  Remark 3.3(a) on atomic measures (diagonal removed): for f_j=(y_j-m_j)1_C and a gap,
    E + 2N = -2 [<R(f_j mu),1>]_j  where <R(f mu),1> := 1/2 sum_{i!=l} K(x_i-x_l)(f(x_l)-f(x_i)) w_i w_l.
C6  The identity tr(Y A M) = tr(P A) used in the proof of Theorem C.
"""
import numpy as np

rng = np.random.default_rng(1)


def K(z, s):
    return z / np.linalg.norm(z) ** (s + 1)


def DK(z, s):
    r = np.linalg.norm(z)
    u = z / r
    return r ** (-s - 1) * (np.eye(len(z)) - (s + 1) * np.outer(u, u))


def D2K_hh(z, h, s):
    r = np.linalg.norm(z)
    zh = z @ h
    return -(s + 1) * r ** (-s - 3) * (2 * zh * h + (h @ h) * z - (s + 3) * zh ** 2 * z / r ** 2)


def c1_c2_c3():
    worst = {"DK_fd": 0, "D2K_fd": 0, "DKnorm": 0, "D2sup_ratio_max": 0, "trP_slack_min": np.inf}
    for _ in range(300):
        d = rng.integers(3, 7)
        s = rng.uniform(1.0, d - 1.0)
        z = rng.normal(size=d) * rng.uniform(0.3, 3)
        h = rng.normal(size=d)
        h /= np.linalg.norm(h)
        eps = 1e-5
        fd = (K(z + eps * h, s) - K(z - eps * h, s)) / (2 * eps)
        worst["DK_fd"] = max(worst["DK_fd"], np.linalg.norm(fd - DK(z, s) @ h) / np.linalg.norm(fd))
        fd2 = (K(z + eps * h, s) - 2 * K(z, s) + K(z - eps * h, s)) / eps ** 2
        ex = D2K_hh(z, h, s)
        worst["D2K_fd"] = max(worst["D2K_fd"], np.linalg.norm(fd2 - ex) / max(np.linalg.norm(ex), 1e-12))
        r = np.linalg.norm(z)
        worst["DKnorm"] = max(worst["DKnorm"], abs(np.linalg.norm(DK(z, s), 2) - s * r ** (-s - 1)) / (s * r ** (-s - 1)))
        # sup over h of |D2K[h,h]| by dense sampling of the angle c=u.h
        best = 0
        u = z / r
        w = rng.normal(size=d)
        w -= (w @ u) * u
        w /= np.linalg.norm(w)
        for c in np.linspace(-1, 1, 2001):
            hh = c * u + np.sqrt(max(0, 1 - c * c)) * w
            best = max(best, np.linalg.norm(D2K_hh(z, hh, s)))
        worst["D2sup_ratio_max"] = max(worst["D2sup_ratio_max"], best / (s * (s + 1) * r ** (-s - 2)))
        # trace with random rank-k projection, k > s+1
        for k in range(int(np.floor(s + 1)) + 1, d + 1):
            Q, _ = np.linalg.qr(rng.normal(size=(d, k)))
            P = Q @ Q.T
            val = np.trace(P @ DK(z, s)) / r ** (-s - 1) - (k - s - 1)
            worst["trP_slack_min"] = min(worst["trP_slack_min"], val)
    return worst


def psi(x, p, rho):
    return np.clip(2 - np.linalg.norm(x - p) / rho, 0, 1)


def c4(trials=200000):
    d = 3
    p = np.zeros(d)
    rho = 1.0
    best = 0
    arg = None
    for _ in range(trials):
        y = rng.normal(size=d) * rng.uniform(0, 2.5)
        x = rng.normal(size=d) * rng.uniform(0, 6)
        m = rng.normal(size=d)
        m *= rng.uniform(0, 2) / np.linalg.norm(m)
        num = abs(psi(y, p, rho) - psi(x, p, rho)) * np.linalg.norm(x + y - 2 * m)
        den = np.linalg.norm(x - y)
        if den > 0 and num / den > best:
            best, arg = num / den, (x, y, m)
    # local refinement (random walk hill climb)
    x, y, m = arg
    step = 0.1
    for it in range(40000):
        x2 = x + step * rng.normal(size=d)
        y2 = y + step * rng.normal(size=d)
        m2 = m + step * rng.normal(size=d)
        if np.linalg.norm(m2) > 2:
            m2 *= 2 / np.linalg.norm(m2)
        num = abs(psi(y2, p, rho) - psi(x2, p, rho)) * np.linalg.norm(x2 + y2 - 2 * m2)
        den = np.linalg.norm(x2 - y2)
        if den > 1e-9 and num / den > best:
            best, x, y, m = num / den, x2, y2, m2
        if it % 10000 == 9999:
            step /= 3
    return best, (x, y, m)


def c5(n_in=40, n_out=60, d=4, s=1.7, rho1=1.0, rho2=5.0):
    # atomic measure: cluster in closed ball B(0,rho1), far points with |x|>=rho2 (gap in between)
    pin = rng.normal(size=(n_in, d))
    pin *= (rng.uniform(0, 1, size=(n_in, 1)) ** (1 / d)) * rho1 / np.linalg.norm(pin, axis=1, keepdims=True)
    pout = rng.normal(size=(n_out, d))
    pout *= rng.uniform(rho2, 4 * rho2, size=(n_out, 1)) / np.linalg.norm(pout, axis=1, keepdims=True)
    X = np.vstack([pin, pout])
    w = rng.uniform(0.5, 1.5, size=len(X))
    inC = np.arange(len(X)) < n_in
    muC = w[inC].sum()
    m = (w[inC, None] * X[inC]).sum(0) / muC
    # pairing for f_j = (y_j - m_j) 1_C, finite measure, diagonal removed
    Pair = np.zeros((d, d))  # column j = <R(f_j mu),1> (vector)
    E = np.zeros((d, d))
    for i in range(len(X)):
        for l in range(len(X)):
            if i == l:
                continue
            k = K(X[i] - X[l], s)
            fl = (X[l] - m) * inC[l]
            fi = (X[i] - m) * inC[i]
            Pair += 0.5 * np.outer(k, fl - fi) * w[i] * w[l]
            if inC[i] and inC[l]:
                dxy = X[i] - X[l]
                E += np.outer(dxy, dxy) * np.linalg.norm(dxy) ** (-s - 1) * w[i] * w[l]
    N = np.zeros((d, d))
    for l in np.where(inC)[0]:
        G = np.zeros(d)
        for i in np.where(~inC)[0]:
            G += (K(X[l] - X[i], s) - K(m - X[i], s)) * w[i]
        N += np.outer(G, X[l] - m) * w[l]
    return np.abs(E + 2 * N + 2 * Pair).max(), np.abs(E).max()


def c6(trials=200):
    # proof of Theorem C: Y = sum_{i<=k} e_i e_i^T / lambda_i (called X below),
    # P = sum_{i<=k} e_i e_i^T  =>  tr(Y A M) = tr(P A)
    err = 0
    for _ in range(trials):
        d = rng.integers(3, 8)
        k = rng.integers(1, d + 1)
        B = rng.normal(size=(d, d))
        M = B @ B.T
        A = rng.normal(size=(d, d))
        A = A + A.T
        lam, V = np.linalg.eigh(M)
        idx = np.argsort(lam)[::-1]
        lam, V = lam[idx], V[:, idx]
        X = sum(np.outer(V[:, i], V[:, i]) / lam[i] for i in range(k))
        P = sum(np.outer(V[:, i], V[:, i]) for i in range(k))
        err = max(err, abs(np.trace(X @ A @ M) - np.trace(P @ A)) / (1 + abs(np.trace(P @ A))))
    return err


if __name__ == "__main__":
    print("C6: max rel err |tr(YAM)-tr(PA)| =", c6())
    print("C1-C3:", c1_c2_c3())
    b, arg = c4()
    print("C4: max ratio |dpsi||x+y-2m|/|x-y| found =", b, " (bound used: 9)")
    print("C5: max|E+2N+2Pair|, max|E| =", c5())
