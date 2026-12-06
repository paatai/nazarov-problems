"""Exploratory (non-rigorous) value iteration for the Bellman function B.

B(x) = sup_tau [B(X(x,-tau)) + B(X(x,tau))]/2,  X(x,t) = (x+t)/sqrt(1-t^2),
B = 1 on (-inf,0].  Floating point only; used to understand the structure.
"""
import numpy as np
from scipy.special import erfc

SQ2PI = np.sqrt(2 * np.pi)


def Phi(x):
    return np.sqrt(np.pi / 2) * erfc(x / np.sqrt(2))


def M(a, b):
    return (a + b) / np.sqrt(4 + (a - b) ** 2)


def bridge(n):
    """A on t = k/2^n, k=0..2^(n-1)."""
    K = 2 ** (n - 1)
    A = np.zeros(K + 1)
    A[K] = 1.0
    step = K
    while step > 1:
        half = step // 2
        A[half::step] = M(A[0:-1:step], A[step::step])
        step = half
    t = np.arange(K + 1) / 2.0 ** n
    return t, A


def value_iteration(h=2e-3, xmax=7.0, ntau=3000, iters=200, fixed01=True, verbose=True):
    x = np.arange(0, xmax + h / 2, h)
    t, A = bridge(22)
    B01 = 1 - np.interp(np.minimum(x, 1.0), A, t)
    B = np.where(x <= 1.0, B01, 0.0)
    # tau grid, denser near 0
    s = np.linspace(0, 1, ntau + 2)[1:-1]
    tau = s ** 2 * 0.9999
    c = 1.25
    sq = np.sqrt(1 - tau ** 2)
    for it in range(iters):
        def Bf(y):
            out = np.interp(y, x, B, left=1.0, right=np.nan)
            big = y > xmax
            out[big] = c * Phi(y[big])
            out[y <= 0] = 1.0
            return out
        newB = B.copy()
        best_tau = np.zeros_like(x)
        for i in range(1, len(x)):
            xi = x[i]
            if fixed01 and xi <= 1.0:
                continue
            xm = (xi - tau) / sq
            xp = (xi + tau) / sq
            vals = 0.5 * (Bf(xm) + Bf(xp))
            j = np.argmax(vals)
            if vals[j] > newB[i]:
                newB[i] = vals[j]
            best_tau[i] = tau[j]
        diff = np.max(np.abs(newB - B))
        B = newB
        i3 = np.searchsorted(x, np.sqrt(3))
        c = np.max(B[: len(x) - 5] / Phi(x[: len(x) - 5]))
        if verbose and (it % 10 == 0 or diff < 1e-12):
            print(it, diff, c, flush=True)
        if diff < 1e-13:
            break
    return x, B, best_tau, c


if __name__ == "__main__":
    x, B, bt, c = value_iteration()
    np.save("/tmp/vi_x.npy", x)
    np.save("/tmp/vi_B.npy", B)
    np.save("/tmp/vi_tau.npy", bt)
    r = B / Phi(x)
    for xv in [1.0, 1.1, 1.2, 1.3, 1.4, 1.414, 1.5, 1.6, 1.7, 1.732, 1.8, 2.0, 2.5, 3.0]:
        i = np.searchsorted(x, xv)
        xi = x[i]
        tau = bt[i]
        print(f"x={xi:.4f} B={B[i]:.8f} B/Phi={r[i]:.8f} tau*={tau:.5f} x-={(xi-tau)/np.sqrt(1-tau**2):.5f} x+={(xi+tau)/np.sqrt(1-tau**2):.5f}")
    print("c estimate", c)
