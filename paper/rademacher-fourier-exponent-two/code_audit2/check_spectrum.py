"""Section 4 on small examples: Lemma 4.1, Lemma 4.2, Proposition 4.3 (identities and bound), Lemma 4.5.
Evidence only; one process."""
import itertools, math
import numpy as np
rng = np.random.default_rng(1)
e = lambda x: np.exp(2j*np.pi*x)

# ---- Lemma 4.1: mean of W_t(d) over t in (tau/2,tau) depends only on x = tau|d|
def ell(u): return np.maximum(0, -np.log(np.maximum(2*np.abs(np.sin(np.pi*u)), 1e-300)))
g = (np.arange(2_000_00)+.5)/2_000_00
C0 = 4*float(np.mean(ell(g)))
worst = 0
for x in np.concatenate([np.linspace(.01, 3, 600), np.linspace(3, 200, 400)]):
    s = .5+.5*g                                             # t/tau in (1/2,1)
    W = np.maximum(0, np.log(min(1, x))-np.log(np.maximum(2*np.abs(np.sin(np.pi*x*s)), 1e-300)))
    worst = max(worst, float(np.mean(W)))
print("Lemma 4.1: C_0 = 4*int_0^1 l = %.4f, largest mean found = %.4f, ok=%s" % (C0, worst, worst <= C0))

def theta(d, tau): return np.minimum(1, tau*np.abs(d))
def Theta(Y, m, tau): return float(np.prod([theta(m-y, tau) for y in Y])) if len(Y) else 1.0

# ---- Lemma 4.2: 1 <= e^{C_2 n} sum rho^2/Theta^2.  For given Z the unit vector c(t) that minimises
#      sum_z |q_t(e(zt))|^2/Theta^2 is a smallest eigenvector; 70 digits, because the weights Theta^{-2} are huge.
from mpmath import mp, mpf, mpc, matrix, det, expjpi, sinpi
mp.dps = 70
def lemma42(n, trials, nodes=48):
    lo = mp.inf
    for _ in range(trials):
        tau = float(10**rng.uniform(-3, 0))
        spread = max(2*n+4, int(10**rng.uniform(0, 1.5)/tau))
        if rng.random() < .6:                               # clustered sets
            Z = np.unique(np.concatenate([rng.integers(-spread, spread, n+1), np.arange(1, 6*n+12)])); Z = rng.permutation(Z)[:2*n+2]
        else: Z = rng.choice(np.arange(-spread, spread+1), 2*n+2, replace=False)
        w = []
        for z in Z:
            p = mpf(1)
            for y in Z:
                if y != z: p *= min(mpf(1), mpf(tau)*abs(int(z-y)))
            w.append(p**-2)
        vals = []
        for i in range(nodes):
            t = mpf(tau)*(mpf(1)/2+(mpf(i)+mpf(1)/2)/(2*nodes))
            rows = [[expjpi(2*int(z)*t*k) for k in range(n+1)] for z in Z]
            M = matrix(n+1, n+1)
            for r, ww in zip(rows, w):
                for j in range(n+1):
                    for k in range(n+1): M[j, k] += ww*mp.conj(r[j])*r[k]
            vals.append(mp.eighe(M, eigvals_only=True)[0])
        vals = sorted(vals)[:3*nodes//4]                    # worst set T of measure 3/8 tau
        lo = min(lo, sum(vals)/nodes/2)                     # (1/tau) int_T
    return float(lo)
for n, tr in ((1, 60), (2, 40), (3, 24), (4, 12)):
    lo = lemma42(n, tr)
    print("Lemma 4.2: n=%d smallest sum rho^2/Theta^2 found %.3e -> C_2 >= %.2f needed; the proof gives log(8K)/n = %.1f"
          % (n, lo, max(0, -math.log(lo))/n, (math.log(8*4**n*(n+1))+8*C0*(2*n+1))/n))

# ---- Proposition 4.3: brute force over all Lambda for small spectra
def prop43(n, M, tau, a, freq):
    ts = tau/2+tau/2*(np.arange(200)+.5)/200
    eps2 = []
    for t in ts:
        A = np.abs(a)[:, None]*e(np.outer(freq*t, np.arange(n+1)))
        eps2.append(max(np.linalg.eigvalsh(A.conj().T@A)[0], 0))
    eps2 = np.sort(eps2)[:150][-1]*(1+1e-9)+1e-300          # smallest eps^2 valid on a set T of measure 3/8 tau
    w = lambda Y: float(np.prod(np.abs(a[list(Y)])**2)*np.prod([theta(freq[i]-freq[j], tau)**2 for i, j in itertools.combinations(Y, 2)]))
    F = lambda Y: float(sum(abs(a[m])**2*Theta(freq[list(Y)], freq[m], tau)**2 for m in range(M)))
    Ys = list(itertools.combinations(range(M), 2*n+1))
    D1 = sum(map(w, Ys)); D2 = sum(map(w, itertools.combinations(range(M), 2*n+2)))
    avg = sum(w(Y)*F(Y) for Y in Ys)/D1
    return eps2, min(map(F, Ys)), avg, (2*n+2)*D2/D1
print("Prop 4.3: identity average(F) = (2n+2) D_{2n+2}/D_{2n+1}, and the bound")
bad = 0; cmax = {}
for n, M in ((1, 9), (2, 10)):
    for _ in range(40):
        tau = 10**rng.uniform(-2, -.3); a = rng.normal(size=M)*10**rng.uniform(-3, 0, M)
        freq = np.sort(rng.choice(np.arange(-int(4/tau)-M, int(4/tau)+M), M, replace=False))
        if rng.random() < .5: freq = np.arange(M)-M//2
        eps2, mn, avg, rhs = prop43(n, M, tau, a, freq)
        if abs(avg-rhs) > 1e-9*max(avg, rhs): bad += 1
        if mn > avg*(1+1e-12): bad += 1
        cmax[n] = max(cmax.get(n, -9), math.log(max(mn/eps2, 1e-300))/n)
print("   violations of the identity / of min<=average:", bad, "; largest (1/n)log(min F/eps^2):", {k: round(v, 2) for k, v in cmax.items()})

# ---- Lemma 4.5(a): d_Lambda(m) <= e^{2 pi n} Theta_Lambda(m), exact Gram matrices with 60 digits
mp.dps = 80
def gram(fr, delta):                                        # <e_a,e_b> in H_delta
    N = len(fr); G = matrix(N, N)
    for i in range(N):
        for j in range(N):
            d = int(fr[i]-fr[j]); x = d*delta
            G[i, j] = mpf(1) if d == 0 else expjpi(x)*sinpi(x)/(mp.pi*x)
    return G
worst = -mp.inf
for _ in range(400):
    n = int(rng.integers(1, 6)); tau = mpf(10)**mpf(float(rng.uniform(-3, 0)))/n; delta = n*tau
    k = int(rng.integers(1, 9)); span = max(k+2, int(float(10**rng.uniform(0, 1.5)/tau)))
    fr = rng.choice(np.arange(-span, span+1), k+1, replace=False)
    if rng.random() < .6: fr = rng.permutation(np.arange(k+1))
    m, Lam = fr[0], fr[1:]
    d2 = det(gram(fr, delta))/det(gram(Lam, delta))
    d = mp.sqrt(abs(d2)); T = mp.mpf(1)
    for l in Lam: T *= min(mpf(1), tau*abs(int(m-l)))
    worst = max(worst, mp.log(abs(d)/T)/n)
print("Lemma 4.5(a): largest (1/n) log(d/Theta) = %s, allowed 2 pi = %.3f, ok=%s" % (mp.nstr(worst, 5), 2*math.pi, worst <= 2*mp.pi))
