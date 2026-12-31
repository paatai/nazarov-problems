# Curated by Paata Ivanisvili
# Audit test 9 (Remark 2 of constructor_A.md): is there a sum with |p(R)| > rho^{n-1} sup_{[-1,1]}|p| ?
# Sup-norm version for real frequencies in clusters: p(t) = sum_m e^{i L_m t} P_m(t), deg P_m = n_m-1, sum n_m = n
# (limits of exponential sums of order n).  For fixed L_m a linear program (16-gon instead of the disc) gives a candidate;
# its true ratio is then evaluated on a fine grid, so every printed value is a genuine lower bound for M_n (floating point,
# grid error < 1e-3).  The L_m are optimised by random search and Nelder-Mead.
import math
import sys
import numpy as np
from scipy.optimize import linprog, minimize

print("Curated by Paata Ivanisvili")
print("Audit test 9: sup-norm search near R = 1 (lower bounds for M_n, floating point)")
rng = np.random.default_rng(9)
KD = 16
dirs = np.exp(2j * np.pi * np.arange(KD) / KD)


def basis(t, part, L):
    cols = []
    x = np.arccos(np.clip(t, -1, 1))
    for nm, l in zip(part, L):
        e = np.exp(1j * l * (t - 1))
        for k in range(nm):
            tk = np.where(np.abs(t) <= 1, np.cos(k * x), np.cosh(k * np.arccosh(np.maximum(np.abs(t), 1))))
            cols.append(tk * e)
    return np.array(cols).T


def ratio(part, L, R):
    n = sum(part)
    top = max(abs(l) for l in L) + n
    m = int(min(1200, max(80, 6 * top)))
    # grid denser at the ends, where the polynomials oscillate fast, plus a uniform grid for the high frequencies
    g = np.concatenate([np.cos(np.pi * np.arange(6 * n + 1) / (6 * n)), np.linspace(-1, 1, m)])
    B = basis(g, part, L)
    b = basis(np.array([R]), part, L)[0]
    A = np.concatenate([np.hstack([(np.conj(d) * B).real, -(np.conj(d) * B).imag]) for d in dirs])
    c = -np.concatenate([b.real, -b.imag])
    r = linprog(c, A_ub=A, b_ub=np.ones(A.shape[0]), bounds=(None, None), method='highs')
    if r.status != 0:
        return 0.0
    z = r.x[:n] + 1j * r.x[n:]
    f = np.concatenate([np.linspace(-1, 1, 20001), 1 - np.linspace(0, 1, 4001) ** 2 * 0.05])
    return abs(b @ z) / np.max(np.abs(basis(f, part, L) @ z))


for n in (3, 5, 8):
    for c in (0.05, 0.3, 1.0, 3.0):
        R = 1 + c / n ** 2
        rho = math.exp((n - 1) * math.acosh(R))
        T = math.cosh((n - 1) * math.acosh(R))
        best = (0, None, None)
        parts = [(n - 1, 1), (n - 2, 1, 1), (n - (n // 2), n // 2)] if n > 3 else [(2, 1), (1, 1, 1)]
        for part in parts:
            k = len(part) - 1
            cand = []
            for _ in range(10 if n < 8 else 7):
                L = np.concatenate([[0.0], np.sort(10 ** rng.uniform(0.3, 1.0, size=k) * n)])
                cand.append((ratio(part, L, R), L))
            cand.sort(key=lambda q: -q[0])
            L0 = cand[0][1]
            r = minimize(lambda x: -ratio(part, np.concatenate([[0.0], x]), R), L0[1:], method='Nelder-Mead',
                         options=dict(maxiter=25, xatol=1e-2, fatol=1e-5))
            if -r.fun > best[0]:
                best = (-r.fun, part, r.x)
        print("n=%d R=1+%g/n^2: best |p(R)|/sup|p| = %.4f (clusters %s at 0, %s);  T_{n-1}(R)=%.4f, rho^{n-1}=%.4f;  best/T=%.3f, best/rho^{n-1}=%.3f"
              % (n, c, best[0], best[1], np.round(best[2], 1), T, rho, best[0] / T, best[0] / rho))
        sys.stdout.flush()
