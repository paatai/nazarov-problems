"""Random measures N close to the generating measure of the cube (evidence only).
For a solution K the function D(x) = integral of m dN^4 equals (3/16)(8|K|-c)h_K(x) by formula C2.  Near the cube h_K(e_i) is close to 1
and h_K(+-1,+-1,+-1) is close to 3.  So for a solution that is not a prism 3*min_i D(e_i)/average D(signs) would have to be close to 1."""
import numpy as np
from itertools import product
rng = np.random.default_rng(5)
def D(V, w, X):
    n = len(V); out = np.zeros(len(X)); DET = np.einsum('ai,bj,ck,ijk->abc', V, V, V, eps); XV = X @ V.T
    W3 = w[:, None, None] * w[None, :, None] * w[None, None, :]
    for x in range(len(X)):
        s = 0
        for a in range(n):
            q1 = XV[x, a] * DET; q2 = -XV[x][:, None, None] * DET[a][None, :, :]; q3 = XV[x][None, :, None] * DET[a][:, None, :]; q4 = -XV[x][None, None, :] * DET[a][:, :, None]
            Q = np.stack([q1, q2, q3, q4]); pos = (Q > 1e-14).sum(0); neg = (Q < -1e-14).sum(0)
            s += w[a] * np.sum(W3 * np.where((pos == 2) & (neg == 2), np.abs(Q).min(0), 0))
        out[x] = s
    return out
eps = np.zeros((3, 3, 3)); eps[0, 1, 2] = eps[1, 2, 0] = eps[2, 0, 1] = 1; eps[0, 2, 1] = eps[2, 1, 0] = eps[1, 0, 2] = -1
sig = np.array([[1, a, b] for a, b in product((1, -1), repeat=2)], float); X = np.r_[np.eye(3), sig]
best = 0
for trial in range(400):
    T = 10 ** rng.uniform(-3, -.5, size=(3, 3)) * (rng.random((3, 3)) < .8); k = 4; V = []; w = []
    heavy = rng.random() < .5
    for i in range(3):
        r = rng.normal(size=(k, 3)) * T[i]
        if heavy: r = r * (rng.random((k, 3)) < .5) * 3
        ww = rng.random(k) + .2; ww /= ww.sum(); r -= ww @ r; r[:, i] = 1; r = np.clip(r, -1, 1); V.append(r); w.append(ww)
    V = np.concatenate(V); w = np.concatenate(w); d = D(V, w, X)
    if d.max() > 0:
        q = 3 * d[:3].min() / d[3:].mean()
        if q > best: best = q; print('trial', trial, '3 min D(e_i)/average D(signs) = %.3f' % q)
print('largest quotient in 400 trials: %.3f' % best)
