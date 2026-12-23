# Curated by Paata Ivanisvili
# Conjecture X: maximise log cost_mu(K)^2 over measures of mass M with max K atoms (enough by Section 8.3(c)); L-BFGS with exact gradient,
# random starts.  cost^2 = ||v||^2, T_K v = 0, v_0 = 1, v = (1, -T'^* m), T'T'^* m = d_K;  d(cost^2) = 2 Re sum_q dd_q sum_{k in K} conj(m_k) v_{k-q}.
import numpy as np, sys, itertools
from scipy.optimize import minimize
from lib import D2
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
def value_grad(x, K, M):
    m = max(K); r = len(x)//2; th = x[:r]; e = np.exp(x[r:]-np.max(x[r:])); w = e/e.sum(); q = np.arange(1, m+1)
    Z = np.exp(-1j*np.outer(q, th)); a = 2*M*(Z@w); d = np.zeros(m+1, complex); d[0] = 1
    for j in range(1, m+1): d[j] = -np.sum(q[:j]*a[:j]*d[j-1::-1][:j])/j
    Tp = np.array([[d[k-i] if i <= k else 0 for i in range(1, m+1)] for k in K]); dK = d[list(K)]
    mu = np.linalg.solve(Tp@Tp.conj().T, dK); v = np.concatenate([[1], -Tp.conj().T@mu]); c = np.sum(abs(v)**2)
    lin = np.array([sum(np.conj(mu[i])*v[k-j] for i, k in enumerate(K) if k >= j) for j in range(m+1)])   # dc = 2 Re sum_j lin_j dd_j
    Gw = -2*M*Z; Gt = 2j*M*(q[:, None]*Z)*w
    conv = lambda G: np.array([[np.sum(G[:j, i]*d[j-1::-1][:j]) for i in range(r)] for j in range(1, m+1)])
    gw = 2*np.real(lin[1:]@conv(Gw)); gt = 2*np.real(lin[1:]@conv(Gt)); glw = w*(gw-np.sum(w*gw))
    return np.log(c), np.concatenate([gt, glw])/c
if __name__ == '__main__':
    x = rng.uniform(0, 1, 10); f, g = value_grad(x, (1, 3, 5), 1.5); h = 1e-6
    num = np.array([(value_grad(x+h*e, (1, 3, 5), 1.5)[0]-value_grad(x-h*e, (1, 3, 5), 1.5)[0])/(2*h) for e in np.eye(10)])
    print('gradient check: %.1e' % np.max(abs(num-g)))
    for K in ((1, 3), (2, 3), (1, 4), (2, 5), (3, 4), (1, 2, 4), (1, 3, 4), (2, 3, 4), (1, 3, 5), (2, 4, 5), (1, 2, 3, 5), (1, 3, 5, 7), (2, 3, 5, 7)):
        out = []
        for M in (0.5, 1.0, 3.0, 10.0, 30.0, 100.0):
            best = -np.inf; m = max(K)
            for s in range(40):
                x0 = np.concatenate([rng.uniform(0, 2*np.pi, m), rng.normal(0, rng.choice([0.1, 1.0]), m)])
                fun = lambda x: tuple(-u for u in value_grad(x, K, M))
                try: o = minimize(fun, x0, jac=True, method='L-BFGS-B', options=dict(maxiter=1500, ftol=1e-15, gtol=1e-10))
                except (FloatingPointError, np.linalg.LinAlgError): continue
                if np.isfinite(o.fun): best = max(best, -o.fun)
            out.append('M=%g: %.4f' % (M, np.exp(best)/D2(M, len(K))))
        print('K=%-14s max cost^2/D^2   ' % (K,), '  '.join(out), flush=True)
