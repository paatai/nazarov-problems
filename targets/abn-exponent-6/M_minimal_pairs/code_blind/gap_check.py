# Curated by Paata Ivanisvili
# sanity check of the final inequality for the gap theorem with exact integrals J, tail
import numpy as np
from scipy.integrate import quad
def Jint(b,c,D):   # int_D^b sqrt((b^2-s^2)/(s^2-c^2)) ds,  s = c cosh(t)
    t0=np.arccosh(D/c); t1=np.arccosh(b/c); f=lambda t: np.sqrt(max(b*b-(c*np.cosh(t))**2,0.)); return quad(f,t0,t1,limit=400)[0]
worst=-9
for G in (4,4.3,5,6,8,10,15,25,50,100):
    for l in (1,.7,.4,.1,1e-2,1e-4,1e-7):
        for th in (1,.5,.2,.1,.03,.01,1e-3,1e-4,1e-6,1e-9,1e-15,1e-30,1e-60):
            if G<4+.5*max(0,np.log(1/(100*th))): continue
            for rho in (1,.5,.1):
                om=th*l; q=((1+1/G)*(1+l/G))**.5; H=G+1+l
                if om>=(q-1)*rho: continue
                c=l/2; D=G+c; b=3*G*G*H*rho/om
                J=Jint(b,c,c*(1+1e-15)); tail=Jint(b,c,D); Phi=H*q/(4*J)+(H*rho*q/(J*om))**.5+q*tail/J
                assert J>=b*(np.log(4*b/c)-1.001)*(1-1e-9)
                if Phi>worst: worst=Phi; arg=(G,l,th,rho)
print('largest Phi (<=1 needed): %.4f at'%worst,arg)
G=np.linspace(4,4000,2000001); L=2*G+2*np.log(G)+np.log(G+2)+np.log(2400)-9.001; a1=(1+1/G)*(1-(2*G+1)**-2.)**-.5-1
m=np.log(4*G+2)-.0031-np.sqrt((1+1/G)*L/(3*G*G))-a1*(L-np.log(4*G)); print('(***) smallest margin %.4f at G=%.3f'%(m.min(),G[m.argmin()]),' G a1 max %.4f'%(G*a1).max(),' max (L-log4G)/G %.4f'%((L-np.log(4*G))/G).max())
