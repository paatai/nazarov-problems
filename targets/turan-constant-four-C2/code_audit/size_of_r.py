# Curated by Paata Ivanisvili
# Hostile audit: rough size of r(delta,b) that the proof of Theorem H gives (constants of the text, C_1 and C_2 estimated from its proofs). Orientation only.
import numpy as np
C0 = 1.2784645427610738; L2 = np.log(2)
C1 = (2 / np.pi) * (np.log(21) + np.log(4 * np.e)) + sum((8 / np.pi) * 2. ** -k * (np.log(21) + np.log(4 * np.e) + k * L2) for k in range(1, 60)); C2 = 10.
def Psi(r): a = np.geomspace(1e-14, 1, 4000); return np.min((1 + 2 * np.sqrt(a)) / (1 - 2 / np.pi * np.sqrt(a)) * np.log(2 + 2 * C1 / (a * r)))
def size(d, b):
    best = None
    for th in np.linspace(.05, .95, 19):            # share of eta0=b-C0 used for Lemma 3.3 (eta1), the rest (eta2) for the average
        e0 = b - C0; e1 = th * e0; e2 = e0 - e1
        rho = 4.
        while 8 * (np.log(4 * np.e) + 1 + 2 * np.log(1 + rho)) / (rho - 1) + 1.3 * np.log(1 + 1 / rho) > e1 / 2: rho *= 1.3
        r0 = .1
        while C2 * r0 * np.log(2 / (d * r0)) > e1 / 4: r0 /= 1.5
        eps = e1 / 4 / (4 * rho / (rho - 1) + 1.5 * rho / np.pi)
        K = 1.
        while Psi(K) / d > b - e2 and K < 1e30: K *= 1.5
        C5 = Psi(eps) / d; lx = C5 * np.log(K / eps) / e2
        if best is None or lx < best[0]: best = (lx, r0, eps, K, C5, rho)
    lx, r0, eps, K, C5, rho = best
    return "log10(1/r) = %.3g   (rho=%.2g, r0=%.1g, eps=%.1g, K=%.1g, C5=%.3g)" % ((lx + np.log(2 / r0)) / np.log(10), rho, r0, eps, K, C5)
print("C_1 = %.1f" % C1)
for d, b, nm in ((.9, np.log(3.6), "H1 with 3.6"), (.9, np.log(4), "H1 with 4"), (.55, np.log(3.6), "H2 with 3.6"), (.55, np.log(4), "H2 with 4")): print("%-12s delta=%.2f: %s" % (nm, d, size(d, b)))
