# Curated by Paata Ivanisvili
"""Step 1 in the proof of Lemma 11 for d = 7 (odd: Gamma is an integral), exactly as in the text: S_0=0.4, S_1'=0.9, sigma=0.2, h=sigma/N,
g^0=1 on (0,h], g^0=(-1)^j a on (jh,(j+1)h] up to sigma, Q^0=W^2-Gamma there, Q^0=a^2+B_7[zeta e_sigma] to the right of sigma, and g^0 solves
g=x_0+s sqrt(Q^0+Gamma[g]).  Product integration, g constant on cells of length h/n0.  Printed: sup|x_i|, sup|Gamma|, sup|Q^0-a^2| on (sigma,0.9],
min W^2, and max|V_7(g^0)/q-1| on [0.4,0.9] (the claim q^0=q; the size of the last number is the discretization error)."""
import numpy as np, sys
from math import pi, gamma as Gam
mu = lambda n: Gam(n+.5)*Gam(3)/(Gam(n+3)*Gam(.5))
a2 = lambda S: sum(S**(2*n)/mu(n) for n in range(160))
F = [lambda f: 2/pi*f, lambda f: 4/pi*(f/2+np.sin(2*f)/4), lambda f: 16/(3*pi)*(3*f/8+np.sin(2*f)/4+np.sin(4*f)/32)]      # A_3, A_5, A_7
Pf = lambda x0, x1, x2: 2*x0*x2+4*x1**2-8*x0*x1+3*x0**2
k0 = lambda t: 1/np.sqrt(1-t*t)-1                      # int k', int tau k'
k1 = lambda t: t/np.sqrt(1-t*t)-np.arcsin(t)


def Bint(zs, b, S):                                    # int_0^S b(z) k'(z/S) dz/S, b linear between the points zs, b(S)=0 and b constant below zs[0]
    t = zs/S; r = b[0]*(k0(t[0])-0)
    if len(zs) > 1:
        dk0, dk1, dt = np.diff(k0(t)), np.diff(k1(t)), np.diff(t); r += np.sum(b[:-1]*dk0+(b[1:]-b[:-1])/dt*(dk1-t[:-1]*dk0))
    u = t[-1]; return r+b[-1]/(1-u)*(pi/2-(np.sqrt((1-u)/(1+u))+np.arcsin(u)))


def run(N, n0, sig=.2, S1=.9, S0=.4):
    h = sig/N; dl = h/n0; n = int(round(S1/dl)); mid = (np.arange(n)+.5)*dl; edge = np.arange(n+1)*dl; g = np.zeros(n); X = np.zeros((3, n)); G = np.zeros(n); Q = np.zeros(n)
    sg = np.where((np.arange(n)//n0) % 2 == 0, 1., -1.); ns = N*n0; a = np.sqrt(a2(mid)); ph = lambda S, i: np.arcsin(np.minimum(edge[:i+2]/S, 1.))
    st = lambda t: np.clip(t, 0, 1)**5*(126-420*np.clip(t, 0, 1)+540*np.clip(t, 0, 1)**2-315*np.clip(t, 0, 1)**3+70*np.clip(t, 0, 1)**4)
    L = S0-1.5*sig; dst = lambda t: 630*np.clip(t, 0, 1)**4*(1-np.clip(t, 0, 1))**4; d2 = lambda t: 2520*np.clip(t, 0, 1)**3*(1-np.clip(t, 0, 1))**3*(1-2*np.clip(t, 0, 1))
    def gam(i, x):
        S = mid[i]; c = x[2]; P0 = Pf(x[2]-c, x[1]-c, x[0]-c)
        if i == 0: return P0
        return P0+Bint(mid[:i], P0-Pf(X[2, :i]-c, X[1, :i]-c, X[0, :i]-c), S)
    Th = np.zeros(n)
    for i in range(n):
        S = mid[i]; f = ph(S, i); w = np.array([np.diff(Fk(f)) for Fk in F])
        if i < ns:
            g[i] = 1. if i < n0 else sg[i]*a[i]; X[:, i] = w@g[:i+1]; G[i] = gam(i, X[:, i]); Q[i] = (g[i]-X[2, i])**2-G[i]
        else:
            e3, e5, e7 = np.array([np.diff(Fk(np.arcsin(edge[:ns+1]/S))) for Fk in F])@(a[:ns]**2-Q[:ns])
            t = (S-1.5*sig)/L; z0, z1, z2 = st(t), S*dst(t)/L, S*dst(t)/L+S*S*d2(t)/L**2                 # zeta, theta zeta, theta^2 zeta
            Th[i] = z0*e3+z1/2*e5+z1/4*e7+.5*(z2/4*e7+z1/4*4*(e5-e7))
            Q[i] = a[i]**2+(Th[i]+Bint(mid[:i], Th[i]-Th[:i], S) if t > 0 else 0)
            past = w[:, :i]@g[:i]; g[i] = g[i-1]*(1 if i % n0 else -1)
            for _ in range(30):
                x = past+w[:, i]*g[i]; G[i] = gam(i, x); new = x[2]+sg[i]*np.sqrt(Q[i]+G[i])
                if abs(new-g[i]) < 1e-13: break
                g[i] = new
            g[i] = new; X[:, i] = past+w[:, i]*g[i]
    r = slice(ns, n); W2 = (g-X[2])**2; V = np.array([np.diff(F[2](ph(mid[i], i)))@g[:i+1]**2 for i in range(n)])-X[2]**2; j = mid > S0
    print("N=%3d h=%.4f cells/h=%d: sup|x_0|=%.4f sup|x_1|=%.4f sup|x_2|=%.4f  sup|Gamma|=%.4f sup|Q^0-a^2|=%.4f  min W^2=%.4f min W^2/a^2=%.4f  max|V(1-S^2)-1| on [0.4,0.9]: %.1e"
          % (N, h, n0, *(np.abs(X[k, r]).max() for k in (2, 1, 0)), np.abs(G[r]).max(), np.abs(Q[r]-a[r]**2).max(), W2[r].min(), (W2[r]/a[r]**2).min(), np.abs(V[j]*(1-mid[j]**2)-1).max()), flush=True)


for N, n0 in ((4, 40), (4, 80), (8, 40), (8, 80), (16, 40), (32, 24)): run(N, n0)
