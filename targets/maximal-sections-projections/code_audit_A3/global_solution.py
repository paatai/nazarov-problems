# Curated by Paata Ivanisvili
"""Section 6 of audit_hostile_A3.md: the global solution for d >= 7 from the Volterra equation  W G = 1/2 theta B_d q + R[G]  with positive kernels.
G = theta g_* from the power series of Lemma 6 of constructor_A2.md on (0,0.12], then step by step (midpoint rule).  Printed: min G, min W, min W^2/B_d q on (0.12,0.9], and the
residual of the original equation  max |Var g(St)(1-S^2)-1|  on [0.2,0.9], for two step sizes."""
import numpy as np
from math import pi, sqrt
from scipy.special import digamma
from positive_kernel_core import FK, mu, cd


def series(d, K=40):                                   # A, a_1, a_2, ...: Var(A log(St)+sum a_k (St)^{2k}) = 1/(1-S^2)
    dm = lambda s: mu(d, s)*(digamma((s+1)/2)-digamma((s+d-1)/2))/2
    from scipy.special import polygamma
    A = 1/sqrt((polygamma(1, .5)-polygamma(1, (d-1)/2))/4); a = [0.]
    for n in range(1, K):
        a.append((1-sum(a[j]*a[n-j]*(mu(d, 2*n)-mu(d, 2*j)*mu(d, 2*n-2*j)) for j in range(1, n)))/(2*A*(dm(2*n)-dm(0)*mu(d, 2*n))))
    return A, np.array(a)


def solve(d, n, S1=.9):
    h = S1/n; z = (np.arange(n)+.5)*h; G = np.zeros(n); u = (np.arange(20000)+.5)/20000; f = pi/2*u**4; w = np.cos(f)**(d-3)*u**3; w /= w.sum()      # graded towards the logarithmic singularity at 0
    tt = np.linspace(0, 1, 4001); rho = cd(d)*(1-tt**2)**((d-4)/2); Pt = np.concatenate([[0], np.cumsum((rho[1:]+rho[:-1])/2)/4000]); P = lambda t: np.interp(t, tt, Pt)
    A, ak = series(d); GS = lambda t: A+sum(2*k*ak[k]*t**(2*k) for k in range(1, 25))
    co = [1/mu(d, 2*k) for k in range(130)]; tq = lambda S: sum(2*k*S**(2*k)*co[k] for k in range(130)); q2 = lambda S: sum(S**(2*k)*co[k] for k in range(130)); psi = pi*(np.arange(48)+.5)/48; Wv = np.zeros(n)
    for i in range(n):
        S = z[i]; a = z[:i+1]/S*(1-1e-10); wt = np.full(i+1, h/S); wt[-1] /= 2
        if S < .12: G[i] = GS(S)
        else:
            F, H = FK(d, a[:, None], a[None, :], psi); r = F+a[None, :]/a[:, None]*(1-a[:, None]**2)*H; G[i] = G[i-1]
            for _ in range(80):
                new = (tq(S)/2+(wt*G[:i+1])@r@(wt*G[:i+1]))/np.dot(wt*P(a)/a, G[:i+1])
                if abs(new-G[i]) < 1e-11*max(1, new): break
                G[i] = new
        Wv[i] = np.dot(wt*P(a)/a, G[:i+1])
    res = 0                                            # Var g(St): with g(S)-g(St) = int_{St}^S G dz/z
    gint = np.concatenate([[0], np.cumsum(G*np.log((z+h/2)/np.maximum(z-h/2, 1e-300)))]); e = np.arange(n+1)*h
    def gg(y): return np.where(y > h, np.interp(np.log(np.maximum(y, 1e-300)), np.log(e[1:]), gint[1:]), gint[1]+A*np.log(np.maximum(y, 1e-300)/h))
    for S in np.linspace(.2, .895, 15):
        v = gg(S*np.sin(f)); res = max(res, abs((np.dot(w, v*v)-np.dot(w, v)**2)*(1-S*S)-1))
    return A, G.min(), Wv[z > .12].min(), min(Wv[i]**2/q2(z[i]) for i in range(n) if z[i] > .12), res


def identity(d, S=.2):                                # Lemma K for g_* itself (power series), Gauss quadrature: W G - R - 1/2 theta B_d q at S
    x, w = np.polynomial.legendre.leggauss(80); x = (x+1)/2; X = x*x*(3-2*x); Wt = w/2*6*x*(1-x); A, ak = series(d); GS = lambda t: A+sum(2*k*ak[k]*t**(2*k) for k in range(1, 25)); y, v = np.polynomial.legendre.leggauss(60)
    P = np.array([t*np.dot(v/2, cd(d)*np.maximum(1-(t*(y+1)/2)**2, 0)**((d-4)/2)) for t in X]); g = GS(S*X); F, H = FK(d, X[:, None], X[None, :], pi*(np.arange(300)+.5)/300); r = F+X[None, :]/X[:, None]*(1-X[:, None]**2)*H
    return np.dot(Wt, P/X*g)*GS(S)-(Wt*g)@r@(Wt*g)-sum(2*k*S**(2*k)/mu(d, 2*k) for k in range(1, 60))/2


print("identity of Lemma K for g_* at S=0.2, d=6..14:", " ".join("%.0e" % identity(d) for d in range(6, 15)))
for d in (7, 8, 9, 11, 14, 20):
    for n in (90, 180): print("d=%2d n=%3d: A=%.4f  min G=%.4f  min W=%.4f  min W^2/B_d q=%.4f  residual of Var g(St)=1/(1-S^2): %.1e" % ((d, n)+solve(d, n)), flush=True)
