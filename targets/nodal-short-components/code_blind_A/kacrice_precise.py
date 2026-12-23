# nu_eta(0) = (1/4pi) E[ s (1-|z_2|^2) chi_eta(L) ] with small error: normalization E[s h_{f eta}(Q)] by plain Monte Carlo in the
# quadratic model (cheap), times the mean weight under the model measure (Gibbs sampler), true length with 96 rays.
import numpy as np
from model_b import gibbs, weights, j
from direct_b import oval_length, chi
rng = np.random.default_rng(9); m = 8; w = weights(m)
for eta, f in ((.5, 1.8), (1., 2.2)):
    e1 = f*eta; Z = []
    for b in range(60):
        n = 500000; s = rng.normal(size=n)**2; Q = np.zeros(n)
        for k in range(2, m+1): Q += w[k]*rng.exponential(size=n)
        Z.append((s*np.clip((e1-Q/s)/(e1/2), 0, 1)).mean())
    W = []
    for s, p in gibbs(e1, m, 1500, 60+6*60, 60, 31)[::6]:
        z = np.sqrt(p/s)*np.exp(2j*np.pi*rng.random(p.shape)); z[0] = 1; z[1] = 0
        h = np.clip((e1-(w[:, None]*p).sum(0)/s)/(e1/2), 0, 1); L = np.nan_to_num(oval_length(z, m, N=96), nan=99.)
        W.append(((1-np.abs(z[2])**2)*chi(L, eta)/np.maximum(h, 1e-9)).mean())
    Z, W = np.array(Z), np.array(W); v = Z.mean()*W.mean()/(4*np.pi); G = W.reshape(10, -1).mean(1)
    print('eta=%.1f nu(0)=%.4e  rel. errors: normalization %.4f, weights %.4f' % (eta, v, Z.std()/np.sqrt(len(Z))/Z.mean(), G.std()/np.sqrt(10)/G.mean()), flush=True)
