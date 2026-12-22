# Curated by Paata Ivanisvili
# Hostile audit A, N080.  Theorem 1 with random constants b, |b| <= ||f||/20: alternating minimisation of
# int_E |f-b|^2 over f (unit sphere, secular equation), b(omega) (clipped mean of f on the section) and
# E (cells of least energy, mu(E) fixed).  Printed: log(||f||^2/int_E|f-b|^2)/log^2(2/mu(E)).
import numpy as np, math
from check_main_inequality import Model, binom_starts
rng = np.random.default_rng(13)
R = 1/20*(1-1e-9)

def sphere_min(K, v):
    """argmin over |a|=1 of a*Ka-2Re(a*v)"""
    w, V = np.linalg.eigh(K); u = V.conj().T @ v
    nv = np.linalg.norm(u)
    if nv < 1e-300: return V[:, 0]
    lo, hi = w[0]-nv-1e-3, w[0]-1e-18*max(1, abs(w[0]))
    f = lambda l: np.sum(np.abs(u)**2/(w-l)**2)-1
    if f(hi) < 0:                              # hard case: add a multiple of the bottom eigenvector
        c = np.where(np.arange(len(w)) == 0, 0, u/np.maximum(w-w[0], 1e-300))
        c[0] = math.sqrt(max(0.0, 1-np.sum(np.abs(c)**2)))
        return V @ c
    for _ in range(200):
        mid = (lo+hi)/2
        if f(mid) > 0: hi = mid
        else: lo = mid
    c = u/(w-lo); return V @ (c/np.linalg.norm(c))

def run(mod, nu, a, iters=60):
    P, B, m = mod.P, mod.B, mod.m
    tot = len(P)*m; q = max(1, round(nu*tot))
    a = np.asarray(a, complex); a = a/np.linalg.norm(a)
    b = np.zeros(len(P), complex); best = math.inf
    for it in range(iters):
        F = (P*a[None, :]) @ B                                     # patterns x 4m
        for _ in range(3):                                         # joint choice of E and b for this f
            e = (np.abs(F-b[:, None])**2).reshape(len(P), m, 4) @ mod.w
            sel = np.argpartition(e.ravel(), q-1)[:q]
            mask = np.zeros(tot, bool); mask[sel] = True; mask = mask.reshape(len(P), m)
            en = e[mask].sum()/tot
            cm = (F.reshape(len(P), m, 4) @ mod.w)                 # cell means of f
            cnt = mask.sum(axis=1)
            mean = np.where(cnt > 0, (cm*mask).sum(axis=1)/np.maximum(cnt, 1), 0)
            b = mean*np.minimum(1, R/np.maximum(np.abs(mean), 1e-300))
        e = (np.abs(F-b[:, None])**2).reshape(len(P), m, 4) @ mod.w
        en = e[mask].sum()/tot
        if en < best*(1-1e-9): best = en
        elif it > 5: break
        K = mod.TE(mask)
        # v_k = int_E b conj(phi_k)
        cb = (np.conj(B).reshape(mod.N, m, 4) @ mod.w)             # cell means of e(-k theta)
        v = ((P*(b[:, None])).T @ mask.astype(float) * cb).sum(axis=1)/tot
        a = sphere_min(K, v)
    return best, q/tot

mx = 0
for name, S in {'0..6': range(7), '-3..3': range(-3, 4), '4^j and 0': [0, 1, 4, 16, 64, 256]}.items():
    S = list(S); N = len(S); mod = Model(S, 512 if max(S) < 100 else 2048)
    st = binom_starts(N)+[rng.normal(size=N)+1j*rng.normal(size=N) for _ in range(8)]
    for z in (0.02, 0.049, 0.06, 0.2):                              # small coefficient at the frequency 0
        s = np.ones(N); s[S.index(0)] = z; st.append(s)
    row = []
    for e in range(2, 9):
        best = min(run(mod, 2.0**-e, a)[0] for a in st)
        y = math.log(2*2.0**e); r = math.log(1/best)/y**2; mx = max(mx, r); row.append(round(r, 3))
    print(f'spectrum {name:10s} nu=2^-2..2^-8:', row, flush=True)
print('largest value', round(mx, 3))
