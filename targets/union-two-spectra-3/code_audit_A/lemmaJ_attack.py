# Curated by Paata Ivanisvili
# Hostile audit A of N132: adversarial test of Lemma J (Jensen + two-constants + smooth means).
# For E (measure m) and eps > 0 let
#   A(eps,E) = min { eps^{-1} int_E |H|^2 + int |H|^2 : H^(0) = 1, negative frequencies of H in D given dyadic intervals (-2W,-W] }.
# Lemma J says: inf over E and over the positions of the D intervals tends to infinity as eps -> 0 (D, m fixed).
# If all negative frequencies are allowed the infimum stays <= 1/(1-m).  For D = 0 Szego's theorem gives A = (1+1/eps)^m for EVERY E
# (used as a test of the code).  The set E is chosen by an adversary: alternate between the minimiser H and E := {the m*n points with
# smallest |H|}, from many random starting sets (coarse, fine, multi-scale, periodic).
import sys
import numpy as np
from scipy.linalg import cho_factor, cho_solve

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def minimise(E, eps, freqs, n):
    """A(eps,E) for E = union of the cells [j/n,(j+1)/n) with E_j = 1 (exact integrals over the cells, no aliasing);
    returns A and the means of |H|^2 over the cells"""
    w = 1.0 + E / eps
    kmax = int(freqs.max() - freqs.min())
    ks = np.arange(-kmax, kmax + 1)
    cell = np.where(ks == 0, 1.0, (1 - np.exp(-2j * np.pi * ks / n)) / np.where(ks == 0, 1, 2j * np.pi * ks / n))
    what = (np.fft.fft(w) / n)[ks % n] * cell      # int w e(-kx) dx
    G = what[(freqs[:, None] - freqs[None, :]) + kmax]
    j0 = int(np.where(freqs == 0)[0][0])
    b = np.zeros(len(freqs), complex); b[j0] = 1
    sol = cho_solve(cho_factor(G, lower=True), b)
    A = 1.0 / sol[j0].real
    c = np.zeros(kmax + 1, complex); c[freqs - freqs.min()] = sol * A
    m2 = 2 * len(c)
    ac = np.fft.ifft(np.abs(np.fft.fft(c, m2)) ** 2)     # autocorrelation = Fourier coefficients of |H|^2
    u = ac[ks % m2]
    fold = np.zeros(n, complex)
    np.add.at(fold, ks % n, u * np.conj(cell))
    return A, (np.fft.ifft(fold) * n).real

def start(n, M):
    kind = rng.integers(0, 4)
    if kind == 0:
        s = rng.random(n)
    elif kind == 1:                                # coarse blocks
        b = 2 ** rng.integers(1, int(np.log2(n)) - 1); s = np.repeat(rng.random(n // b), b) + 1e-6 * rng.random(n)
    elif kind == 2:                                # periodic
        q = 2 ** rng.integers(1, int(np.log2(n)) - 2); s = np.tile(rng.random(n // q), q) + 1e-6 * rng.random(n)
    else:                                          # multi-scale random trigonometric sum
        x = np.arange(n) / n; s = sum(np.cos(2 * np.pi * (2 ** j * x + rng.random())) * rng.random() for j in range(int(np.log2(n)) - 1))
    E = np.zeros(n); E[np.argsort(s, kind="stable")[:M]] = 1
    return E

def attack(n, m, eps, Ws, starts, iters=40, K=None):
    K = K or n
    M = int(round(m * n))
    fr = list(range(0, K))
    for W in Ws:
        fr += [-k for k in range(W, 2 * W)]
    fr = np.array(sorted(set(fr)))
    best = np.inf
    for _ in range(starts):
        E = start(n, M); old = np.inf
        for _ in range(iters):
            A, h = minimise(E, eps, fr, n)
            if A > old * (1 - 1e-6):
                break
            old = A
            E = np.zeros(n); E[np.argsort(h, kind="stable")[:M]] = 1
        best = min(best, old)
    return best

if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    m = 0.5
    print("m =", m, "; entries: smallest A(eps,E) found; growth as eps -> 0 is what Lemma J asserts")
    for n in (128, 256):
        print("n =", n)
        for name, sets in (("D=0", [[]]),
                           ("D=1", [[1], [2], [4], [8], [16]]),
                           ("D=2", [[1, 2], [1, 8], [2, 4], [2, 16], [4, 8]]),
                           ("D=3", [[1, 2, 4], [1, 4, 16], [2, 4, 8]]),
                           ("all k<0", [[1, 2, 4, 8, 16, 32, 64]])):
            row = []
            for eps in (1e-1, 1e-2, 1e-3, 1e-4, 1e-6, 1e-8):
                row.append(min(attack(n, m, eps, Ws, 12) for Ws in sets))
            print("  %-8s" % name, "  ".join("%9.3g" % r for r in row),
                  ("   Szego (1+1/eps)^m: " + "  ".join("%9.3g" % ((1 + 1 / e) ** m) for e in (1e-1, 1e-2, 1e-3, 1e-4, 1e-6, 1e-8))) if name == "D=0" else "")
            sys.stdout.flush()
