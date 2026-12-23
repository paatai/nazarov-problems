# Curated by Paata Ivanisvili
# Alternating minimisation: E = the 2^{J-m} dyadic intervals of length 2^{-J} on which the current minimiser f is smallest.
# Lambda_0 = {2^k : 1 <= k <= K}. Double precision, so only moderate m.
import numpy as np
rng = np.random.default_rng(0)

def gram(mask, freqs, J):
    # int_E e_{n-m} with E a union of dyadic intervals of length 2^-J, exact via the interval formula
    N = 2 ** J
    a = np.nonzero(mask)[0] / N
    K = len(freqs)
    G = np.zeros((K, K), complex)
    for i in range(K):
        for j in range(K):
            d = freqs[j] - freqs[i]
            if d == 0:
                G[i, j] = len(a) / N
            else:
                G[i, j] = np.sum(np.exp(-2j * np.pi * d * a)) * (1 - np.exp(-2j * np.pi * d / N)) / (2j * np.pi * d)
    return G

def best(mask, freqs, J):
    w, V = np.linalg.eigh(gram(mask, freqs, J))
    return w[0], V[:, 0]

def sub_level(c, freqs, J, count):
    N = 2 ** J
    # average of |f|^2 over each dyadic interval (exact quadratic form)
    s = np.zeros(N)
    for i, n in enumerate(freqs):
        for j, m in enumerate(freqs):
            d = m - n
            coef = np.conj(c[i]) * c[j]
            if d == 0:
                s += coef.real
            else:
                x = np.arange(N) / N
                val = np.exp(2j * np.pi * d * x) * (np.exp(2j * np.pi * d / N) - 1) / (2j * np.pi * d) * N
                s += (coef * val).real
    idx = np.argsort(s)[:count]
    mask = np.zeros(N, bool); mask[idx] = True
    return mask

def run(m, J, K, restarts=6, iters=40):
    freqs = [2 ** k for k in range(1, K + 1)]
    count = 2 ** (J - m)
    best_overall = (1, None)
    for r in range(restarts):
        if r == 0:
            mask = np.zeros(2 ** J, bool); mask[:count] = True          # arc
        elif r == 1:
            mask = np.zeros(2 ** J, bool)
            for t in range(4): mask[t * 2 ** (J - 2): t * 2 ** (J - 2) + count // 4] = True   # periodic
        else:
            mask = np.zeros(2 ** J, bool); mask[rng.choice(2 ** J, count, replace=False)] = True
        lam0, c = best(mask, freqs, J)
        lam = lam0
        for it in range(iters):
            mask2 = sub_level(c, freqs, J, count)
            lam2, c = best(mask2, freqs, J)
            if lam2 >= lam * (1 - 1e-9):
                break
            lam, mask = lam2, mask2
        L = np.log(2 ** (m + 1))
        kind = ["arc", "periodic", "random"][min(r, 2)]
        print(f"m={m} J={J} K={K} start={kind:8s} lam_start/|E|={lam0*2**m:.3e}  after search={lam*2**m:.3e}  "
              f"-log/L^2={-np.log(max(lam*2**m,1e-300))/L**2:.3f}  #components={int(np.sum(np.diff(np.r_[0,mask.astype(int),0])==1))}")
        if lam < best_overall[0]:
            best_overall = (lam, mask.copy())
    return best_overall

if __name__ == "__main__":
    for m, J, K in ((1, 9, 7), (2, 9, 8), (3, 10, 9), (4, 10, 9)):
        run(m, J, K)
