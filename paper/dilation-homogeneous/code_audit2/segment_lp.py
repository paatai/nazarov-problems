# Curated by Paata Ivanisvili
# N104 paper H, audit 2. Attempts to refute Lemmas 4.1, 8.1, 8.2 and (b), (c) of Theorem 1.3 on segments.
# For a density psi and a set C (union of grid cells) the largest nu(F) under |F cap [x,y]| <= delta |x-y| (x in C) is a linear
# program for the local density phi of F, 0<=phi<=1: for a gap (c,d) only the constraints from its end points in C are needed.
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
rng = np.random.default_rng(5); n = 120; grid = np.linspace(0, 1, n+1); mid = (grid[1:]+grid[:-1])/2
def sup_F(w, C, dl):                     # w: cell masses (sum 1), C: boolean cells
    tot = 0.; i = 0
    while i < n:
        if C[i]: i += 1; continue
        j = i
        while j < n and not C[j]: j += 1
        m = j-i; rows = []; b = []
        T = np.tril(np.ones((m, m)))
        if i > 0: rows.append(T); b.append(dl*np.arange(1, m+1))
        if j < n: rows.append(T[::-1, ::-1]); b.append(dl*np.arange(m, 0, -1.))
        r = linprog(-w[i:j], A_ub=np.vstack(rows), b_ub=np.concatenate(b), bounds=(0, 1), method="highs")
        tot -= r.fun; i = j
    return tot
def rand_C():
    C = np.zeros(n, bool); k = rng.integers(1, 5)
    for _ in range(k):
        a = rng.integers(0, n); C[a:a+rng.integers(1, max(2, int(n*rng.choice([.03, .2, .7]))))] = True
    return C
def fine(f):                             # cell masses by 8-point averages
    q = (np.arange(8)+.5)/8/n; v = f(grid[:-1, None]+q[None, :]); v = v/v.mean(); return v.mean(1)/n
M = lambda X, al, dl: (dl*X**(1/al)+1-dl)**al
# Lemma 4.1 in full generality: random unimodal psi, alpha = the smallest exponent for which both distribution functions are 1/alpha-concave
worst = 9.; N1 = 0
for _ in range(500):
    e = rng.random(); k1, k2 = rng.choice([.3, 1., 2., 6., 20.], 2); p0, p1 = rng.random(2)*rng.choice([0., 1.], 2); x = np.linspace(0, 1, 40001)
    g = lambda s: np.where(s < e, p0+(1-p0)*np.clip(s/e, 0, 1)**k1, p1+(1-p1)*np.clip((1-s)/(1-e), 0, 1)**k2)
    v = g(x)+1e-9; G = np.concatenate([[0], np.cumsum((v[1:]+v[:-1])/2)])*(x[1]-x[0]); dv = np.gradient(v, x)
    A = max((dv*G/v**2)[5:-5].max(), (-dv*(G[-1]-G)/v**2)[5:-5].max(), 0.)
    if A > .985: continue
    al = 1/(1-A)*1.002; w = fine(g); C = rand_C(); dl = rng.choice([.05, .3, .5, .8, .97]); X = w[C].sum()
    worst = min(worst, 1-M(X, al, dl)-sup_F(w, C, dl)); N1 += 1
print(f"Lemma 4.1: {N1} random cases, smallest value of [bound - sup nu(F)] = {worst:.2e}")
al = 4.; C = mid < .4; w = np.diff(grid**al); print("   equality case psi=4s^3, C=[0,.4], delta=.5:", round(1-M(w[C].sum(), al, .5)-sup_F(w, C, .5), 6))
# Lemma 8.1 and Lemma 8.2 (random log-Lipschitz / random semi-log-concave)
b1 = b2 = 9.; r2 = 0.
for _ in range(3000):
    dl = rng.choice([.05, .3, .5, .8, .97]); C = rand_C(); th = .1
    kn = np.linspace(0, 1, rng.integers(3, 12)); f = np.concatenate([[0], np.cumsum(rng.choice([-th, th], len(kn)-1)*np.diff(kn))])
    w = fine(lambda s: np.exp(np.interp(s, kn, f))); t = 1-w[C].sum(); b1 = min(b1, 1-(1-t)**dl-sup_F(w, C, dl))
    m = rng.integers(1, 5); sl = rng.normal(size=m)*rng.choice([.3, 3., 30.]); ic = rng.normal(size=m)*rng.choice([0., .3, 3.])
    w = fine(lambda s: np.exp(th*s**2/2+np.min(sl[:, None, None]*(s[None]-.5)+ic[:, None, None], 0))); t = 1-w[C].sum(); S = sup_F(w, C, dl)
    b2 = min(b2, dl*t+10*t*t-S)
    if .02 < t < .5: r2 = max(r2, (S-dl*t)/(dl*t*t))      # for t >= 1/2 the paper uses only nu(F) <= t
print(f"Lemma 8.1: smallest slack {b1:.2e};  Lemma 8.2: smallest slack {b2:.2e}, largest (sup nu(F)-delta t)/(delta t^2) for t<1/2: {r2:.3f} (proof: at most 10)")
# Theorem 1.3 on segments: density |x|^d l^(N-1) on chords of Gamma_eps
for d in (.5, 2., 10.):
    epsb = lambda N: 1/(250*(1+d)*N**.5); epsc = min(.16, (1000*d)**-.5); bb = bc = ba = 9.; r = -9.
    for _ in range(220):
        N = int(rng.choice([2, 3, 10, 100, 1000])); dl = rng.choice([.1, .5, .9]); C = rand_C()
        for ep, case in ((epsb(N), "b"), (epsc, "c"), (epsc, "a")):
            T = np.tan(ep)*.999; lo = -T*rng.choice([1, rng.random()]); hi = T*rng.choice([1, rng.random()]); z = rng.choice([-1, 1])*(1+10**rng.uniform(-3, 3))
            w = fine(lambda s: np.exp(d/2*np.log1p((lo+(hi-lo)*s)**2)+(N-1)*np.log(np.abs((s-.5)*2-z)/abs(z)))); t = 1-w[C].sum(); S = sup_F(w, C, dl)
            if case == "b": bb = min(bb, 1-(1-t)**dl-S)
            elif case == "c": bc = min(bc, dl*t+10*t*t-S)
            else: ba = min(ba, (1-S)-np.cos(ep)**d*(1-t)**dl)
    print(f"Theorem 1.3, d={d}: smallest slack (a) {ba:.2e}, (b) {bb:.2e}, (c) {bc:.2e}")
