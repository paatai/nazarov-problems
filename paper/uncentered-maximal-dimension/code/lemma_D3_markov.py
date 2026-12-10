"""Hostile audit D: test of Lemma D3 (levels) on random and adversarial distribution functions. Evidence only.

Lemma D3 depends on f only through phi(t) = |{f > t}| and Phi(t) = int_t^oo phi.  Take f with finitely many values:
phi(t) = sum_i m_i 1(t < a_i),  Phi(t) = sum_i m_i (a_i - t)_+,  J = int_0^oo t^(p-2) Phi = sum_i m_i a_i^p / (p(p-1)).
G = {t : Phi(t) >= eta t phi(t)},  J_G = int_G t^(p-2) Phi.  Lemma D3 claims J_G >= J/2 when eta (p-1) <= 1/2.
Markov form (auditor): int_0^oo (t phi/Phi) t^(p-2) Phi dt = int t^(p-1) phi = (p-1) J, hence
J_B := J - J_G <= eta (p-1) J for every eta > 0.  We check the identity and min J_G/J, including a random search for
distribution functions that minimise J_G/J.
"""
import numpy as np

rng = np.random.default_rng(2026)


def integrals(a, m, p, eta, npts=4000):
    """Exact-in-structure quadrature: on each interval between consecutive values a_i, Phi is linear and phi constant."""
    order = np.argsort(a)
    a, m = a[order], m[order]
    knots = np.concatenate([[0.0], a])
    J = J_G = I_mark = 0.0
    gl_x, gl_w = np.polynomial.legendre.leggauss(40)
    for lo, hi in zip(knots[:-1], knots[1:]):
        if hi - lo < 1e-15:
            continue
        # on (lo, hi): phi = sum_{a_i > lo} m_i, Phi(t) = sum_{a_i > lo} m_i (a_i - t)
        sel = a > lo + 1e-15
        ph = m[sel].sum()
        S1 = (m[sel] * a[sel]).sum()
        # Phi(t) = S1 - ph t ; G-condition: S1 - ph t >= eta t ph  <=>  t <= S1/(ph(1+eta))
        tc = S1 / (ph * (1 + eta))
        # split (lo,hi) at tc and integrate t^(p-2) Phi with Gauss-Legendre on a log-scale near 0
        pieces = [(lo, min(hi, tc), True), (max(lo, tc), hi, False)]
        for u, v, inG in pieces:
            if v - u <= 1e-15:
                continue
            if u == 0.0:
                # substitute t = v s^(1/(p-1)) to remove the endpoint singularity of t^(p-2) when p < 2
                s = 0.5 * (gl_x + 1)
                ws = 0.5 * gl_w
                t = v * s ** (1.0 / (p - 1))
                dt = v / (p - 1) * s ** (1.0 / (p - 1) - 1)
                vals = t ** (p - 2) * (S1 - ph * t) * dt
                vals_m = t ** (p - 1) * ph * dt
            else:
                t = 0.5 * (v - u) * gl_x + 0.5 * (v + u)
                ws = 0.5 * (v - u) * gl_w
                vals = t ** (p - 2) * (S1 - ph * t)
                vals_m = t ** (p - 1) * ph
            val = np.sum(ws * vals)
            J += val
            I_mark += np.sum(ws * vals_m)
            if inG:
                J_G += val
    J_exact = (m * a ** p).sum() / (p * (p - 1))
    return J, J_exact, J_G, I_mark


def random_dist(k):
    a = np.sort(rng.uniform(0.01, 1.0, k))
    m = rng.exponential(1.0, k) * rng.choice([1e-3, 1.0, 1e3], k)
    return a, m


worst = {}
max_ident_err = 0.0
for p in [1.2, 1.5, 2.0, 3.0, 5.0, 10.0, 30.0, 100.0]:
    eta = 1.0 / (2 * (p - 1))
    wmin = np.inf
    for trial in range(400):
        k = int(rng.integers(1, 40))
        a, m = random_dist(k)
        J, Je, JG, Im = integrals(a, m, p, eta)
        max_ident_err = max(max_ident_err, abs(J - Je) / Je, abs(Im - (p - 1) * Je) / ((p - 1) * Je))
        wmin = min(wmin, JG / Je)
    # adversarial random search: perturb the best configuration
    best_a, best_m = random_dist(10)
    best = integrals(best_a, best_m, p, eta)
    best_val = best[2] / best[1]
    for it in range(1500):
        a = np.clip(best_a * np.exp(0.2 * rng.standard_normal(best_a.size)), 1e-3, 1.0)
        m = best_m * np.exp(0.5 * rng.standard_normal(best_m.size))
        if rng.random() < 0.1 and a.size < 60:
            a = np.append(a, rng.uniform(1e-3, 1.0))
            m = np.append(m, rng.exponential(1.0))
        J, Je, JG, Im = integrals(a, m, p, eta)
        if JG / Je < best_val:
            best_val, best_a, best_m = JG / Je, a, m
    worst[p] = (wmin, best_val)
    print(f"p={p:6.1f} eta=1/(2(p-1))  min J_G/J random={wmin:.4f}  adversarial search={best_val:.4f}  (claim >= 0.5)",
          flush=True)
print(f"max relative error of J and of the identity int t^(p-1) phi = (p-1) J: {max_ident_err:.2e}")

# Markov bound for other eta: J_B <= eta (p-1) J
viol = -np.inf
for trial in range(2000):
    p = float(rng.choice([1.3, 2.0, 4.0, 12.0]))
    eta = float(rng.uniform(0.01, 3.0))
    a, m = random_dist(int(rng.integers(1, 30)))
    J, Je, JG, Im = integrals(a, m, p, eta)
    viol = max(viol, (Je - JG) / Je - eta * (p - 1))
print(f"max over 2000 random (p, eta, f) of J_B/J - eta(p-1): {viol:.3e}  (Markov form: must be <= 0)")
