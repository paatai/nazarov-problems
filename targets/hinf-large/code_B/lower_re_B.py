"""Check of Proposition B.10 (real-part form lower bound) for the system psi_j=(2/n)^{1/2}(cos a_j + z sin a_j), a_j = pi j/n.
(i) dual norm d(a) = max_{0<=x<=1} x|cos a| + (1-x^2)|sin a| >= sqrt(3)/2 (Schur region for (h(0), h'(0)));
(ii) min over (x,y) of r = |(x,y)| subject to |x cos a_j + y sin a_j| >= 1/sqrt2 for all j equals 1/(sqrt2 sin(pi/(2n)))."""
import numpy as np
xs = np.linspace(0, 1, 200001)
al = np.linspace(0, np.pi, 20001)
d = np.array([np.max(xs * abs(np.cos(a)) + (1 - xs**2) * abs(np.sin(a))) for a in al[::20]])
print("min_a d(a) =", d.min(), " sqrt(3)/2 =", np.sqrt(3) / 2)
for n in [2, 3, 6, 10, 50, 200]:
    aj = np.pi * np.arange(1, n + 1) / n
    th = np.linspace(0, np.pi, 400001)
    worst = np.min(np.abs(np.cos(aj[None, :] - th[:, None])), axis=1)   # min_j |cos(a_j - theta)|
    rmin = (1 / np.sqrt(2)) / worst.max()
    beta_n = np.sqrt(3 / (2 * n))
    print(f"n={n:4d}  r_min={rmin:.6f}  1/(sqrt2 sin(pi/2n))={1/(np.sqrt(2)*np.sin(np.pi/(2*n))):.6f}  "
          f"sqrt2 n/pi={np.sqrt(2)*n/np.pi:.6f}  r_min*beta_n^2={rmin*beta_n**2:.6f}  (3/(sqrt2 pi)={3/(np.sqrt(2)*np.pi):.6f})")
