# Curated by Paata Ivanisvili
import mpmath as mp
from thm13b import maxu, Dlow
mp.mp.dps=30
rows=[(.0366,.03),(.03,.02),(.02,.008),(.008,.0002)]
for hi,lo in rows:
    s=1-2*maxu(.25,.75,lo); s4=mp.floor(s*10**3)/10**3; hi=mp.mpf(hi); a=hi/(1+hi)
    best=max((Dlow(mp.mpf(i)/1000,s4,hi),i) for i in range(20,80)); v=mp.mpf(best[1])/1000
    g=(s4-2*(1+hi)*v)/(2*(1-s4)); 
    print('(%.4f,%.4f] sigma_*(%.4f)=%s  use %.3f v=%.3f g=%.4f D=%.5f a=%.5f ratio %.3f'%(lo,hi,lo,mp.nstr(s,10),float(s4),float(v),float(g),float(best[0]),float(a),float(best[0]/a)))
# independent check of sigma_* : finite-difference-free formula, solve for zeros by different quadrature (Gauss-Chebyshev) and larger n
import numpy as np
def comb_n(S,n):
    e=np.array([x for s in S for x in s],dtype=np.longdouble); t=(2*np.arange(1,n+1,dtype=np.longdouble)-1)*np.pi/(2*n)
    A=np.zeros((2,2));r=np.zeros(2)
    for j,(l,rr) in enumerate(S):
        x=(l+rr)/2+(rr-l)/2*np.cos(t); g=np.ones(n,dtype=np.longdouble)
        for y in e:
            if y!=l and y!=rr: g=g/np.sqrt(np.abs(x-y))
        A[j,0]=np.sum(g*x);A[j,1]=np.sum(g);r[j]=-np.sum(g*x*x)
    p,q=np.linalg.solve(A,r); H=[]
    for j,(l,rr) in enumerate(S):
        x=np.linspace(0,1,200001)[1:-1]; xx=l+(rr-l)*np.sin(np.pi*x/2)**2; f=(xx*xx+p*xx+q)
        for y in e:
            if y!=l and y!=rr: f=f/np.sqrt(np.abs(xx-y))
        c=np.cumsum(f)*np.pi/200000; H.append(np.abs(c).max())
    return max(H)
for h in (.03,.02,.008,.0002): print(h,'check', 1-2*comb_n([(-.25,0.),(h,h+.75)],20000))
