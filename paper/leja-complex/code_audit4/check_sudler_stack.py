"""The sentence after Theorem 8.7 of main.tex: "Under (H), a second construction, with blocks of golden-ratio rotations as
in Proposition 7.5 placed on concentric circles, also shows that CKL_sep(tau;A,C) fails for all tau, A and C."

Ingredients of a proof (Lemma 8.4 with w = (0, 1, e^{2 pi i alpha}, ..., e^{2 pi i (N-1) alpha}), N = F_m):
  (G1) d(w) = min_{1<=d<N} |2 sin(pi d alpha)| >= 4/(3N) (alpha badly approximable), so D/Delta <= 3^{L-1} * 3N/4;
  (G2) I_1(w) = f_alpha(N-1) >= rho^{floor(m/2)} under (H) (Proposition 7.8), a positive power of N;
  (G3) Lemma 8.4(b): I_1(Y_{L,3}(w)) >= (2/3)^{L-1} I_1(w)^L, so I_1(Y)/(D/Delta)^A -> infinity once L log(rho)/(2 log phi) > A.
Here (G1) is checked for N <= 10^6, (G3) by the dynamic program for N = F_m <= 89, L <= 4 (evidence only).
"""
import math

import numpy as np

alpha = (math.sqrt(5) - 1) / 2
d = np.arange(1, 10 ** 6, dtype=np.float64)
gaps = np.abs(2 * np.sin(np.pi * np.mod(d * alpha, 1.0)))
prefmin = np.minimum.accumulate(gaps)
Ns = d + 1  # d(w) for N points uses differences 1..N-1
ratio = prefmin * Ns
print(f"(G1) min over 2 <= N <= 10^6 of N d(w) = {ratio.min():.4f} (>= 4/3 = 1.3333 claimed)")
dist = np.abs(np.mod(d * alpha + 0.5, 1.0) - 0.5)
jd = d * dist
print(f"(G1') min over 1 <= j < 10^6 of j ||j alpha|| = {jd.min():.6f} at j = {int(d[np.argmin(jd)])}; "
      f"min over 2 <= j < 10^6 = {jd[1:].min():.6f} (> 1/3 needed; 1/sqrt5 = {1 / math.sqrt(5):.6f})")


def logI1(y):
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    F = np.full(q + 1, np.inf)
    F[0] = 0.0
    for t in range(1, q + 1):
        lg = np.log(np.abs(y[t] - y[:t]))
        F[t] = np.min(F[:t] + np.cumsum(lg[::-1])[::-1])
    return F[q] - np.sum(np.log(np.abs(y[1:] - y[0])))


F = [1, 2]
while F[-1] < 89:
    F.append(F[-1] + F[-2])
print("(G3) N = F_m, w golden; columns: N, L, log I_1(w), log I_1(Y), Lemma 8.4(b) margin, log I_1(Y)/log(D*/Delta*)")
for N in F[2:]:
    w = [0j] + [np.exp(2j * np.pi * j * alpha) for j in range(N)]
    lw = logI1(w)
    for L in range(1, 5):
        Y = np.array([0j] + [3.0 ** (k - L) * w[t] for k in range(1, L + 1) for t in range(1, N + 1)])
        lY = logI1(Y)
        q = len(Y) - 1
        Dstar = np.abs(Y[1:]).max()
        Dm = np.abs(Y[:q, None] - Y[None, :q])
        Deltastar = Dm[np.triu_indices(q, 1)].min()
        margin = lY - ((L - 1) * math.log(2 / 3) + L * lw)
        expo = lY / math.log(Dstar / Deltastar) if Dstar > Deltastar else float("nan")
        print(f"  N={N:3d} L={L}: {lw:7.3f} {lY:8.3f} {margin:+.2e} {expo:6.3f}")
