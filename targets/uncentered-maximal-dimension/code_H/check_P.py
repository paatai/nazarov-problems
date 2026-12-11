"""Numerical check (evidence only) of the single-band inequality (P) in the flat-face model.

Model: window U_n with density prop. to e^{u/n} on [-alpha_n, beta_n] (n = inf: uniform on [-alpha, beta]),
T psi(y) = E psi(y + U_n), G = max(psi, T psi), weight e^y dy.
(P): if psi > 1 on (-inf, 0), psi <= 1 on (0, inf), psi non-increasing, then
     int_theta^1 g = int [clip(G) - clip(psi)] e^y dy >= c1,   clip(x) = min(max(x, theta), 1) - theta.
We also check the identity P_phi(c1) - P_phi(c2) = int_{c1}^{c2} (T phi - phi) on a grid.
"""
import numpy as np

rng = np.random.default_rng(12345)


def window(lam, n, h):
    sig = 1.0 / (2 + lam)
    a, b = (1 + lam) * sig, (1 - lam) * sig
    if n == np.inf:
        an, bn = a, b
    else:
        an, bn = -n * np.log(1 - a / n), n * np.log(1 + b / n)
    ka, kb = int(round(an / h)), int(round(bn / h))
    u = np.arange(-ka, kb + 1) * h
    w = np.ones_like(u) if n == np.inf else np.exp(u / n)
    w /= w.sum()
    EU = (u * w).sum()
    return u, w, ka, kb, EU, an, bn


def apply_T(psi, w, ka, kb, left_val):
    # T psi(y_i) = sum_j w_j psi(y_i + u_j); pad left with left_val, right with 0 (psi -> 0 eventually)
    pad = np.concatenate([np.full(ka, left_val), psi, np.zeros(kb)])
    out = np.convolve(pad, w[::-1], mode="valid")
    return out


def band_gain(psi, y, T, theta):
    clipG = np.clip(np.maximum(psi, T), theta, 1.0) - theta
    clipP = np.clip(psi, theta, 1.0) - theta
    h = y[1] - y[0]
    return np.sum((clipG - clipP) * np.exp(y)) * h


def c1_bound(lam, n, theta, EU, an, bn):
    # c(theta) = (1-theta)|EU|/2 - theta (A - |EU|)   (A = alpha_n); Proposition H1
    return (1 - theta) * abs(EU) / 2 - theta * (an - abs(EU))


def random_profile(y, kind):
    N = len(y)
    if kind == "stair":
        K = rng.integers(1, 12)
        pos = np.sort(rng.uniform(0, rng.uniform(0.05, 3.0), K))
        vals = np.sort(rng.uniform(0, 1, K))[::-1]
        vals[-1] = 0.0 if rng.random() < 0.7 else vals[-1]
        psi = np.ones(N) * 1.0
        psi[:] = vals[0] if K > 0 else 0
        for k in range(K):
            psi[y >= pos[k]] = vals[k]
        psi[y >= pos[-1] + rng.uniform(0, 3)] = 0.0
        psi = np.minimum(psi, 1.0)
    elif kind == "rounded":
        L = rng.uniform(0.02, 1.5)
        kpow = rng.uniform(1, 12)
        low = rng.uniform(0, 1)
        psi = 1 - (1 - low) * np.clip(y / L, 0, 1) ** kpow
        psi[y > L] = rng.uniform(0, low) if rng.random() < 0.5 else 0.0
        psi[y > L + rng.uniform(0, 2)] = 0.0
    elif kind == "smooth":
        q = rng.uniform(0.05, 5)
        psi = np.exp(-y / q)
        psi[y > rng.uniform(0.1, 6)] = 0.0
    else:  # random monotone
        inc = rng.exponential(1, N) * (rng.random(N) < rng.uniform(0.001, 0.05))
        psi = 1 - np.cumsum(inc) / max(1e-9, inc.sum()) * rng.uniform(0.3, 1.0)
        psi[y > rng.uniform(0.2, 5)] = 0.0
    psi = np.maximum.accumulate(psi[::-1])[::-1]  # enforce non-increasing (from the right)
    psi = np.clip(psi, 0, 1)
    return psi


def main():
    h = 0.002
    y = np.arange(0, 12, h)
    out = []
    for lam in [0.2, 1 / 3, 0.5, 0.8]:
        for n in [np.inf, 1, 2, 5, 20, 200]:
            u, w, ka, kb, EU, an, bn = window(lam, n, h)
            sig = 1 / (2 + lam)
            print(f"lam={lam:.3f} n={n}: EU={EU:.5f}  -lam*sigma={-lam * sig:.5f}  (Lemma H0: EU <= -lam*sigma)  "
                  f"alpha_n={an:.4f} <= log(2+lam)={np.log(2 + lam):.4f}", flush=True)
            thetas = [abs(EU) / (2 * an - abs(EU)) * f for f in (0.5, 0.9)]
            thetas.append(lam * sig / (4 * np.log(2 + lam)))  # Theorem H2 choice
            for theta in thetas:
                c1 = c1_bound(lam, n, theta, EU, an, bn)
                worst = np.inf
                worst_kind = None
                for trial in range(2000):
                    kind = ["stair", "rounded", "smooth", "mono"][trial % 4]
                    psi = random_profile(y, kind)
                    T = apply_T(psi, w, ka, kb, 1.0)
                    gq = band_gain(psi, y, T, theta)
                    if gq / c1 < worst:
                        worst, worst_kind = gq / c1, kind
                # indicator
                psi = np.zeros_like(y)
                T = apply_T(psi, w, ka, kb, 1.0)
                ind = band_gain(psi, y, T, theta) / c1
                out.append((lam, n, theta, c1, worst, worst_kind, ind))
                print(f"   theta={theta:.4f} c(theta)={c1:.4e} (H2 bound lam*sigma/4={lam * sig / 4:.4e}) "
                      f"min ratio (band gain / c(theta)) over 2000 random profiles = {worst:.3f} ({worst_kind}); "
                      f"indicator ratio = {ind:.3f}", flush=True)
    # identity check for P_phi
    lam, n = 0.5, np.inf
    u, w, ka, kb, EU, an, bn = window(lam, n, h)
    psi = random_profile(y, "stair")
    theta = 0.1
    phi = np.clip(psi, theta, 1) - theta
    Tphi = apply_T(phi, w, ka, kb, 1 - theta)
    # P_phi(c) = sum_x P(U < -x) phi(c-x) h - sum_x P(U > x) phi(c+x) h
    cdf_left = np.array([w[u < -x].sum() for x in np.arange(0, ka + 1) * h])
    cdf_right = np.array([w[u > x].sum() for x in np.arange(0, kb + 1) * h])
    ext = np.concatenate([np.full(ka, 1 - theta), phi, np.zeros(kb)])

    def P(i):
        j = i + ka
        left = sum(cdf_left[x] * ext[j - x] for x in range(ka + 1)) * h
        right = sum(cdf_right[x] * ext[j + x] for x in range(kb + 1)) * h
        return left - right

    i1, i2 = 100, 2600
    lhs = P(i1) - P(i2)
    rhs = np.sum((Tphi - phi)[i1:i2]) * h
    print(f"identity check: P(c1)-P(c2) = {lhs:.5f}, int (T phi - phi) = {rhs:.5f}")


if __name__ == "__main__":
    main()
