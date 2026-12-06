"""Evidence for constructor_A Theorem 4 (near-arithmetic spectra {jN + xi_j}, 0 <= xi_j <= r).

Q_B(x,y) = prod_{i=1}^r g(x, B^{i-1} y), g(x,y) = 1 + e^{iy} + e^{i(x+2y)}; missing rows j in [0,Y] are filled with tau*e^{ijy}.
f_N(x) = Q_{B,tau}(x, N x) = sum_j c_j e^{i(jN + xi_j)x}.  Compare finite-N arc ratios with
  (a) the exact limit profile phi_{Q_{B,tau}}(x) = (1/2pi) int |Q_{B,tau}(x,y)|^p dy, and (b) phi_g(x)^r.
"""
import itertools
import numpy as np

r, B, tau = 3, 5, 0.01
rows = {}
for eta in itertools.product(range(3), repeat=r):
    j = sum(e * B ** i for i, e in enumerate(eta))
    rows[j] = sum(1 for e in eta if e == 2)
Y = max(rows)
coef = np.array([1.0 if j in rows else tau for j in range(Y + 1)])
xi = np.array([rows.get(j, 0) for j in range(Y + 1)])
print(f"r={r} B={B} tau={tau}: Y={Y}, filled rows={Y + 1 - len(rows)}, xi range=[{xi.min()},{xi.max()}]")

wgrid = np.linspace(0, 2 * np.pi, 20001)[:-1]
cw = np.cos(wgrid)


def phi_g(p, x):
    return np.array([np.mean((1 + 4 * cw ** 2 + 4 * np.cos(xx / 2) * cw) ** (p / 2)) for xx in x])


ygrid = np.linspace(0, 2 * np.pi, 8 * (Y + 1) * 8, endpoint=False)
E = np.exp(1j * np.outer(np.arange(Y + 1), ygrid))  # (Y+1) x ny


def phi_Q(p, x):
    out = []
    for xx in x:
        v = (coef * np.exp(1j * xi * xx)) @ E
        out.append(np.mean(np.abs(v) ** p))
    return np.array(out)


xs = np.linspace(-np.pi, np.pi, 4001)[:-1]
for p in [0.5, 1.0, 1.5]:
    pq = phi_Q(p, xs)
    pg = phi_g(p, xs) ** r
    for N in [400, 2000]:
        freqs = np.arange(Y + 1) * N + xi
        gaps = np.diff(freqs)
        K = 1 << int(np.ceil(np.log2(24 * freqs[-1])))
        x = 2 * np.pi * np.arange(K) / K - np.pi
        f = np.zeros(K, dtype=complex)
        for c, lam in zip(coef, freqs):
            f += c * np.exp(1j * lam * x)
        a = np.abs(f) ** p
        for d in [2.0, 1.0]:
            inJ = np.abs(np.abs(x) - np.pi) <= d / 2
            inJs = np.abs(np.abs(xs) - np.pi) <= d / 2
            print(f"p={p} N={N} gaps in [{gaps.min()},{gaps.max()}] delta={d}: finite={a[inJ].sum()/a.sum():.4f} "
                  f"limit(phi_Q)={pq[inJs].sum()/pq.sum():.4f} phi_g^r={pg[inJs].sum()/pg.sum():.4f} uniform={d/(2*np.pi):.4f}")
