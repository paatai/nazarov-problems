"""I6, evidence only.  Phi(theta) = f(e^theta/(1+e^theta)).

Proof gives the pointwise second-difference bound (I1 with mu = (delta_h + delta_{-h})/2):
  |Phi(t+h) + Phi(t-h) - 2 Phi(t)| <= 2 E_{x}[1 - exp(-N h^2/8)] <= (h^2/4) E_x N,  x = e^t/(1+e^t),
hence Lip(Phi') <= K/4 with K = sup_p E_p N.
(a) FixedN (N = k): Phi'' = Cov_theta(g(S), (S - mu)^2) exactly; compare sup|Phi''| with k/4.
(b) fair-stop Markov factories: Phi'' by central differences; compare with K/4.
(c) the pointwise second-difference inequality for random t, h (also for non-uniform Markov factories).
"""
import numpy as np
from scipy.special import expit
from factories import FixedN, MarkovFactory, random_factory

rng = np.random.default_rng(11)


def main():
    th = np.linspace(-25, 25, 20001)
    worst_a = 0.0
    for trial in range(300):
        k = int(rng.integers(1, 31))
        g = rng.random(k + 1) if rng.random() < 0.5 else (rng.random(k + 1) < 0.5).astype(float)
        fac = FixedN(k, g)
        q = expit(th)
        B = fac.binom_pmf(q)
        S = np.arange(k + 1)[None, :]
        mu = k * q[:, None]
        Z = (S - mu) ** 2
        phi2 = (B * g[None, :] * Z).sum(1) - (B * g[None, :]).sum(1) * (B * Z).sum(1)
        worst_a = max(worst_a, np.abs(phi2).max() / (k / 4))
    print(f"(a) FixedN, 300 random (k<=30, g): max sup|Phi''| / (K/4) = {worst_a:.4f}  (I6 proof: <= 1)")

    worst_b = 0.0
    hh = 1e-3
    th2 = np.linspace(-20, 20, 8001)
    for trial in range(200):
        fac = MarkovFactory(int(rng.integers(1, 7)), rng, fair_stop=True)
        K = float(fac.EN(expit(np.linspace(-30, 30, 6001))).max())
        Phi = lambda t: fac.f(expit(t))
        d2 = (Phi(th2 + hh) - 2 * Phi(th2) + Phi(th2 - hh)) / hh**2
        worst_b = max(worst_b, np.abs(d2).max() / (K / 4))
    print(f"(b) fair-stop Markov, 200 random: max sup|Phi''| / (K/4) = {worst_b:.4f}  (I6 proof: <= 1)")

    viol, worst_c, n = 0, 0.0, 0
    for trial in range(200):
        fac, name = random_factory(rng, kind=rng.choice(["markov", "markov_fair", "fixed"]))
        for _ in range(20):
            t = rng.uniform(-4, 4)
            h = 10 ** rng.uniform(-2, 1.3)
            x = expit(t)
            P, tail = fac.joint_law(x)
            if tail > 1e-12:
                continue
            pN = P.sum(axis=(1, 2))
            ks = np.arange(len(pN))
            sharp = 2 * float((pN * (1 - np.exp(-ks * h * h / 8))).sum())
            EN = float((ks * pN).sum())
            lhs = abs(fac.f(expit(t + h))[0] + fac.f(expit(t - h))[0] - 2 * fac.f(x)[0])
            n += 1
            if lhs > sharp + 1e-12 or sharp > h * h * EN / 4 + 1e-12:
                viol += 1
            if sharp > 1e-14:
                worst_c = max(worst_c, lhs / sharp)
    print(f"(c) {n} random (factory, t, h): violations of |D^2_h Phi| <= 2E[1-e^(-N h^2/8)] <= h^2 E N/4: {viol};"
          f" max ratio to the sharp bound = {worst_c:.4f}")


if __name__ == "__main__":
    main()
