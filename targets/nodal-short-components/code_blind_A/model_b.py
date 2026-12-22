# Quadratic model for nearly round nodal ovals of the random plane wave.
# Local coefficients at the critical point: g = a_0 J_0(r) + 2 Re sum_{k>=2} a_k J_k(r) e^{ik th}, a_1 = 0,
# a_0 ~ N(0,1), E|a_k|^2 = 1.  Length = 2 pi j + sum w_k |a_k/a_0|^2 + ...
# mu: density  s * h(sum w_k p_k / s),  s = a_0^2, p_k = |a_k|^2, h(y) = chi_eta(2 pi j + y).
# b_eta/nu_eta(0) = M4/9,  M4 = (3/4) sum_{k>=1} E L_k + (3/2) sum_{0<=k<l, k=l mod 2} E q_k q_l,
# q_0 = s-1, q_k = 2(p_k-1), L_k = p_k^2-4p_k+2, p_1 = 0.
import numpy as np
from scipy.special import jv, jn_zeros
j = jn_zeros(0, 1)[0]
def weights(m):
    k = np.arange(0, m+1); Jk = jv(k, j); Jk1 = jv(k+1, j)
    w = np.zeros(m+1)
    w[2:] = 4*np.pi*(Jk[2:]/jv(1, j))**2*((k[2:]+1)**2/(2*j)-Jk1[2:]/Jk[2:])
    return w
def gibbs(eta, m, chains, sweeps, burn, seed):
    rng = np.random.default_rng(seed); w = weights(m)
    s = rng.chisquare(5, chains)+m; p = np.zeros((m+1, chains)); S = np.zeros(chains)
    out = []
    from scipy.special import gammaincc, gammainccinv
    for it in range(sweeps):
        y = S/s; t = rng.uniform(np.maximum(y, eta/2), eta)
        for k in range(2, m+1):
            S -= w[k]*p[k]; S = np.maximum(S, 0)
            c = (t*s-S)/w[k]; u = rng.random(chains)
            p[k] = np.minimum(-np.log1p(-u*(-np.expm1(-c))), c); S += w[k]*p[k]
        lo = S/t; q = gammaincc(1.5, lo/2); s = np.maximum(2*gammainccinv(1.5, rng.random(chains)*q), lo)
        if it >= burn: out.append((s.copy(), p.copy()))
    return out
def M4(s, p, m):
    q = 2*(p-1); q[0] = s-1; L = p**2-4*p+2; L[0] = 0
    e, o = q[0:m+1:2], q[1:m+1:2]
    pair = (e.sum(0)**2-(e**2).sum(0)+o.sum(0)**2-(o**2).sum(0))/2
    return 0.75*L.sum(0)+1.5*pair
if __name__ == '__main__':
    w = weights(24); print('w_k, k=2..12:', ' '.join('%.3g' % x for x in w[2:13]))
    print('sharp constraint a_1=...=a_K=0: b/nu = -K(K+1)/6 (K even), -(K^2-K-1)/6 (K odd)')
    for eta in (4., 2., 1., .5, .2, .1, .03, .01, 1e-3, 1e-4, 1e-6, 1e-8, 1e-12, 1e-16, 1e-24):
        K = max([k for k in range(2, 25) if w[k] >= eta], default=1); m = max(K+3, 6)
        smp = gibbs(eta, m, 4000, 260, 60, 1)
        v = np.array([M4(s, p.copy(), m).mean() for s, p in smp]); es = np.mean([s.mean() for s, p in smp])
        r1 = np.mean([(s-1).mean()+(2*(p[1:]-1)).sum(0).mean() for s, p in smp])
        bl = v[:len(v)//10*10].reshape(10, -1).mean(1)
        sh = -K*(K+1)/6 if K % 2 == 0 else -(K*K-K-1)/6
        LL = np.log(1/eta)/np.log(np.log(1/eta)) if eta < .3 else float('nan')
        print('eta=%-7.1e K=%2d E a0^2=%6.2f  b/nu=%8.3f +- %.3f  sharp-K value %7.2f   (b/nu)/(log/loglog)^2=%.3f  [scaling identity %.3f]'
              % (eta, K, es, v.mean()/9, bl.std()/np.sqrt(10)/9, sh, v.mean()/9/LL**2, r1), flush=True)
