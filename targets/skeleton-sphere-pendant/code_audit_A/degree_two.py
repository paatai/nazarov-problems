# Supplement S2: for every N >= 4 the configuration given by the four zeros of
#   F(Y) = 1 - (N/2-eta) Y^2 + N sqrt((N-2)/6) Y^3 - (N(N-2)/8) Y^4
# and N-4 points at (or near) infinity has, for small eta > 0, a local maximum of degree exactly two at Y = 0.
import numpy as np, subprocess, sys
from numpy.polynomial import polynomial as Po
def F(N, eta): return np.array([1, 0, -(N/2-eta), N*np.sqrt((N-2)/6), -N*(N-2)/8])
def run(N, eta, mode="-2", pert=0, seed=0):
    rng = np.random.default_rng(seed); r = Po.polyroots(F(N, eta)); r = r+pert*(rng.normal(size=4)+1j*rng.normal(size=4))*np.abs(r)
    pts = ["%.17g %.17g" % (z.real, z.imag) for z in r]
    for k in range(N-4): pts.append("inf inf" if k == 0 else "%.17g %.17g" % (300*np.cos(2*np.pi*k/(N-4)), 300*np.sin(2*np.pi*k/(N-4))))
    return subprocess.run(["/tmp/aud069/skel2", str(N), "1", "1", mode], input=" ".join(pts), capture_output=True, text=True).stdout.split("\n")[0 if mode == "-2" else slice(None)]
if __name__ == "__main__":
    for N in range(4, 13):
        B, b3 = N*(N-2)/8, N*np.sqrt((N-2)/6); c2 = -B-N*(N-2)/8+9*b3**2/(4*N); r = Po.polyroots(F(N, 0)); real = np.sort(r[abs(r.imag) < 1e-9].real)
        x = np.linspace(real[0], real[1], 4001)[1:-1]; Ux = Po.polyval(x, Po.polyder(F(N, 0)))/Po.polyval(x, F(N, 0))-N*x/(1+x**2)
        print("N=%d  c2=%.3f (>0)  real zeros %.4f, %.4f  max of U_x/x between them %.3f (<0)" % (N, c2, real[0], real[1], np.max(Ux[abs(x) > 1e-3]/x[abs(x) > 1e-3])))
        for eta in (.05, .02, .005): print("     eta=%.3f:" % eta, run(N, eta).strip(), "| all points moved by about 1e-5:", run(N, eta, pert=1e-5, seed=N).strip())
    print("N=4, eta=0.02, all critical points:"); print("\n".join(run(4, .02, "-1"))); print("the same after a random perturbation of size 1e-4 (no symmetry):"); print("\n".join(run(4, .02, "-1", 1e-4, 5)))
