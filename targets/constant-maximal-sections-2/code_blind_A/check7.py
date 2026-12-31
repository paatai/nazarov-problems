# Curated by Paata Ivanisvili
# Lemma 4, high degrees: does the minimum of the quotient level off?  Comparison with the explicit bound of the
# boundary (half-plane) regime:  h(s)=int_0^inf F(s+v)^2 v^{al-1}dv, |h|<=(1+sigma)^{-(2q-al)}  =>  F^2 = D^{al} h / Gamma(al).
import numpy as np, sys
from scipy.optimize import minimize
from scipy.special import gammaln, gamma
sys.argv=['x']
src=open('check6.py').read()
src=src[:src.index('for d in (3, 4, 5):')]
exec(src)
def warm(d,Ks,P=24,tr0=6):
    al=(d-2)/2;q=d+1
    best=None;xb=None;nb=None
    out=[]
    for K in Ks:
        n,fg,true=make(d,K,P)
        starts=[]
        if xb is not None:
            z=np.zeros(2*n);z[:nb]=xb[:nb];z[n:n+nb]=xb[nb:];starts.append(z+1e-3*rng.normal(size=2*n))
            # concentrated profile stretched to the new degree range
            c=xb[:nb]+1j*xb[nb:]; grid=np.linspace(0,1,nb); g2=np.linspace(0,1,n)
            ci=np.interp(g2,grid,c.real)+1j*np.interp(g2,grid,c.imag); starts.append(np.concatenate([ci.real,ci.imag]))
        for _ in range(tr0): starts.append(rng.normal(size=2*n)*np.concatenate([rng.random(n)<.7]*2))
        bv=1e9
        for x0 in starts:
            res=minimize(fg,x0,jac=True,method='L-BFGS-B',options=dict(maxiter=800))
            v=true(res.x)
            if v<bv: bv=v;bx=res.x
        xb=bx;nb=n;out.append((K,round(bv,4)));print(d,out,flush=True)
    return out
for d in (4,5):
    al=(d-2)/2;q=d+1
    # T(f^2) ~ 2^al*Gamma(al+1/2)/sqrt(pi) * I^al(F^2) in the boundary regime
    fac=2**al*gamma(al+.5)/np.sqrt(np.pi)
    # |D^al h| <= C (1+sigma)^{-2q}: integer al by Cauchy; general al: D^al = I^{k-al} D^k, k=ceil(al)
    k=int(np.ceil(al)); x=k/(2*q-al+k)
    C=gamma(k+1)*x**(-k)*(1-x)**(-(2*q-al))
    if k>al: C*=gamma(2*q-al+k-(k-al))/gamma(2*q-al+k)   # I^{k-al} of (1+sigma)^{-(2q-al+k)}
    print('d=%d: explicit lower bound in the boundary regime %.4f'%(d,fac/C))
    warm(d,(20,40,80))
