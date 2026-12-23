# Evidence only.  Variance of the number of closed nodal components of the random plane wave in a
# square of side S.  Without the cancellation of Section 4.5, Step 6(i), the variance would grow
# like S^3; with it one expects S^2 up to logarithms.  For comparison: int (F^2-1) over the square,
# which is not invariant under F -> cF, has variance of order S^3.
import sys, numpy as np
from scipy import ndimage
def run(seed, S, nsamp, h=0.25):
    rng = np.random.default_rng(seed)
    x = np.arange(0, S+h/2, h); J = int(8*S)
    cnt = np.empty(nsamp); q = np.empty(nsamp)
    for i in range(nsamp):
        t = rng.uniform(0, 2*np.pi, J)
        c = (rng.normal(size=J)+1j*rng.normal(size=J))/np.sqrt(J)
        Ex = (np.exp(1j*np.outer(x, np.cos(t)))*c).astype(np.complex64)
        Ey = np.exp(1j*np.outer(np.sin(t), x)).astype(np.complex64)
        F = Ex.real@Ey.real-Ex.imag@Ey.imag
        n = 0
        for sgn in (F > 0, F <= 0):
            lab, k = ndimage.label(sgn)
            edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
            n += k-np.count_nonzero(edge)
        cnt[i] = n; q[i] = np.sum(F**2-1)*h*h
    return cnt, q
if __name__ == "__main__":
    part = int(sys.argv[1])
    for S, nsamp in ((25, 6000), (50, 4000), (100, 1500), (200, 300)):
        cnt, q = run(100*part+S, S, nsamp)
        np.savez("/tmp/var_%d_%d.npz" % (part, S), cnt=cnt, q=q)
        print("S %4d  samples %5d  mean/S^2 %.5f  Var(N)/S^2 %.5f  Var(int F^2-1)/S^3 %.4f"
              % (S, nsamp, cnt.mean()/S**2, cnt.var()/S**2, q.var()/S**3), flush=True)
