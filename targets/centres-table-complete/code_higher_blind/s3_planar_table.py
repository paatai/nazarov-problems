# Curated by Paata Ivanisvili
# Planar lemma: for all H in [1.5,2.2]:  (4/3+I(H))^2 >= q^2 (1-lam*g(H)),  lam=2/(1+sqrt(1+q^2 u^2)),
# G(h)=(h^3-e^3)/3-(h^2-e^2)/2, e=4/3, g=(8/81)/G(H), I(H)=int_e^H sqrt(1-G(x)/G(H)) dx.
# I and -g are increasing in H, so on [H1,H2] the left side is taken at H1 and the right side at H2.
# I(H) is bounded below by a lower Riemann sum: the integrand is decreasing in x (right end points).
import numpy as np
e=4/3
G=lambda h:(h**3-e**3)/3-(h**2-e**2)/2
def I_low(H,N=20000):
    s=np.arange(1,N+1)/N                      # x=H-(H-e)(1-s)^2, dense near H; lower sum on each cell = value at the right end times the length
    x=H-(H-e)*(1-s)**2; x0=np.r_[e,x[:-1]]
    v=np.sqrt(np.maximum(0,1-G(x)/G(H)-1e-13)); return float((v*(x-x0)).sum())-1e-10
Q=[(.6,1.855),(.8,1.83),(1.05,1.80),(1.5,1.76),(2.,1.70),(3.4,1.6)]
n=7000; Hs=np.linspace(1.5,2.2,n+1); E=np.array([4/3+I_low(h) for h in Hs]); g=(8/81)/G(Hs)
for um,q in Q:
    lam=2/(1+np.sqrt(1+(q*um)**2)); m=E[:-1]**2-q*q*(1-lam*g[1:])
    print('u<=%.2f q=%.3f: min over cells of LHS-RHS = %.5f at H=%.3f'%(um,q,m.min(),Hs[m.argmin()]),' case g>=1: 16/9+8/(3u)-q^2 = %.4f'%(16/9+8/3/um-q*q),' H>=2.2: (4/3+2/3*(2.2-4/3))-q=%.4f'%(4/3+2/3*(2.2-4/3)-q))
print('monotone check I:',bool((np.diff(E)>0).all()),' g(1.5)=%.6f'%g[0])
