"""Sanity check of the sampling lemma (Lemma 3 of the report).

W = span of n+1 exponentials (or polynomials of degree <= n, the limit of clustered
frequencies), orthonormal in L^2((0,delta), ds/delta); t_1..t_N i.i.d. uniform, N = 4n.
Q_N = sum_k w(t_k) w(t_k)^*.  The lemma: P( lambda_min(Q_N) <= exp(-2An) ) <= exp(-AN/8), A >= A_0.

Two things are tested:
 (a) the empirical tail of  A_hat = -log lambda_min(Q_N) / (2n);
 (b) the deterministic inequality behind the proof: for eta >= lambda_min(Q_N), eta < 1,
     prod_{k<N} |p_k(t_{k+1})|^2  <=  2^{N+1} K^n eta^{N-n},   K = tr Q_N + 1,
     where p_k is a unit eigenvector for the smallest eigenvalue of Q_k.
"""
import numpy as np

rng = np.random.default_rng(20261221)


def onb_exponentials(freqs, delta, quad=400):
    x, w = np.polynomial.legendre.leggauss(quad)
    s = (x + 1) / 2 * delta
    w = w / 2
    V = np.exp(2j * np.pi * np.outer(s, freqs)) * np.sqrt(w)[:, None]
    _, R = np.linalg.qr(V)
    Rinv = np.linalg.inv(R)
    return lambda t: np.exp(2j * np.pi * np.outer(t, freqs)) @ Rinv


def onb_legendre(n, delta):
    norm = np.sqrt(2 * np.arange(n + 1) + 1)

    def ev(t):
        return np.polynomial.legendre.legvander(2 * np.asarray(t) / delta - 1, n) * norm + 0j
    return ev


def run(name, ev, n, delta, trials):
    N = 4 * n
    Ahat = np.empty(trials)
    worst = -np.inf
    for i in range(trials):
        t = rng.random(N) * delta
        B = ev(t)
        Q = B.conj().T @ B
        lam = np.linalg.eigvalsh(Q)[0]
        lam = max(lam, 1e-300)
        Ahat[i] = -np.log(lam) / (2 * n)
        if i < 300:
            eta = min(max(lam, 1e-13), 0.5)
            if lam <= eta:
                logprod = 0.0
                for k in range(N):
                    Qk = B[:k].conj().T @ B[:k]
                    _, U = np.linalg.eigh(Qk + 0 * np.eye(n + 1))
                    val = abs(B[k] @ U[:, 0]) ** 2
                    logprod += np.log(max(val, 1e-300))
                K = np.trace(Q).real + 1
                bound = (N + 1) * np.log(2) + n * np.log(K) + (N - n) * np.log(eta)
                worst = max(worst, logprod - bound)
    qs = [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]
    tail = [(A, float(np.mean(Ahat >= A)), float(np.exp(-A * N / 8))) for A in qs]
    print(f"{name:34s} n={n:2d} N={N:3d}  max A_hat={Ahat.max():.3f}  "
          f"(b) max(log lhs - log rhs)={worst:.2f}")
    print("    A : empirical tail / exp(-AN/8):",
          "  ".join(f"{A:.2f}: {a:.1e}/{b:.1e}" for A, a, b in tail))


if __name__ == "__main__":
    for n in (2, 4, 8):
        tr = 20000 if n < 8 else 6000
        run("frequencies 0..n, delta=1", onb_exponentials(np.arange(n + 1), 1.0), n, 1.0, tr)
        run("frequencies 2^j, delta=1", onb_exponentials(2.0 ** np.arange(n + 1), 1.0), n, 1.0, tr)
        run("frequencies 0..n, delta=1/2", onb_exponentials(np.arange(n + 1), 0.5), n, 0.5, tr)
        run("polynomials (clustered limit)", onb_legendre(n, 1.0), n, 1.0, tr)
