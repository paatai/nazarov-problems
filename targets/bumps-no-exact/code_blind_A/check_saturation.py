# Curated by Paata Ivanisvili
"""Written AFTER constructor_A.md was opened.  Constructor, n = 1: is sup P_Q(mu)P_Q(nu) over intervals of
side about 4^-k saturated in k (Lemma 2 of constructor_A.md) or does it grow?  For every generation k the same
family of intervals, scaled to the construction intervals, is used.  No proof depends on this program."""
import numpy as np

KM = 13


def left_ends(k):
    a = np.zeros(1)
    for i in range(1, k + 1):
        a = np.concatenate([a, a + 3.0 * 4.0 ** (-i)])
    return np.sort(a)


LE = [left_ends(k) for k in range(KM + 1)]
mu = LE[KM] + 0.5 * 4.0 ** (-KM)
wm = np.full(len(mu), 2.0 ** (-KM))
# mu-integrals by blocks: far blocks are replaced by nothing, all atoms are used
z = np.concatenate([LE[k] + 1.5 * 4.0 ** (-k - 1) for k in range(KM)])
wn = np.concatenate([np.full(2 ** k, 8.0 ** (-k)) for k in range(KM)])
shifts = np.linspace(-1.0, 1.0, 21)
sizes = np.geomspace(0.05, 1.0, 9)
print("k : max over the scaled family of P_Q(mu)P_Q(nu)   (max over 6 construction intervals of generation k)")
prev = None
for k in range(0, 9):
    idx = np.unique(np.linspace(0, 2 ** k - 1, min(6, 2 ** k)).astype(int))
    best = 0.0
    for a in LE[k][idx]:
        for sz in sizes:
            l = sz * 4.0 ** (-k)
            for sh in shifts:
                c = a + (0.5 + 0.5 * sh) * 4.0 ** (-k)
                Pm = l * np.sum(wm * (l + np.abs(mu - c)) ** -2.0)
                Pn = l * np.sum(wn * (l + np.abs(z - c)) ** -2.0)
                best = max(best, Pm * Pn)
    print(k, ":", round(float(best), 3), "" if prev is None else f"  increment {best - prev:+.3f}")
    prev = best
