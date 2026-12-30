# Curated by Paata Ivanisvili
# Own test of the statement of Theorem 1 (constructor_B2): D(j,n) for tau-Leja sequences on graphs with branch points (evidence only).
import numpy as np
rng = np.random.default_rng(5)
def star(ends, n=2500):
    P = []
    for e in ends:
        t = np.unique(np.concatenate([np.linspace(0, 1, n), 2.0**(-np.linspace(0, 36, 700)), 1-2.0**(-np.linspace(0, 36, 500))])); P.append(e*t)
    return np.unique(np.concatenate(P))
sets = {'T': star([-1, 1, -1.5j])/2.4, 'cross': star([1, 1j, -1, -1j])/2, 'star5': star([1, .6*np.exp(.5j), np.exp(1.9j), .8*np.exp(3j), np.exp(5.2j)])/2, 'comb': np.unique(np.concatenate([star([1, -1]), .5+star([1j, -.7j]), -.5+star([.8j]), .25+star([-1j])]))/2.2}
def run(K, corner, N, tau, mode):
    logw = np.zeros(len(K)); xs = [corner]; M = [0.0]; lg = lambda x: np.log(np.maximum(np.abs(K-x), 1e-300))
    rows = [lg(K[corner])]; logw += rows[0]
    for m in range(1, N):
        Mm = logw.max(); M.append(Mm)
        if mode == 'max': k = int(np.argmax(logw))
        else:
            ok = np.flatnonzero(logw >= Mm+np.log(tau))
            k = int(rng.choice(ok)) if mode == 'random' else int(ok[np.argmin(np.abs(K[ok]-K[corner]))])
        xs.append(k); rows.append(lg(K[k])); logw += rows[-1]
    M.append(logw.max()); M = np.array(M); A = np.array([r[xs] for r in rows]); out = []
    for n in (N//8, N//4, N//2, N): out.append(max(M[n]-M[j]-A[j+1:n, j].sum() for j in range(n)))
    return out
for name, K in sets.items():
    ic = int(np.argmin(abs(K-(0 if name != 'comb' else .5/2.2))))
    for mode, tau in (('max', 1), ('random', .1), ('close', .5), ('close', .1), ('close', .02)):
        o = run(K, ic, 480, tau, mode)
        print(f'{name:6s} {mode:7s} tau={tau}: max_j D(j,n), n=60,120,240,480:', ' '.join(f'{x:6.2f}' for x in o), '| /log n:', ' '.join(f'{x/np.log(n):5.2f}' for x, n in zip(o, (60, 120, 240, 480))))
