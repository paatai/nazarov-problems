# Curated by Paata Ivanisvili
# Hostile audit of N130. Sanity test of the quoted statement (N) (Corollary B of N134): exact extremal value of |h^(N)|
# over h in H^2 with int w|h|^2 <= 1, w = rho^{-2} on F, 1 off F, and h^(k)=0 for 0<=k<N, k not in K'.
# With delta = outer function, |delta| = w^{-1/2}: value = dist(c_N, span{c_k : k in [0,N)\K'}), c_k = (conj delta_{k-j})_j.
# Reported: R = log(value/rho)/(n+1+beta*m), m = log 1/rho.  (N) says R <= C_A. Random search + hill climbing over arcs and heads at many scales.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
Lgrid = 2**14
t = (np.arange(Lgrid)+0.5)/Lgrid
def outer_coeffs(arcs, m, N):
    ind = np.zeros(Lgrid, bool)
    for c, r in arcs:
        d = np.abs((t-c+0.5) % 1.0-0.5); ind |= d <= r/2
    logd = -m*(~ind)                         # log|delta|
    c = np.fft.fft(logd)/Lgrid               # Fourier coefficients on the shifted grid
    k = np.arange(Lgrid)
    c = c*np.exp(-2j*np.pi*k*0.5/Lgrid)
    a = np.zeros(N+1, complex); a[0] = c[0].real; a[1:] = 2*c[1:N+1]
    # exp of power series
    d = np.zeros(N+1, complex); d[0] = np.exp(a[0])
    ka = np.arange(N+1)*a
    for n in range(1, N+1):
        d[n] = np.dot(ka[1:n+1], d[n-1::-1][:n])/n
    return d, ind.mean()
def value(arcs, K, m, N):
    d, beta = outer_coeffs(arcs, m, N)
    idx = [k for k in range(N) if (N-k) not in K]       # vanishing coefficients
    A = np.zeros((N+1, len(idx)+1), complex)
    for col, k in enumerate(idx+[N]):
        A[:k+1, col] = np.conj(d[k::-1])
    q, r = np.linalg.qr(A)
    return np.log(abs(r[-1, -1])), beta
def rand_conf(nsc, N, nper, narc):
    K = set()
    for s in range(nsc):
        base = max(1, int(N/3.0**s))
        for _ in range(nper): K.add(int(np.clip(base*rng.uniform(0.4, 1), 1, N)))
    arcs = [(rng.uniform(0, 1) if rng.random() < .3 else (3.0**(-rng.integers(0, nsc+1))*rng.uniform(-1, 1)) % 1.0, 10**rng.uniform(-3, -1.2)) for _ in range(narc)]
    return arcs, K
best = {}
for nsc in (1, 2, 3, 4):
    N = 160; b = (-9, None)
    for trial in range(40):
        m = rng.uniform(6, 22); arcs, K = rand_conf(nsc, N, rng.integers(1, 6), rng.integers(1, 6))
        cur = None
        for it in range(60):
            if it == 0: a2, K2, m2 = arcs, K, m
            else:
                a2 = [(c+rng.normal()*r*rng.choice([0, 1, 3]), min(.2, r*np.exp(.3*rng.normal()))) for c, r in arcs]
                K2 = set(int(np.clip(k+rng.integers(-3, 4), 1, N)) for k in K); m2 = float(np.clip(m*np.exp(.1*rng.normal()), 4, 24))
            v, beta = value(a2, K2, m2, N)
            R = (v+m2)/(len(K2)+1+beta*m2)
            if cur is None or R > cur: cur, arcs, K, m = R, a2, K2, m2; info = (len(K2), beta*m2, v+m2)
        if cur > b[0]: b = (cur, info)
    print("scales", nsc, "largest R found", round(b[0], 3), " (n, beta m, log(value/rho)) =", b[1], flush=True)
