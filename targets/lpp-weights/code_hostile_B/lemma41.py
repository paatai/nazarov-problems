"""Hostile audit B: Lemma 4.1 of constructor_B.md under heavy lower tails (evidence only).

Laws  law(p1, p0, alpha):  P(w=1)=p1, P(w=0)=p0, P(w=-k)=q*(k^-alpha-(k+1)^-alpha), k>=1, q=1-p1-p0.
Part 1 (exact series, mpmath): E w, Delta, tau=Delta/24, K_1 (Delta~_K >= Delta/2), K(eta) for eta=1/e from the proof's rule
        3 eps_K/(2 tau) <= eta/2 with eps_K = int_K^inf P(w<-u)du = q*zeta(alpha, K+1) (K integer).
Part 2 (one law, alpha=1.5): an explicit Chernoff exponent c_K(tau) for the lower deviations of w~=max(w,-K) and
        max(w~,w~'), the resulting m_2, and the chain of constants of Theorem 5.1 (beta=1/2, d=2) down to kappa.
Part 3 (Monte Carlo): eta(L) = P(Y <= (Ew+tau)(L-1)), Y = sum of L/2 copies of w + (L/2-1) copies of max(w,w').
Usage: nice -n 10 python3 lemma41.py
"""
import math
import mpmath as mp
import numpy as np

LAWS = {
    "heavy15": (0.45, 0.45, 1.5),
    "heavy11": (0.45, 0.45, 1.1),
    "heavy102": (0.45, 0.45, 1.02),
    "rare1_heavy12": (0.05, 0.85, 1.2),
}


def moments(p1, p0, a):
    q = 1 - p1 - p0
    Ek = mp.zeta(a)                 # E k = sum_{j>=1} P(k>=j) = zeta(a)
    Emin = mp.zeta(2 * a)           # E min(k,k') = sum_j P(k>=j)^2
    Ew = p1 - q * Ek
    # max(w,w'): =1 if some is 1; else 0 if some is 0; else -min(k,k')
    P1 = 1 - (1 - p1) ** 2
    Pneg2 = q ** 2
    Emax = P1 - Pneg2 * Emin
    return Ew, Emax - Ew


def delta_trunc(p1, p0, a, K):
    q = 1 - p1 - p0
    HK = mp.zeta(a) - mp.zeta(a, K + 1)        # sum_{j=1}^K j^-a = E min(k, K)
    H2K = mp.zeta(2 * a) - mp.zeta(2 * a, K + 1)
    Ewt = p1 - q * HK
    Emaxt = 1 - (1 - p1) ** 2 - q ** 2 * H2K
    return Emaxt - Ewt


def eps_K(p1, p0, a, K):
    q = 1 - p1 - p0
    return q * mp.zeta(a, K + 1)


def smallest_K(pred, lo=0):
    if pred(lo):
        return lo
    hi = max(1, lo)
    while not pred(hi):
        hi *= 2
        if hi > mp.mpf(10) ** 400:
            return None
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid
    return hi


def part1():
    eta = math.exp(-1)
    print("Part 1: exact constants of Lemma 4.1 (eta = 1/e)")
    out = {}
    for name, (p1, p0, a) in LAWS.items():
        Ew, D = moments(p1, p0, a)
        tau = D / 24
        K1 = smallest_K(lambda K: delta_trunc(p1, p0, a, K) >= D / 2)
        Keta = smallest_K(lambda K: 3 * eps_K(p1, p0, a, K) / (2 * tau) <= eta / 2, lo=K1)
        out[name] = (Ew, D, tau, K1, Keta)
        print(f"  {name:14s} Ew={mp.nstr(Ew, 6):>9s} Delta={mp.nstr(D, 6):>8s} tau={mp.nstr(tau, 5):>8s} "
              f"K_1={K1}  K(eta)={mp.nstr(mp.mpf(Keta), 4)}")
    return out


LAMS = np.logspace(-9, 0, 2000)


def log_mgf_lower(vals, probs):
    """lam -> log E exp(-lam (X - EX)) on the grid LAMS, for a finite law."""
    vals = np.asarray(vals, dtype=float)
    probs = np.asarray(probs, dtype=float)
    probs = probs / probs.sum()
    m = float(np.dot(vals, probs))
    out = []
    for lam in LAMS:
        z = -lam * (vals - m)
        zmax = z.max()
        out.append(zmax + math.log(float(np.dot(probs, np.exp(z - zmax)))))
    return np.array(out)


def chernoff_lower(vals, probs, tau):
    return max(0.0, float(np.max(LAMS * tau - log_mgf_lower(vals, probs))))


def chernoff_lower_mixture(laws, tau):
    """Rate valid for any independent mixture of the given laws: sup_lam [lam tau - max_i Lambda_i(lam)]."""
    lam_max = np.max([log_mgf_lower(v, p) for v, p in laws], axis=0)
    return max(0.0, float(np.max(LAMS * tau - lam_max)))


def chernoff_upper(vals, probs, tau):
    vals = np.asarray(vals, dtype=float)
    probs = np.asarray(probs, dtype=float)
    probs = probs / probs.sum()
    m = float(np.dot(vals, probs))
    best = 0.0
    for lam in np.logspace(-9, 1, 2000):
        z = lam * (vals - m)
        zmax = z.max()
        lse = zmax + math.log(float(np.dot(probs, np.exp(z - zmax))))
        best = max(best, lam * tau - lse)
    return best


def H(s):
    return -s * math.log(s) - (1 - s) * math.log(1 - s)


def part2(consts):
    print("Part 2: explicit chain of constants for heavy15 (beta = 1/2, d = 2)")
    p1, p0, a = LAWS["heavy15"]
    q = 1 - p1 - p0
    Ew, D, tau, K1, K = consts["heavy15"]
    Ew, D, tau = float(Ew), float(D), float(tau)
    K = int(K)
    j = np.arange(1, K + 1, dtype=float)
    pk = q * (j ** -a - (j + 1) ** -a)
    pk[-1] = q * K ** -a                      # mass of w~ = -K is P(k >= K)
    vals_t = np.concatenate([[1.0, 0.0], -j])
    probs_t = np.concatenate([[p1, p0], pk])
    # law of max(w~, w~'): P(M=1)=1-(1-p1)^2; P(M=0)=(p0+q)^2-q^2; P(M=-j)=q^2 [P(k>=j)^2-P(k>=j+1)^2] (j<K), P(M=-K)=q^2 P(k>=K)^2
    tail = j ** -a
    tail_next = np.concatenate([tail[1:], [0.0]])
    pm = q ** 2 * (tail ** 2 - tail_next ** 2)
    vals_m = vals_t
    probs_m = np.concatenate([[1 - (1 - p1) ** 2, (p0 + q) ** 2 - q ** 2], pm])
    c1 = chernoff_lower(vals_t, probs_t, tau)
    c2 = chernoff_lower(vals_m, probs_m, tau)
    cK = chernoff_lower_mixture([(vals_t, probs_t), (vals_m, probs_m)], tau)
    eta = math.exp(-1)
    m2 = max(4, math.ceil(1 + math.log(2 / eta) / cK))
    # upper Chernoff for w itself (bounded above by 1): truncate the law at a large depth (upper deviations insensitive)
    J = 10 ** 6
    jj = np.arange(1, J + 1, dtype=float)
    pkk = q * (jj ** -a - (jj + 1) ** -a)
    pkk[-1] += q * (J + 1) ** -a
    cplus = chernoff_upper(np.concatenate([[1.0, 0.0], -jj]), np.concatenate([[p1, p0], pkk]), tau)
    beta_p = 0.5
    eps = beta_p / 4
    m1 = 2
    while H(1 / m1) > cplus * eps / 8:
        m1 += 1
    m = max(m1 + 1, m2)
    cstar = min(cplus * eps / 4, beta_p / 6)
    kappa = min(0.5, beta_p / (2 * m), cstar / 4)
    while H(kappa) > cstar / 2:
        kappa /= 1.01
    print(f"  K(eta)={K}, c_K(tau) ~ {cK:.3e} (w~: {c1:.3e}, max: {c2:.3e}), m_2 = {m2}")
    print(f"  c_+(tau) ~ {cplus:.3e}, eps={eps}, m_1={m1}, m={m}, c_*={cstar:.3e}, kappa ~ {kappa:.3e}")


def sampler(p1, p0, a, rng):
    q = 1 - p1 - p0

    def f(size):
        u = rng.random(size)
        v = 1.0 - rng.random(size)
        k = np.minimum(np.floor(v ** (-1.0 / a)), 1e300)
        out = np.where(u < p1, 1.0, 0.0)
        return np.where(u >= p1 + p0, -k, out)
    return f


def part3(consts):
    print("Part 3: Monte Carlo eta(L) = P(Y <= (Ew+tau)(L-1)), B = 20000 per entry")
    rng = np.random.default_rng(81251)
    for name, (p1, p0, a) in LAWS.items():
        Ew, D, tau, _, _ = consts[name]
        Ew, tau = float(Ew), float(tau)
        f = sampler(p1, p0, a, rng)
        row = []
        for L in (8, 32, 128, 512, 2048):
            B = 20000 if L <= 512 else 5000
            fixed = np.zeros(B)
            mx = np.zeros(B)
            for _ in range(L // 2):
                fixed += f(B)
            for _ in range(L // 2 - 1):
                mx += np.maximum(f(B), f(B))
            row.append(f"L={L}:{np.mean(fixed + mx <= (Ew + tau) * (L - 1)):.4f}")
        print(f"  {name:14s} " + "  ".join(row))


if __name__ == "__main__":
    mp.mp.dps = 30
    c = part1()
    part2(c)
    part3(c)
