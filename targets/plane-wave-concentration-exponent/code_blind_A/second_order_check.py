# Evidence only.  Density of closed nodal components for the stationary Gaussian field with
# spectral measure (1 + eta*cos(2*theta)) d sigma on the unit circle.  Rotation invariance and
# invariance under F -> cF give d kappa/d eta = 0 at eta = 0 (used in Section 4 of the report).
import sys, numpy as np
from scipy import ndimage
def sample_angles(rng, n, eta):
    out = np.empty(0)
    while out.size < n:
        t = rng.uniform(0, 2*np.pi, 2*n); u = rng.uniform(0, 1+eta, 2*n)
        out = np.concatenate([out, t[u < 1+eta*np.cos(2*t)]])
    return out[:n]
def run(seed, eta, nsamp, S=100.0, h=0.25, J=160):
    rng = np.random.default_rng(seed)
    x = np.arange(0, S+h/2, h)
    res = np.empty(nsamp)
    for i in range(nsamp):
        t = sample_angles(rng, J, eta)
        c = (rng.normal(size=J)+1j*rng.normal(size=J))/np.sqrt(J)
        Ex = np.exp(1j*np.outer(x, np.cos(t)))*c
        Ey = np.exp(1j*np.outer(np.sin(t), x))
        F = (Ex@Ey).real
        n = 0
        for sgn in (F > 0, F <= 0):
            lab, k = ndimage.label(sgn)
            edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
            n += k-np.count_nonzero(edge)
        res[i] = n/(S*S)
    return res
if __name__ == "__main__":
    part, nsamp = int(sys.argv[1]), int(sys.argv[2])
    for eta in (0.0, 0.25, 0.5, 0.75, 1.0):
        r = run(1000*part+int(100*eta), eta, nsamp)
        print("eta %.2f  density %.6f +- %.6f" % (eta, r.mean(), r.std()/np.sqrt(nsamp)), flush=True)
