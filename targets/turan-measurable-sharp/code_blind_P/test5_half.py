# Curated by Paata Ivanisvili
# Test 5: the stronger form  sup_I|p| <= (1/2)(4|I|/|E|)^N sup_E|p|  (Theorem P+), i.e.
#   Rplus := sup_c m(c)/(L (c/2)^{1/N}) <= 4,  and on the full circle
#   max|P| <= (1/2)(2/sin(e/4))^N sup_F|P|,  e=|F|   (Proposition C of the report).
import numpy as np
rng = np.random.default_rng(5)
def vals(phi, r, T, n):
    t = (np.arange(n) + .5) * (T / n); v = np.zeros(n)
    for a, b in zip(phi, r): v += .5*np.log((1-b)**2 + 4*b*np.sin((t-a)/2)**2 + 1e-300)
    v = np.sort(v - v.max()); return v, (np.arange(1, n+1) - 1.0)/n     # j-1: number of grid cells surely inside (conservative)
n = 40000; k0 = 300
print("L        " + " ".join(f"N={N:<5d}" for N in (1, 2, 3, 4, 6, 9)))
allmax = 0
for L in (.02, 1, 2, 2*np.pi/3, 2.3, 3, 4.2, 6.2832, 6.3, 6.5, 8, 12.6, 19):
    row = []
    for N in (1, 2, 3, 4, 6, 9):
        best = 0
        for it in range(60):
            w = L*10**rng.uniform(-1.6, 0); ch = (1 - np.cos(np.pi*(np.arange(N)+.5)/N))/2
            pos = [0, L-w, (L-w)*rng.random()][it % 3]; phi = pos + w*ch + (it % 2)*w*.1*rng.normal(0, 1, N)
            if it % 5 == 4: phi = rng.uniform(0, 2*np.pi, N)
            r = np.exp(.05*rng.normal(0, 1, N)*w) if it % 7 == 6 else np.ones(N)
            v, q = vals(phi, r, L, n); best = max(best, np.exp(np.max(np.log(q[k0:]) - (v[k0:] - np.log(2))/N)))
        row.append(best); allmax = max(allmax, best)
    print(f"{L:8.4f} " + " ".join(f"{x:7.4f}" for x in row), flush=True)
print("max Rplus =", allmax, "(bound 4)")
worst = -9
for it in range(3000):
    N = rng.integers(1, 10); w = 2*np.pi*10**rng.uniform(-1.5, 0); ch = (1 - np.cos(np.pi*(np.arange(N)+.5)/N))/2
    phi = w*ch + rng.choice([0, .02, .2])*w*rng.normal(0, 1, N) if it % 3 else rng.uniform(0, 2*np.pi, N)
    v, q = vals(phi, np.ones(N), 2*np.pi, 8000); e = 2*np.pi*q[80:]; c = v[80:]
    worst = max(worst, np.max(-c - N*np.log(2/np.sin(e/4)) + np.log(2)))
print("circle: max of log(max|P|/sup_F|P|) - log((1/2)(2/sin(e/4))^N) =", worst)
