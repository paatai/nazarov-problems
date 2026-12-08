"""Re-review of version 2, revision 1: the new explanatory clause of Section 13.2(d).

Claim: for the normalized length measure on an interval of length L, the ratio
median_t Y(t) / (|nu|^2 L^{-s}) equals ((1/4)^{2-s}+(3/4)^{2-s}-1)/((s-1)(2-s)) (19.3 at s = 1.95);
1500 equally spaced atoms give only 5.9, because for s close to 2 most of the value comes from pairs at
distance less than the spacing delta = L/1500 of the atoms.
Independent of code/cut_lemma_tests.py.  L = 1, nu of total mass 1.
"""
import numpy as np
from scipy import integrate

s, N = 1.95, 1500
delta = 1.0 / N


def Y_cont(t):
    return (t ** (2 - s) + (1 - t) ** (2 - s) - 1) / ((s - 1) * (2 - s))


# Y_cont increases on [0,1/2] and is symmetric, so its Lebesgue median over [0,1] is Y_cont(1/4).
med_cont = Y_cont(0.25)
grid = np.linspace(0, 1, 400001)[1:-1]
med_grid = np.median(Y_cont(grid))


def close_part(t, d):
    # pairs x <= t < y with y - x < d, for the length measure on [0,1]; u = t - x, v = y - t
    f = lambda v, u: (u + v) ** (-s)
    val, err = integrate.dblquad(f, 0, min(t, d), 0, lambda u: min(1 - t, d - u), epsabs=1e-12, epsrel=1e-10)
    return val


close_formula = delta ** (2 - s) / (2 - s)
close_num = close_part(0.25, delta)

# 1500 equally spaced atoms at (i + 1/2)/N with mass 1/N; Y is constant between consecutive atoms.
m = np.arange(1, N)
w = (m * delta) ** (-s) / N ** 2
Y_atoms = np.empty(N - 1)
for k in range(N - 1):
    # pairs i <= k < j with j - i = m: count = min(m, k + 1, N - 1 - k, N - m)
    cnt = np.minimum.reduce([m, np.full_like(m, k + 1), np.full_like(m, N - 1 - k), N - m])
    Y_atoms[k] = (cnt * w).sum()
# Lebesgue median over [0,1]: N-1 pieces of length delta with values Y_atoms, plus two end pieces of length delta/2 with Y = 0
vals = np.concatenate([Y_atoms, [0.0, 0.0]])
lens = np.concatenate([np.full(N - 1, delta), [delta / 2, delta / 2]])
o = np.argsort(vals)
c = np.cumsum(lens[o])
med_atoms = vals[o][np.searchsorted(c, 0.5 - 1e-15)]

print(f"s = {s}, N = {N}, delta = L/{N}")
print(f"length measure: median ratio (formula, Y(1/4))  = {med_cont:.4f}")
print(f"length measure: median ratio (grid median)      = {med_grid:.4f}")
print(f"pairs at distance < delta, at t = L/4: formula (delta/L)^(2-s)/(2-s) = {close_formula:.4f}, "
      f"numerical = {close_num:.4f}  ({100 * close_formula / med_cont:.1f}% of {med_cont:.2f})")
print(f"pairs at distance >= delta, at t = L/4 (length measure) = {med_cont - close_formula:.4f}")
print(f"1500 equally spaced atoms: median ratio = {med_atoms:.4f}  (code/cut_lemma_tests_output.txt: 5.8653)")
for s2 in (1.5, 1.8, 1.95, 1.99):
    fr = (delta ** (2 - s2) / (2 - s2)) / ((0.25 ** (2 - s2) + 0.75 ** (2 - s2) - 1) / ((s2 - 1) * (2 - s2)))
    print(f"  s = {s2}: fraction of the length-measure median from pairs closer than L/1500 = {fr:.3f}")
