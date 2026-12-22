# Curated by Paata Ivanisvili
# Simulation of Phi(T), the number of turns on [0,T] of the function built from the noise in the strip 0<Re w<T.
# On the real axis hat F_S is a complex Gaussian process with the real covariance
#   exp(-(x-y)^2/2) * (erf(T-s)+erf(s))/2,  s=(x+y)/2 .
# Evidence only: (i) l_T = log E exp(theta Phi(T)) is additive in T up to a bounded error (optional Theorem 1.8(b));
# (ii) (l_{2T}-l_T)/T is close to (c1/(4 pi)) theta^2 for small theta (Theorem 1.2(c)).
import numpy as np, math
from scipy.special import erf, zeta
rng = np.random.default_rng(7)
c1 = zeta(1.5)/(4*math.sqrt(math.pi)); h = 0.05; NS = 200000; B = 4000
thetas = np.array([0.5, 1.0, 2.0, 3.0]); res = {}
for T in (1, 2, 4, 8, 16, 32):
    x = np.arange(0, T+h/2, h); s = (x[:, None]+x[None, :])/2
    K = np.exp(-(x[:, None]-x[None, :])**2/2)*(erf(T-s)+erf(s))/2
    w, V = np.linalg.eigh(K); keep = w > 1e-13*w[-1]; L = (V[:, keep]*np.sqrt(w[keep]/2)).astype(np.float32)
    acc = np.zeros((2, len(thetas))); m2 = 0.0; mx = 0.0
    for _ in range(NS//B):
        g = rng.standard_normal((2, L.shape[1], B), dtype=np.float32); f = L@g[0]+1j*(L@g[1])
        inc = np.angle(f[1:]*np.conj(f[:-1])); phi = inc.sum(0)/(2*math.pi); mx = max(mx, np.mean(np.abs(inc) > 2.5))
        e = np.cosh(np.outer(thetas, phi))        # the law of Phi(T) is symmetric
        acc[0] += e.sum(1); acc[1] += (e*e).sum(1); m2 += (phi**2).sum()
    n = NS//B*B; mean = acc[0]/n; err = np.sqrt((acc[1]/n-mean**2)/n)/mean; res[T] = (np.log(mean), err, m2/n)
    print("T=%-3d Var Phi(T) = %.4f   l_T = %s   (statistical error %s)" % (T, m2/n, np.round(res[T][0], 4), np.round(err, 4)), flush=True)
print("theta                         ", thetas)
for T in (1, 2, 4, 8, 16): print("l_%d - 2 l_%d                    " % (2*T, T), np.round(res[2*T][0]-2*res[T][0], 4))
for T in (4, 8, 16): print("(l_%d - l_%d)/%d                " % (2*T, T, T), np.round((res[2*T][0]-res[T][0])/T, 5))
print("(c1/(4 pi)) theta^2            ", np.round(c1/(4*math.pi)*thetas**2, 5))
print("Var: (V_32-V_16)/16 = %.5f,  c1/(2 pi) = %.5f" % ((res[32][2]-res[16][2])/16, c1/(2*math.pi)))
