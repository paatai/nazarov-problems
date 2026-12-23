# Curated by Paata Ivanisvili
# Hostile audit A, N080.  Lemma 2 (dimension of the bad subspace) in finite models: number of eigenvalues
# of T_E below mu(E)/2 against log(6/mu(E)), for atoms, pair events, sublevel sets, random and Cantor sets.
import numpy as np, math, itertools
from check_main_inequality import Model, search, binom_starts
rng = np.random.default_rng(3)
worst = 0
rows = []
def report(name, mod, mask):
    global worst
    nu = np.count_nonzero(mask)/mask.size
    if nu == 0: return
    K = mod.TE(mask); ev = np.linalg.eigvalsh(K)
    d = int(np.count_nonzero(ev < nu/2-1e-12))
    r = d/math.log(6/nu)
    worst = max(worst, r); rows.append((name, nu, d, r))

for S in ([*range(10)], [2**j for j in range(10)], [0, 1, 2, 3, 4, 500, 501, 502, 503, 504]):
    m = 512 if max(S) < 600 else 2048
    mod = Model(S, m); P = mod.P; N = mod.N; T = np.arange(m)
    for s in range(1, N+1):                                          # atoms x arcs
        ev = (P[:, :s] == 1).all(axis=1)
        for l in (1, 8, 64, m):
            report(f'atom s={s}', mod, ev[:, None] & (T[None, :] < l))
    for s in range(1, N//2+1):                                       # xi_{2j}=xi_{2j+1}
        ev = np.ones(len(P), bool)
        for j in range(s): ev &= P[:, 2*j] == P[:, 2*j+1]
        for l in (8, 64, m//4, m//2):
            report(f'pairs s={s}', mod, ev[:, None] & (((T+l//2) % m)[None, :] < l))
    for e in (1, 2, 4, 6, 8, 10):                                    # adversarial sublevel sets
        nu, mask = search(mod, 2.0**-e, binom_starts(N)[:8]+[rng.normal(size=N) for _ in range(2)], iters=25)
        report(f'search 2^-{e}', mod, mask)
    for _ in range(40):                                              # random events x random / Cantor sections
        p = 2.0**(-rng.uniform(0, 8)); ev = rng.random(len(P)) < p
        G = np.ones(m, bool); q = 1
        for _ in range(4):
            q *= int(rng.integers(2, 6)); G &= (T*q/m+rng.random()) % 1.0 > 0.3
        if ev.any() and G.any(): report('random event x Cantor', mod, ev[:, None] & G[None, :])
rows.sort(key=lambda r: -r[3])
for r in rows[:8]:
    print(f'{r[0]:24s} mu={r[1]:.3e}  dim W_E={r[2]:2d}  dim/log(6/mu)={r[3]:.3f}')
print('sets tested', len(rows), ' largest dim/log(6/mu):', round(worst, 3), '(Lemma 2: < 1/c_0)')
