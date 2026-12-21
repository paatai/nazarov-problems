# Curated by Paata Ivanisvili
"""Evidence (not proof) for Lemma 2.1 of blind_reconstruction_A.md: log-growth of W - i c0 from |z|<=a to |z|<=b is at most C(a,b) * p,
p = max over real c of the number of zeros of W - i c in the unit disc.  W runs over polynomials of several shapes."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from math import lgamma

rng = np.random.default_rng(7)
a, b = 0.25, 0.75
circ = np.exp(2j * np.pi * np.arange(720) / 720)


def data(asc):
    co = np.asarray(asc, complex)[::-1]
    wa, wb = np.polyval(co, a * circ), np.polyval(co, b * circ)
    M = np.max(np.abs(np.polyval(co, circ)))
    m = np.max(np.abs(wa - np.polyval(co, 0)))
    c_list = np.concatenate([[0.0, co[-1].imag], co[-1].imag + rng.choice([-1, 1], 80) * np.exp(rng.uniform(np.log(m * 1e-2 + 1e-300), np.log(M + 1e-300), 80))])
    p = 1
    for c in c_list:
        q = co.copy(); q[-1] -= 1j * c
        p = max(p, int(np.sum(np.abs(np.roots(q)) < 1)))
    g = max(np.log(np.max(np.abs(wb - 1j * c)) / np.max(np.abs(wa - 1j * c))) for c in c_list)
    return g, p


rows = []
for N in (3, 6, 12, 24, 40):
    k = np.arange(N + 1)
    fam = {
        "monomial+const": lambda: np.concatenate([[1j * rng.normal()], np.zeros(N - 1), [1.0]]),
        "flat random": lambda: rng.normal(size=N + 1) + 1j * rng.normal(size=N + 1),
        "exp(Nz) Taylor": lambda: np.exp(k * np.log(N) - np.array([lgamma(x + 1) for x in k])) * np.exp(1j * k * rng.uniform(0, 2 * np.pi)),
        "steep random": lambda: (rng.normal(size=N + 1) + 1j * rng.normal(size=N + 1)) * 3.0 ** k,
        "real + tiny imaginary": lambda: rng.normal(size=N + 1) * 2.0 ** k + 1e-6j * rng.normal(size=N + 1),
    }
    for name, f in fam.items():
        r = [data(f()) for _ in range(10)]
        rows.append((name, N, max(g / p for g, p in r), max(g for g, p in r), min(p for g, p in r)))
print("family                     N   max growth/p   max growth   min p")
for r in sorted(rows):
    print(f"{r[0]:24s} {r[1]:4d} {r[2]:12.3f} {r[3]:12.2f} {r[4]:7d}")
print("overall max growth/p =", round(max(r[2] for r in rows), 3), "; log(b/a) =", round(np.log(b / a), 3))
