# Curated by Paata Ivanisvili
# Simulation of the process of Section 8 (only the functions D_j): checks the dichotomy in Lemma 6 and the sum of the losses.
import numpy as np
rng = np.random.default_rng(3)
N = 2**11; freq = np.abs(np.fft.fftfreq(N, 1/N))
ys = np.exp(np.linspace(np.log(2e-4), np.log(12), 70))
def P(D, y): return np.maximum(np.fft.ifft(np.fft.fft(D)*np.exp(-freq*y)).real, 0)
def Shat(u, avals):
    v = np.sort(u); c = np.concatenate([[0], np.cumsum(v)]); i = np.searchsorted(v, avals)
    psi = (c[i]+avals*(len(v)-i))/len(v); return np.max(avals*np.clip(8*psi/avals-1, 0, 1))
def Lam(D, kap, e2):
    if D.max() <= 1e-12: return 0.
    av = np.exp(np.linspace(np.log(max(D.mean(), 1e-9)*1e-3), np.log(8*D.mean()+1e-9), 60))
    FD = np.fft.fft(D); U = np.maximum(np.fft.ifft(FD*np.exp(-np.outer(ys, freq)), axis=1).real, 0); S = np.array([Shat(u, av) for u in U]); S = np.maximum.accumulate(S)
    return np.max(S*np.minimum(1, S/(kap*ys))**e2)
def rand_D(L, beta):
    x = np.arange(N)/N; E = np.zeros(N, bool); E[:] = True
    for m in sorted(rng.choice([1, 2, 5, 16, 50, 150, 500], size=rng.integers(1, 5), replace=False)):
        E &= ((m*x+rng.random()) % 1) < beta**(1/2)*rng.uniform(.5, 1.5)
    D = L*E.astype(float)*rng.uniform(.2, 1)
    return D + .02*L*(rng.random() < .3)
for e2 in (1/124, 0.05, 0.3):
    eta1 = e2/64; bad = 0; worst = 0; steps = 0
    for trial in range(8):
        D = rand_D(rng.choice([20., 100., 1000.]), rng.choice([.01, .05, .2])); D0 = D.mean()
        if D0 < 1e-6: continue
        kap = 1000.; tot = 0
        while kap > .5:
            La = Lam(D, kap, e2)
            if La == 0: break
            l = max(La, 1e-6); h = 4*l/kap
            D1 = np.maximum(P(D, h)-l, 0); G = D.mean()-D1.mean(); kap1 = kap/2; La1 = Lam(D1, kap1, e2)
            steps += 1; tot += l
            if G < eta1*La and La1 < (1+e2/4)*La*(1-2e-2): bad += 1; print("  dichotomy fails?", e2, trial, kap, La, G/La, La1/La)
            D, kap = D1, kap1
        worst = max(worst, tot/D0)
    print(flush=True, end=''); print(f"eps2={e2:.4f}: steps={steps}, failures of the dichotomy={bad}, largest (sum of Lambda_j)/mean(D_0) = {worst:.2f}")
