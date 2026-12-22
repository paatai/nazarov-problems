# Curated by Paata Ivanisvili
# K = {k}: Conjecture X says R = |d_k|^2/(4 M^2 S_k) <= 1, d_j = delta^(j), S_k = sum_{j<k}|d_j|^2.  By Section 8.3(c) maximizers have <= k atoms.
# Maximisation of log R over measures of mass M with k atoms (angles, log-weights), L-BFGS with exact gradient, many random starts.
import numpy as np, sys
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
def value_grad(x, k, M):
    r = len(x)//2; th = x[:r]; e = np.exp(x[r:]-np.max(x[r:])); w = e/e.sum(); q = np.arange(1, k+1)
    Z = np.exp(-1j*np.outer(q, th))                       # zeta_i^{-q}
    a = 2*M*(Z@w)                                         # -log delta = sum a_q z^q
    d = np.zeros(k+1, complex); d[0] = 1
    for j in range(1, k+1): d[j] = -np.sum(q[:j]*a[:j]*d[j-1::-1][:j])/j
    # derivative of log delta w.r.t. w_i: -2M sum_q zeta_i^{-q} z^q ; w.r.t. th_i: +2iM w_i sum_q q zeta_i^{-q} z^q
    Gw = -2*M*Z; Gt = 2j*M*(q[:, None]*Z)*w               # coefficient arrays (q=1..k) x atoms
    def conv(G): return np.array([[np.sum(G[:j, i]*d[j-1::-1][:j]) for i in range(r)] for j in range(1, k+1)])
    Dw, Dt = conv(Gw), conv(Gt)                           # derivatives of d_1..d_k
    S = np.sum(abs(d[:k])**2); f = np.log(abs(d[k])**2)-np.log(S)-np.log(4*M*M)
    lin = 2*np.conj(d[k])/abs(d[k])**2
    gdw = np.real(lin*Dw[k-1])-2*np.real(np.sum(np.conj(d[1:k])[:, None]*Dw[:k-1], 0))/S
    gdt = np.real(lin*Dt[k-1])-2*np.real(np.sum(np.conj(d[1:k])[:, None]*Dt[:k-1], 0))/S
    glw = w*(gdw-np.sum(w*gdw))                           # chain rule for the soft-max weights
    return f, np.concatenate([gdt, glw])
if __name__ == '__main__':
    x = rng.uniform(0, 1, 8); f, g = value_grad(x, 5, 2.0); h = 1e-6
    num = np.array([(value_grad(x+h*e, 5, 2.0)[0]-value_grad(x-h*e, 5, 2.0)[0])/(2*h) for e in np.eye(8)])
    print('gradient check: %.1e' % np.max(abs(num-g)))
    for k in (2, 3, 4, 5, 6, 8):
        for M in (1.0, 3.0, 10.0, 30.0, 100.0):
            best = (-np.inf, None)
            for s in range(150):
                x0 = np.concatenate([rng.uniform(0, 2*np.pi, k), rng.normal(0, rng.choice([0.1, 1.0]), k)])
                fun = lambda x: tuple(-u for u in value_grad(x, k, M))
                try: o = minimize(fun, x0, jac=True, method='L-BFGS-B', options=dict(maxiter=2000, ftol=1e-15, gtol=1e-10))
                except FloatingPointError: continue
                if np.isfinite(o.fun) and -o.fun > best[0]: best = (-o.fun, o.x)
            x = best[1]; w = np.exp(x[k:]-x[k:].max()); w /= w.sum()
            print('k=%d M=%5.1f  max R = %.12f   largest weight %.3f, number of weights > 1e-6: %d' % (k, M, np.exp(best[0]), w.max(), np.sum(w > 1e-6)), flush=True)
