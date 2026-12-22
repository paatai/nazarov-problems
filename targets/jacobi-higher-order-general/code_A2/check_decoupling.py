# Curated by Paata Ivanisvili
# Check (evidence only) of Lemma 8: the part r of dj with frequencies near 0 and pi decouples from Gamma(alpha).
# alpha = waves at the zeros (amplitude eps for multiplicity 4, eps^{3/2} for multiplicity 2, length 1/eps), r of size eps^3.
# Printed: [H_A(Gamma(alpha)+r) - H_A(Gamma(alpha)) - Q_A(r)] / eps^5, which should tend to 0, and the sizes of the parts.
import numpy as np
from numpy.polynomial import polynomial as P
exec(open("check_circle.py").read().split("# ---- (2)")[1].split("A = P.polymul")[0])
bump = lambda t: np.where(np.abs(t) < 1, np.exp(1 - 1 / np.maximum(1e-300, 1 - np.minimum(t ** 2, 1 - 1e-12))), 0.0)
def QA(r, A):
    M = 1 << 14; R = np.fft.fft(r, M); f = 2 * np.pi * np.arange(M) / M
    return 0.5 * np.mean(P.polyval(2 * np.cos(f), A) * np.abs(R) ** 2)
def test(data, A):                                     # data: list of (x0, multiplicity, zeta)
    for eps in (0.08, 0.04, 0.02, 0.01):
        L = int(1 / eps) + 2; L += L % 2; n = np.arange(-L, L); al = np.zeros(2 * L)
        for x0, mu, z in data:
            t = np.arccos(x0 / 2); al += (eps if mu == 4 else eps ** 1.5) * bump(eps * n) * 2 * (z * np.exp(1j * t * n)).real
        x = Gamma(al); j = np.arange(len(x)) - L
        r = eps ** 3 * (3.0 * bump(eps * j + 0.2) * (eps * j - 0.1) + (-1.0) ** j * 2.0 * bump(eps * j - 0.3))
        hx, h0, q = H_A(x + r, A, pad=len(A) + 4), H_A(x, A, pad=len(A) + 4), QA(r, A)
        print(f"  eps={eps}: H_A(Gamma)/eps^5 = {h0/eps**5:.4f}  Q_A(r)/eps^5 = {q/eps**5:.4f}  cross/eps^5 = {(hx-h0-q)/eps**5:.5f}")
print("A = (x-1.1)^4"); test([(1.1, 4, 0.5 + 0.2j)], P.polypow([-1.1, 1], 4))
print("A = (x-1.1)^4 (x+1.1)^2"); test([(1.1, 4, 0.5 + 0.2j), (-1.1, 2, 0.4 - 0.5j)], P.polymul(P.polypow([-1.1, 1], 4), P.polypow([1.1, 1], 2)))
print("A = (x-1)^4 (x+1)^4 (three-wave resonance 3*pi/3 = pi)"); test([(1.0, 4, 0.5 + 0.2j), (-1.0, 4, 0.3 - 0.4j)], P.polymul(P.polypow([-1, 1], 4), P.polypow([1, 1], 4)))
