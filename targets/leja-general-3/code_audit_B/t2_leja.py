# Curated by Paata Ivanisvili
# Own test of the statement of Theorem 9: D(j,N) for tau-Leja sequences on polygons with re-entrant corners (evidence only).
import numpy as np
rng = np.random.default_rng(3)
def grid(vs, n):                                   # points on the polygon, refined near the corners
    vs = np.array(vs, complex); P = []
    for a, b in zip(vs, np.roll(vs, -1)):
        t = np.linspace(0, 1, n); s = np.concatenate([t, 2.0**(-np.linspace(0, 34, 500)), 1-2.0**(-np.linspace(0, 34, 500))]); P.append(a+(b-a)*np.unique(s))
    return np.unique(np.concatenate(P))
L = grid([0, 2, 2+1j, 1+1j, 1+2j, 2j], 3000)/2.9
S = grid([0, 1, 1+1j, .5+1j, .5+.02j, .499+1j, 1j], 3000)/1.5   # deep notch: interior angle near 2 pi at .5+.02i
def run(K, corner, N, tau, mode):
    logw = np.zeros(len(K)); xs = [corner]; M = [0.0]; lg = lambda x: np.log(np.maximum(np.abs(K-x), 1e-300))
    rows = [lg(K[corner])]; logw += rows[0]
    for m in range(1, N):
        Mm = logw.max(); M.append(Mm)
        if mode == 'max': k = int(np.argmax(logw))
        else:
            ok = np.flatnonzero(logw >= Mm+np.log(tau))
            if mode == 'random': k = int(rng.choice(ok))
            else: k = int(ok[np.argmin(np.abs(K[ok]-K[corner]))])          # as close as possible to the re-entrant corner
        xs.append(k); rows.append(lg(K[k])); logw += rows[-1]
    M.append(logw.max()); M = np.array(M); A = np.array([r[xs] for r in rows])        # A[i,j] = log|x_i-x_j|
    out = []
    for n in (N//8, N//4, N//2, N):
        D = [M[n]-M[j]-A[j+1:n, j].sum() for j in range(n)]; out.append(max(D))
    return out
for name, K, c in (('L-shape', L, (1+1j)/2.9), ('notch', S, (.5+.02j)/1.5)):
    ic = int(np.argmin(abs(K-c)))
    for mode, tau in (('max', 1), ('random', .5), ('random', .1), ('close', .5), ('close', .1)):
        N = 480; o = run(K, ic, N, tau, mode)
        print(f'{name:8s} {mode:7s} tau={tau}: max_j D(j,n) for n=60,120,240,480:', ' '.join(f'{x:6.2f}' for x in o), '| /log n:', ' '.join(f'{x/np.log(n):5.2f}' for x, n in zip(o, (60, 120, 240, 480))))
