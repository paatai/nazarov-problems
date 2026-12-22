# Curated by Paata Ivanisvili
# Smallest eigenvalue of the Gram matrix (int_I e((l_j-l_k)t) dt) for dyadic chains theta_i + {2^i,...,2^(i+1)-2}, i=1..m. Floating point.
import numpy as np, sys
def twists(theta, imax):
    pts = []
    for i in range(1, imax + 1):
        base = np.arange(2 ** i, 2 ** (i + 1) - 1)
        pts.append(base + theta(i))
    return np.concatenate(pts)
def mineig(lam, L):
    d = lam[:, None] - lam[None, :]
    G = L * np.sinc(L * d)
    return np.linalg.eigvalsh(G)[0]
for name, th in [('0.3i mod 1', lambda i: (0.3 * i) % 1), ('alternating 0,0.3', lambda i: 0.3 * (i % 2)),
                 ('alternating 0,0.45', lambda i: 0.45 * (i % 2)), ('alternating 0,0.5', lambda i: 0.5 * (i % 2)),
                 ('0.5i mod 1 (=alt 0.5)', lambda i: (0.5 * i) % 1), ('integer', lambda i: 0.0)]:
    print(name, ' '.join(f"i<={m}:{mineig(twists(th, m), 1.0):.4f}" for m in [4, 6, 8, 10]), flush=True)
