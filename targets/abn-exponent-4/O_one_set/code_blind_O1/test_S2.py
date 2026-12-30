# Curated by Paata Ivanisvili
# Sanity test of S2 for S = (-1/2,1/2): heights n_j of Sigma against 2 max U_j (evolution) and B_j.
import numpy as np
rng = np.random.default_rng(1)

def heights(iv, M=400):
    # iv: list of (a,b), sorted; returns max of the Martin function on each component
    N = len(iv)
    k = np.arange(1, M+1); t = np.cos((2*k-1)*np.pi/(2*M))   # Chebyshev nodes
    A = np.zeros((N, N)); rhs = np.zeros(N)
    nodes = []
    for i, (a, b) in enumerate(iv):
        x = (a+b)/2+(b-a)/2*t
        w = np.ones_like(x)
        for m, (c, d) in enumerate(iv):
            if m != i:
                w = w/np.sqrt(np.abs((x-c)*(x-d)))*np.sign(x-(c+d)/2)
        nodes.append((x, w))
        for j in range(N):
            A[i, j] = np.sum(w*x**j)*np.pi/M
        rhs[i] = -np.sum(w*x**N)*np.pi/M
    coef = np.linalg.solve(A, rhs)
    P = lambda x: x**N+sum(coef[j]*x**j for j in range(N))
    res = []
    for i, (x, w) in enumerate(nodes):
        v = P(x)*w*np.pi/M
        cs = np.abs(np.cumsum(v)); res.append(cs.max())
    return np.array(res)

def gfun(iv, tau):
    L = [(a, b) for a, b in iv if b-a > tau]
    return min(L[i+1][0]-L[i][1] for i in range(len(L)-1))

def evolution(iv, M=1200):
    sig = sorted([b-a for a, b in iv], reverse=True)
    s1, s2 = sig[0], sig[1]
    # grid s from s1 down to 0
    n2 = M; ds2 = s2/n2
    s_hist = []; a_hist = []; wt = []
    if s1 > s2:
        s_hist.append(s1); a_hist.append(0.5); wt.append((s1-s2)*0.5)   # exact block, G = S
    a = 0.5; out = []
    AH = np.array(a_hist); WT = np.array(wt)
    for k in range(n2):
        s = s2-(k+0.5)*ds2
        thr = gfun(iv, max(s, 0))+s
        def Lx(x):
            return np.sum(WT*(x/np.sqrt(x*x-AH*AH)-1)) if len(AH) else 0.0
        lo = a*(1+1e-12); hi = a
        # largest x with L(x) >= thr
        x = a+1e-9
        if Lx(x) >= thr:
            step = 1e-6
            while Lx(a+step) >= thr: step *= 2
            lo, hi = a, a+step
            for _ in range(60):
                mid = (lo+hi)/2
                if Lx(mid+1e-15) >= thr: lo = mid
                else: hi = mid
            a = hi
        AH = np.append(AH, a); WT = np.append(WT, ds2)     # both functions: 2*(1/2)*ds
        out.append((s, a))
    return np.array(out)
if __name__ == "__main__":
    worst = 0
    for trial in range(60):
        N = rng.integers(2, 6)
        lens = rng.exponential(1.0, N)+0.02; gaps = rng.exponential(rng.choice([0.05, 0.3, 1.0]), N-1)+0.02
        tot = lens.sum(); lens /= tot; gaps /= tot
        x = 0; iv = []
        for i in range(N):
            iv.append((x, x+lens[i])); x += lens[i]+(gaps[i] if i < N-1 else 0)
        n = heights(iv); ev = evolution(iv, 500)
        order = np.argsort(-lens); s2 = lens[order[1]]; ds = s2/500
        rat = []
        for r, i in enumerate(order):
            if r == 0: val = 0.5*(lens[i]-s2)+np.sum(ev[:, 1])*ds
            else: val = np.sum(ev[ev[:, 0] < lens[i], 1])*ds
            rat.append(n[i]/val)
        worst = max(worst, max(rat))
        if trial < 12: print(N, np.round(lens, 3), np.round(gaps, 3), "n_j/(2maxU_j):", np.round(rat, 3))
    print("worst ratio", worst)
