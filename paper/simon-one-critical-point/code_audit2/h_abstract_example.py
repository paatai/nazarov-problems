# Curated by Paata Ivanisvili
# Second paper audit N149 (paper III), Section 3: an energy of the form (3.1) (M=2, nu=1, D=6) that satisfies (P) but not (R):
#   E(u)=int (u''+2u^3)^2 dx = int (u''^2-12 u^2 u'^2+4 u^6) dx >= 0.  The scaled periodic solutions of u''=-2u^3, slowly modulated,
#   have compact support, E -> 0 and E/N -> 0.  So the assumption (R) cannot be dropped in Theorem 3.1.
import numpy as np
from scipy.special import ellipj
K=1.8540746773013719                      # K(m=1/2)
U=lambda s: ellipj(np.sqrt(2)*s,0.5)[1]   # cn(sqrt2 s | 1/2) solves U''=-2U^3
def lam(y): 
    r=np.zeros_like(y); m=np.abs(y)<1; r[m]=np.exp(1-1/(1-y[m]**2)); return r
s=np.linspace(-1,1,2001); h=s[1]-s[0]; d2=(U(s+1e-4)-2*U(s)+U(s-1e-4))/1e-8
print('max |U"+2U^3| =',np.max(abs(d2+2*U(s)**3)))
for L in (10,40,160,640):
    x=np.linspace(-L,L,int(4000*L/10)+1); dx=x[1]-x[0]
    l=lam(x/L); th=np.concatenate([[0],np.cumsum((l[1:]+l[:-1])/2*dx)])
    v=l*U(th)
    v1=np.gradient(v,dx,edge_order=2); v2=np.zeros_like(v); v2[1:-1]=(v[2:]-2*v[1:-1]+v[:-2])/dx**2
    E1=np.sum((v2+2*v**3)**2)*dx; E2=np.sum(v2**2-12*v**2*v1**2+4*v**6)*dx; N=np.sum(v2**2+v**6)*dx
    print(f'L={L:4d}: E={E1:.6f} (second form {E2:.6f})  N={N:.4f}  E/N={E1/N:.2e}')
