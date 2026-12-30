# Curated by Paata Ivanisvili
# Own test of Lemmas 3 and 4 of the text on Theorem 12 (layer with a corridor): formula for P', separation, and the minimum over subsets S of  Phi(S) = max_R log|u_S| + min_omega log|v_S(X omega)|, X = 1+P0/p.
import numpy as np
rng = np.random.default_rng(1)
def layer(p):
    al = 2/np.sqrt(p); b = np.cos(al/2); th = np.pi*(np.arange(p)+.5)/p; t = 2*np.arccos(b*np.cos(th)); d = np.sin(th)/(p*np.sin(t/2)); return al, b, t, d, np.exp(1j*t)
for p in (8, 16, 64, 256, 1024):
    al, b, t, d, c = layer(p); A = np.abs(c[:, None]-c[None, :])+np.eye(p); Pp = np.exp(np.log(A).sum(1)); sep = (A+9*np.eye(p)-np.maximum(d[:, None], d[None, :])).min()
    print(f'p={p}: error of d_r|P\'(c_r)| = b^(p-1): {np.abs(d*Pp-b**(p-1)).max():.1e}, b^p = {b**p:.3f}, min(|c-c\'| - max(d,d\')) = {sep:.2e}, smallest angle/alpha = {t.min()/al:.3f}, log|P| in the corridor (t=0) = {np.log(np.abs(1-c)).sum():.2f} (sqrt p = {np.sqrt(p):.1f})')
def phi(S, L, W):                                   # L = log|c-c'| (diag 0), W = log|X w - c| (w x c), S boolean
    u = L[:, S].sum(1); v = W[:, ~S].sum(1); return u[~S].max()+v.min()
for p in (16, 64, 128):
    al, b, t, d, c = layer(p); L = np.log(np.abs(c[:, None]-c[None, :])+np.eye(p)); w = np.exp(1j*np.r_[t, np.linspace(-al, al, 41), (t[1:]+t[:-1])/2, np.linspace(0, 2*np.pi, 400)])
    row = []
    for P0 in (2, 4, 8, 16, 32):
        W = np.log(np.abs((1+P0/p)*w[:, None]-c[None, :])); best = 99; which = ''
        cand = {'empty': np.zeros(p, bool), 'every second': np.arange(p) % 2 == 0, 'half arc': np.arange(p) < p//2, 'all but one (middle)': np.arange(p) != p//2, 'all but one (end)': np.arange(p) != 0, 'ends': (np.arange(p) < p//4) | (np.arange(p) >= p-p//4), 'middle': (np.arange(p) >= p//4) & (np.arange(p) < p-p//4)}
        for q in (.1, .3, .5, .7, .9): cand[f'random {q}'] = rng.random(p) < q
        for k, S in cand.items():
            if S.all(): continue
            f = phi(S, L, W)
            if f < best: best, which, Sb = f, k, S.copy()
        S = Sb.copy(); f = best                      # local search: flip single points as long as Phi decreases
        for it in range(400 if p < 128 else 150):
            i = rng.integers(p); T = S.copy(); T[i] ^= True
            if rng.random() < .4: T[rng.integers(p)] ^= True
            if T.all(): continue
            g = phi(T, L, W)
            if g < f: f, S = g, T
        row.append(f'P0={P0}: {best:.2f} ({which}), after search {f:.2f}')
    print(f'p={p}: smallest Phi found: '+'; '.join(row))
