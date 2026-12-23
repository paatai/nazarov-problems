"""Curated by Paata Ivanisvili
Hostile audit A, N116.  Section 8: Lemma 9 (near-invariant functions) and Lemma 10 (b),(c) in the complex domain.
"""
import numpy as np
rng = np.random.default_rng(8)
def k(s, q): return 2*np.arctan(q/(2+q)) if s > 0 else 2*np.arctan(q/(2-q))
def K(s, t): a = np.tan(t/2); return 2*a/(1-a) if s > 0 else 2*a/(1+a)
def F(s, d, y, P): P1 = P+d*np.sin(4*y); return y+k(s, d*P1), P1

print("Lemma 9: H0 = P^2/2+cos(4y)/4, h1 = P sin(4y)/2 - s P^3/6 (computed by hand from the two shears)")
y = rng.uniform(0, 1.5, 4000)+1j*rng.uniform(-.25, .25, 4000); P = rng.uniform(-2, 2, 4000)+0j
for s in (1, -1):
    H0 = lambda y, P: P**2/2+np.cos(4*y)/4
    h1 = lambda y, P: P*np.sin(4*y)/2-s*P**3/6
    for d in (.08, .04, .02, .01):
        y1, P1 = F(s, d, y, P)
        e0 = abs(H0(y1, P1)-H0(y, P)).max()/d**2; e1 = abs(H0(y1, P1)+d*h1(y1, P1)-H0(y, P)-d*h1(y, P)).max()/d**3
        print(f"  type {s:+d} delta={d:5.3f}  sup|D_0|/delta^2 = {e0:7.3f}   sup|D_1|/delta^3 = {e1:7.3f}")

def series(s, d, M=60):
    """coefficients of calY_s by the recursion (3.2) (plain power series arithmetic)"""
    kap = 2*np.arcsinh(d); lam = np.exp(-kap); c = np.zeros(M+1); c[1] = 1; lp = lam**np.arange(M+2)
    def Kser(D):
        T = np.zeros(M+1); Q = np.zeros(M+1); R = np.zeros(M+1); R[0] = 1
        for n in range(1, M+1):
            T[n] = sum(j*D[j]/2*R[n-j] for j in range(1, n+1))/n; R[n] = sum(T[j]*T[n-j] for j in range(1, n))
        for n in range(1, M+1): Q[n] = 2*T[n]+s*sum(T[j]*Q[n-j] for j in range(1, n))
        return Q
    for it in range(M):
        D1 = -lp[:M+1]*(1-lp[:M+1])*c; D0 = -(1-lp[:M+1])*c; Z = 4*lp[:M+1]*c
        A, B = Kser(D1), Kser(D0); S = np.zeros(M+1); C = np.zeros(M+1); C[0] = 1
        for n in range(1, M+1):
            S[n] = sum(j*Z[j]*C[n-j] for j in range(1, n+1))/n; C[n] = -sum(j*Z[j]*S[n-j] for j in range(1, n+1))/n
        for n in range(2, M+1): c[n] = (-((A[n]-D1[n])-(B[n]-D0[n]))+d*d*(S[n]-Z[n]))/((1-lp[n-1])*(1-lp[n+1]))
        if it > 25 and False: break
    return c, kap, lam
print("Lemma 10(b): leaving curve of (pi/2,0) continued by the map; complex starting points |Im tau| <= 0.15")
for s in (1, -1):
    for d in (.2, .1, .05, .025):
        c, kap, lam = series(s, d, 40)
        Y = lambda z: np.polyval(c[::-1], z)
        rho = 0.25; Re = np.linspace(np.log(rho)/kap-1.0/d, np.log(rho)/kap, 41); Im = np.linspace(-.3, .3, 25)/kap   # Im tau = kap*Im x/2
        z = np.exp(kap*(Re[:, None]+1j*Im[None, :])); y = np.pi/2-Y(z); P = K(s, Y(lam*z)-Y(z))/d
        w0 = abs((P+np.sin(2*y))/d).max(); worst = 0; mr = 9; ymin = 9; n = 0
        while (-0.5*np.log(np.tan(y))).real.min() < 1.2:          # down to |tan y| about e^{-2.4}=0.09
            y, P = F(s, d, y, P); n += 1
            tau = -0.5*np.log(np.tan(y)); ok = tau.real < 1.3
            worst = max(worst, abs((P+np.sin(2*y))/d)[ok].max()); mr = min(mr, abs(np.sin(2*y))[ok].min()); imt = abs(tau.imag[ok]).max()
        print(f"  type {s:+d} delta={d:5.3f} steps={n:4d}  sup|P+sin2y|/delta: start {w0:6.3f}, along the way {worst:6.3f}   max|Im tau|={imt:5.3f}  inf|sin 2y|={mr:5.3f}")
