# Supplement S3: isthmuses for every N >= 13.  n = floor((N-1)/2), m = N-1-2n; p = sum_{k<=n, k=n mod 2} (2k+1) P_k ; h = int_0^x (p^2+eps);
# h(x)/x = R(1-2x^2);  R(cos t) = const * prod |e^{it}-beta_j|^2, |beta_j|<1.  A = {1, beta_j, 1/conj(beta_j)} and m points at infinity,
# spherical chart z/rho, rho^2 = N/(n+1/2)-1.  Claim: the unit circle is invariant and -1 is a loop saddle (both ends at 1).
import numpy as np, subprocess, sys
from fractions import Fraction as Fr
from numpy.polynomial import legendre as Le, polynomial as Po
def build(N, eps):
    n = (N-1)//2; m = N-1-2*n; c = np.array([(2*k+1) if (k-n) % 2 == 0 else 0 for k in range(n+1)], float); p = Le.leg2poly(c)
    h = Po.polyint(Po.polyadd(Po.polymul(p, p), [eps])); r = h[1::2]                  # h(x)/x = sum r_k x^{2k},  x^2 = (1-c)/2
    R = np.zeros(1)
    for k in range(n, -1, -1): R = Po.polyadd(Po.polymul(R, [.5, -.5]), [r[k]])
    z = Po.polyroots(R[:n+1]).astype(complex); b = z-np.sqrt(z*z-1); b = np.where(abs(b) < 1, b, 1/b)
    return n, m, h, b, np.sqrt(N/(n+.5)-1)
def check(N, eps):
    n, m, h, b, rho = build(N, eps); th = np.linspace(0, 2*np.pi, 20002)[1:-1]; z = np.exp(1j*th)[:, None]
    A = np.concatenate([[1], b, 1/b.conj()]); d = np.sum(1/(z-A), 1)*z[:, 0]                             # z P'/P
    Ur = d.real-N/(1+rho**2); Ut = -d.imag; x = np.sin(th/2); pred = Po.polyval(x, Po.polyder(h))/Po.polyval(x, h)*np.cos(th/2)/2
    Lam = (2*n+1)*(1-(2*n+1)/(2*N)); q = Po.polyval(1, Po.polyder(h))/Po.polyval(1, h)/4
    return n, m, abs(b).max(), abs(Ur).max(), abs(Ut-pred).max()/abs(pred).max(), bool(np.all(Ut[th < np.pi-1e-9] > 0)), q, Lam, A/rho
def skel(N, A, m, pert=0, seed=0):
    rng = np.random.default_rng(seed); A = A*(1+pert*(rng.normal(size=len(A))+1j*rng.normal(size=len(A))))
    pts = ["%.17g %.17g" % (w.real, w.imag) for w in A]+["inf inf"]*m
    return subprocess.run(["/tmp/aud069/skel2", str(N), "1", "1", "-2"], input=" ".join(pts), capture_output=True, text=True).stdout.split("\n")[0]
if __name__ == "__main__":
    for N in range(13, 41):
        n = (N-1)//2; Lf = Fr(2*n+1)*(1-Fr(2*n+1, 2*N)); gap = Fr((n+1)*(n+2), 8)-Lf; sg = (n+1)*(n+2)/2
        eps = .6*(sg**2-4*float(Lf)*sg)/(4*float(Lf)-1)          # 60 percent of the largest admissible eps: (sg^2+eps)/(sg+eps) > 4 Lambda
        n, m, bm, e1, e2, mono, q, Lam, A = check(N, eps)
        print("N=%d n=%d m=%d: sigma/4-Lambda = %s > 0 (limit eps->0); eps=%.3g: -U_tt(s)=%.4f, U_rr(s)=%.4f; max|beta|=%.3f; |U_r| on the circle %.0e; U_t formula error %.0e; monotone %s" % (N, n, m, gap, eps, q, q-Lam, bm, e1, e2, mono)
              + ("  | skeleton: "+skel(N, A, m)+"; perturbed 1e-9: "+skel(N, A, m, 1e-9, N) if N in (13, 15, 17) else ""), flush=True)
