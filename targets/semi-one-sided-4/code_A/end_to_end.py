# Curated by Paata Ivanisvili
# Direct extremal problem: maximize |hhat(N)| over h with head distances K (L=0) and frequencies up to N+M,
# subject to int |h|^2 |Omega|^2 <= 1 (which implies ||h||<=1 and int_F |h|^2 <= rho^2).  Compare with rho^nu * cost(K).
import sys, math, numpy as np
sys.path.insert(0, '.')
from cost import psi_minus_nu, delta_series, cost
rng = np.random.default_rng(2)
for K, r in [([1,2,3,5,7,11,17,25], 4), ([1,2,3,5,8,13,21], 3), ([3,7,15,31], 1)]:
    for l in (3.0, 5.0):
        N = max(K); M = 400
        # F^c: random union of arcs, |F^c| = 0.2
        c = np.sort(rng.uniform(0, 1, 6)); w = rng.dirichlet(np.ones(6)) * 0.2
        comp = [(a, min(a + b, (c[i+1] if i < 5 else 1.0))) for i, (a, b) in enumerate(zip(c, w))]
        beta = sum(b - a for a, b in comp); nu = 1 - beta; rho = math.exp(-l)
        freqs = np.array([N - k for k in K] + list(range(N, N + M + 1)))
        def chat_comp(m):                      # Fourier coefficient of chi_{F^c}
            if m == 0: return beta
            return sum((np.exp(-2j*np.pi*m*a) - np.exp(-2j*np.pi*m*b)) / (2j*np.pi*m) for a, b in comp)
        dif = freqs[:, None] - freqs[None, :]
        lut = {int(m): chat_comp(int(m)) for m in np.unique(dif)}
        A = np.array([[lut[int(q - p)] for q in freqs] for p in freqs])   # int chi_{F^c} z^{p-q}, entry (p,q)
        # weight |Omega|^2 = rho^{-2} chi_F + chi_{F^c} = rho^{-2} - (rho^{-2}-1) chi_{F^c}
        G = rho**-2 * np.eye(len(freqs)) - (rho**-2 - 1) * A.conj()
        G = (G + G.conj().T) / 2
        e = np.zeros(len(freqs)); e[list(freqs).index(N)] = 1
        x = np.linalg.solve(G, e)
        sup = math.sqrt(float((e @ x).real))
        h = x / math.sqrt(float((e @ x).real))             # extremal h, int|h|^2|Omega|^2 = 1
        nrm = np.linalg.norm(h)
        onF = nrm**2 - float((h.conj() @ (A.conj() @ h)).real)
        s = psi_minus_nu(comp, N)[1]; d = delta_series(s, l, N)
        ct = cost(d, K)
        bound = math.sqrt(2) * rho ** (nu - r * (1 - nu))
        print("K=%s l=%g nu=%.3f: sup|h(N)| = %.5f  rho^nu*cost = %.5f  sqrt2*rho^(nu-r(1-nu)) = %.5f ; ||h||=%.4f, int_F|h|^2/rho^2=%.4f" % (
            K, l, nu, sup, rho**nu * ct, bound, nrm, onF / rho**2), flush=True)
