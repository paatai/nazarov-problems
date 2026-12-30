# Curated by Paata Ivanisvili
# numerical exploration for Theorem Q, one factor, n zeros of the sine near I, t_* = right end tau of I
import numpy as np
from scipy.optimize import minimize
GX,GW=np.polynomial.legendre.leggauss(40)
def om(x,e): return (2/np.pi)*np.arcsin(np.sqrt(np.clip(x/e,0,1)))      # distribution function of the arcsine law on [0,e]
def piece(x0,x1,c,delta,e):
    """int_{x0}^{x1} log( sin|x-c| / sin delta ) d omega , c = x0 or x1 ; substitution x=e sin^2(phi/2)"""
    if x1-x0<1e-7*e: return 0.0
    f0=2*np.arcsin(np.sqrt(min(max(x0/e,0),1))); f1=2*np.arcsin(np.sqrt(min(max(x1/e,0),1)))
    fc=f0 if c==x0 else f1
    # grade towards the singular end : phi = fc + (other-fc)*s^4
    other=f1 if c==x0 else f0
    s=(GX+1)/2; phi=fc+(other-fc)*s**4; w=GW/2*4*s**3*abs(other-fc)
    x=e*np.sin(phi/2)**2
    d=np.abs(e*np.sin((other-fc)*s**4/2)*np.sin((phi+fc)/2))
    return np.sum(w*np.log(np.sin(np.minimum(d,np.pi/2))/np.sin(delta)))/np.pi
def U(par,n,delta,confB):
    """par: p_1,q_1,g_1,p_2,q_2,...,p_n,q_n,(g_n) all in [0,1] scaled ; returns margin log(4L/e)-U"""
    v=np.clip(par,0,1); k=0; x=0; val=0; seg=[]
    for j in range(n):
        p=v[k]*delta;q=v[k+1]*delta;k+=2
        g=(v[k]*(np.pi-2*delta) if (j<n-1 or confB) else 0.0)
        if j<n-1 or confB: k+=1
        seg.append((p,q,g))
    e=sum(a+b+c for a,b,c in seg)
    if e<1e-9: return 9.0
    for p,q,g in seg:
        val+=piece(x,x+p,x+p,delta,e); x+=p
        val+=piece(x,x+q,x,delta,e); x+=q+g
    tau=(n-1)*np.pi+(np.pi-delta if confB else delta)          # distance from z_1 to t_*
    L=tau+seg[0][0]
    return np.log(4*L/e)+val
if __name__=="__main__":
    rng=np.random.default_rng(0)
    for n in (1,2,3,4):
        for confB in (False,True):
            best=(9,)
            for delta in (0.1,0.4,0.8,1.1,1.3,1.45,np.pi/2):
                m=2*n+(n-1)+(1 if confB else 0)
                for rep in range(5):
                    x0=rng.random(m)*(10.0**(-2*rng.random()) if rep%2 else 1)
                    r=minimize(U,x0,args=(n,delta,confB),method='Nelder-Mead',options=dict(maxiter=900,xatol=1e-7,fatol=1e-10))
                    if r.fun<best[0]: best=(r.fun,delta,np.round(np.clip(r.x,0,1),4))
            print("n",n,"confB",confB,"min margin",best,flush=True)
