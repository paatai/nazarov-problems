# Curated by Paata Ivanisvili
# Illustration for Part A: the Salie example of A5 on F_q^2 (zero on about half of the group) and its lift to the
# connected group T^2 (same frequencies, taken as integers; R <= 2 there as well).  For the lift the smallest possible
# value of int_E |f|^2 / ||f||^2 over sets E of measure m is computed from the distribution of |f| on random points.
import numpy as np
rng = np.random.default_rng(5)

def legendre(q):
    chi = -np.ones(q, dtype=int)
    chi[0] = 0
    for a in range(1, q):
        chi[a * a % q] = 1
    return chi

for q in [31, 61, 101, 211, 401]:
    chi = legendre(q)
    x = np.arange(1, q)
    inv = np.array([pow(int(a), -1, q) for a in x])
    pairs = {}
    if q < 300:
        for i in range(q - 1):
            for j in range(q - 1):
                if i != j:
                    key = (x[i] - x[j], inv[i] - inv[j])
                    pairs[key] = pairs.get(key, 0) + 1
    R = max(pairs.values()) if pairs else -1
    th = rng.uniform(size=(40000, 2))
    val = np.zeros(len(th), dtype=complex)
    for b in range(0, len(th), 4000):
        ph = np.exp(2j * np.pi * (np.outer(th[b:b + 4000, 0], x) + np.outer(th[b:b + 4000, 1], inv)))
        val[b:b + 4000] = ph @ chi[x] / np.sqrt(q - 1)
    w = np.sort(np.abs(val) ** 2)
    out = ["m=%.2f: %.4f" % (m, w[: int(m * len(w))].sum() / len(w)) for m in (0.1, 0.25, 0.5)]
    print("q=%d R(lift)=%d  min over |E|=m of int_E|f|^2/||f||^2:  %s   (complex Gaussian, m=0.5: 0.1534)" % (q, R, "  ".join(out)))
