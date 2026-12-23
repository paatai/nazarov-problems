# Curated by Paata Ivanisvili
# Independent checks of the two examples (hostile audit A): Theorem 1(vi) (W_delta in R^2) and Theorem 3(b) (Id + r x r).  Floating point, evidence only.
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
rng = np.random.default_rng(11)
# <log(sin^2+d^2cos^2)> over [a,b], by quadrature with the zeros of sin as break points
def avg(fun, a, b):
    pts = [k*np.pi for k in range(int(np.ceil(a/np.pi)), int(np.floor(b/np.pi))+1)]; e = [a]+[p for p in pts if a < p < b]+[b]
    return sum(quad(fun, u, v, limit=200)[0] for u, v in zip(e, e[1:]))/(b-a)
print("Theorem 1(vi): scalar A_infinity constant sampled over intervals (bounded in delta) and the strong constant on [0,pi] (>= 1/(2 sqrt2 delta))")
for d in (.3, .03, .003, .0003):
    u = lambda t: np.sin(t)**2+d*d*np.cos(t)**2; worst = 0
    for _ in range(400):
        L = np.exp(rng.uniform(np.log(1e-5), np.log(15))); a = rng.uniform(-1, 1)*(L if rng.random() < .7 else np.pi)
        worst = max(worst, avg(u, a, a+L)/np.exp(avg(lambda t: np.log(u(t)), a, a+L)))
    f = lambda t: .5*np.log(np.cos(t)**2/d**2+np.sin(t)**2)
    s = np.exp((quad(f, 0, np.pi/2, limit=500, points=[np.pi/2-d if d < 1 else 1])[0]*2)/np.pi)*np.sqrt((1+d*d)/2)
    print(f"  delta={d}: scalar constant {worst:.3f}; strong constant on [0,pi] {s:.3f} >= {1/(2*np.sqrt(2)*d):.3f}")
print("Theorem 3(b): W_N = Id + r x r: worst scalar A_infinity constant found by maximisation over x (<= 18), strong constant, K_N >= (N+1)/2")
for N in (2, 5, 8, 11):
    r = np.array([[1. if (t >> (N-1-k)) & 1 else -1. for k in range(N)] for t in range(2**N)]); best = 0
    def F(x):
        w = (r@x)**2+x@x; b = 0
        for m in range(N+1): W = w.reshape(2**m, -1); b = max(b, (W.mean(1)/np.exp(np.log(W).mean(1))).max())
        return -b
    for k in range(12):
        x0 = [np.ones(N), rng.normal(size=N), 3.**-np.arange(N), 3.**np.arange(N)/3.**N][k % 4]*np.exp(.3*rng.normal(size=N)); best = max(best, -minimize(F, x0, method='Nelder-Mead', options={'maxiter': 300}).fun)
    m = N//2; cell = r[:2**(N-m)]; y = np.zeros(N); y[:m] = r[0, :m]/np.sqrt(m); Wi = lambda t: 1-(t@y)**2/(N+1)
    st = np.exp(.5*np.mean([np.log(Wi(t)) for t in cell]))*np.sqrt(1+m)
    print(f"  N={N}: scalar constant {best:.3f}; strong constant >= {st:.3f} >= {np.sqrt(N+1)/2:.3f}; <Wf,f>/D(f) for f=sum r_k e_k: {np.mean([(t@t)+(t@t)**2 for t in r])/(2*N):.3f} = {(N+1)/2}")
print("Theorem 2 (c), p=2, d=2: sum beta_I |<W>_I^(-1/2)<g>_I|^2 / int |W^(-1/2)g|^2 for W_delta-type weights with bounded scalar A_infinity constant and unbounded strong constant")
def cascade(L, d, ang):                       # dyadic model of W_delta: angle of generation-L cells runs over [0, pi)
    M = 2**L; t = (np.arange(M)+.5)*np.pi/M*ang; n = np.array([np.cos(t), np.sin(t)]).T; o = np.array([-np.sin(t), np.cos(t)]).T
    return d*d*n[:, :, None]*n[:, None, :]+o[:, :, None]*o[:, None, :]
from scipy.linalg import eigh
def best(W, beta):                           # beta: dict (m,i) -> beta_I ; returns the best constant in (c)
    M = len(W); L = int(np.log2(M)); Wi = np.linalg.inv(W); A = np.zeros((2*M, 2*M)); B = np.zeros((2*M, 2*M))
    for (m, i), b in beta.items():
        if b == 0: continue
        s = 2**(L-m); P = np.zeros((2, 2*M))
        for t in range(i*s, (i+1)*s): P[:, 2*t:2*t+2] = np.eye(2)/s
        A += b*P.T@np.linalg.solve(W[i*s:(i+1)*s].mean(0), P)
    for t in range(M): B[2*t:2*t+2, 2*t:2*t+2] = Wi[t]/M
    return eigh(A, B, eigvals_only=True, subset_by_index=[2*M-1, 2*M-1])[0]
def carleson(L, kind):                       # random sequence, normalised so that sup_I sum_{J in I} beta_J/|I| = 1
    b = {}
    for m in range(L+1):
        for i in range(2**m):
            b[m, i] = (2.**-m*(rng.random() < .3) if kind == 0 else 2.**-m*np.exp(3*rng.normal()) if kind == 1 else (2.**-m if i == (0 if kind == 2 else 2**m//2) else 0.))
    tot = {}
    for m in range(L, -1, -1):
        for i in range(2**m): tot[m, i] = b[m, i]+(tot[m+1, 2*i]+tot[m+1, 2*i+1] if m < L else 0)
    c = max(tot[m, i]*2**m for m in range(L+1) for i in range(2**m)); return {k: v/c for k, v in b.items()}
for d in (.3, .03, .003):
    L = 6; W = cascade(L, d, 1.); Wi = np.linalg.inv(W); z = []
    for tr in range(40): z.append(best(W, carleson(L, tr % 4)))
    st = 1.
    for m in range(L+1):                      # strong (A_{2,0}) constant of the dyadic model, sampled over directions
        s = 2**(L-m)
        for i in range(2**m):
            Ai = np.linalg.inv(W[i*s:(i+1)*s].mean(0))
            for a in np.linspace(0, np.pi, 90):
                y = np.array([np.cos(a), np.sin(a)]); st = max(st, np.exp(.5*np.mean(np.log(np.einsum('i,tij,j->t', y, Wi[i*s:(i+1)*s], y))))/np.sqrt(y@Ai@y))
    print(f"  delta={d}: strong constant >= {st:.2f}; largest best constant in (c) over 40 Carleson sequences: {max(z):.3f}")
