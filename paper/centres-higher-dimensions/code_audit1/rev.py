# Curated by Paata Ivanisvili
# Paper audit 1 (centres-higher-dimensions): bodies of revolution {|x'| <= r(y)}, 0 <= y <= 1, r concave and piecewise linear, in R^d.
# Quotients of the two sides in Theorem 1 (s,b), Theorem 3 (b,o) and for (g,o), relative to the mean width; and Theorem 4, Theorem 6(a). Hill climbing. Evidence only.
import numpy as np, sys
from scipy.special import gamma
from scipy.optimize import minimize_scalar
th=(np.arange(4000)+.5)*np.pi/4000
def Em(d,f): w=np.sin(th)**(d-2); return (f*w).sum()/w.sum()
def bod(d,y,r):
    n=d-1; h=np.max(y[:,None]*np.cos(th)+r[:,None]*np.sin(th),0); w=2*Em(d,h); s=d*Em(d,h*np.cos(th))
    dy=np.diff(y); t=(np.polynomial.legendre.leggauss(12)[0]+1)/2; q=np.polynomial.legendre.leggauss(12)[1]/2
    Y=y[:-1,None]+dy[:,None]*t; R=r[:-1,None]+np.diff(r)[:,None]*t; L=np.sqrt(1+(np.diff(r)/dy)**2)[:,None]*dy[:,None]*q
    A=(n*R**(n-1)*L); a0,a1=r[0]**n,r[-1]**n; b=((A*Y).sum()+a1*y[-1]+a0*y[0])/(A.sum()+a0+a1); V=R**n*dy[:,None]*q; g=(V*Y).sum()/V.sum()
    F=lambda c:np.max((y-c)**2+r*r); o=minimize_scalar(F,bounds=(0,1),method='bounded',options=dict(xatol=1e-10)); R0=np.sqrt(o.fun); return s,b,g,o.x,R0,w
def quot(d,y,r):
    s,b,g,o,R,w=bod(d,y,r); ga=gamma(d/2)/np.sqrt(np.pi)/gamma((d+1)/2); l=(d-2)/(2*d*ga)
    return np.array([abs(s-b)/w/l,abs(b-o)/w/l,abs(g-o)/w/((d-1)/(2*(d+1)*ga)),(R*R+(s-o)**2)/(w/2/ga)**2,abs(b-o)/R/(1-1/(2*d))])
def conc(r,y):
    # least concave majorant on the nodes
    st=[]
    for i in range(len(y)):
        while len(st)>1 and (r[st[-1]]-r[st[-2]])*(y[i]-y[st[-2]])<=(r[i]-r[st[-2]])*(y[st[-1]]-y[st[-2]]): st.pop()
        st.append(i)
    return np.interp(y,y[st],r[st])
rng=np.random.default_rng(3); T0=float(sys.argv[1]) if len(sys.argv)>1 else 1
for d in (3,4,5,6,8,10,11,12,13,20):
    top=np.zeros(5); arg=None
    for j in range(3):
        for rep in range(int(4*T0)):
            m=int(rng.integers(5,14)); y=np.linspace(0,1,m)**rng.choice([.5,1,2]); sc=10**rng.uniform(-2.5,0); r=conc(sc*rng.random(m),y)+1e-9; f=quot(d,y,r); h=.5
            for it in range(500):
                rr=conc(np.maximum(1e-9,r*np.exp(h*rng.normal(size=m)*(rng.random(m)<.4))),y); q=quot(d,y,rr)
                if (q>top).any():
                    if q[1]>top[1]: arg=(rr.max(),rr[0]/rr.max(),rr[-1]/rr.max())
                    top=np.maximum(top,q)
                if q[j]>f[j]: r,f,h=rr,q,min(1,h*1.3)
                else: h=max(1e-3,h*.96)
    print('d=%2d  s-b %.4f   b-o %.4f   g-o %.4f   (R^2+so^2)/W^2 %.5f   b-o/R %.4f   | best b-o: max r %.4f, r(0)/max %.2f, r(1)/max %.2f'%(d,*top,*arg),flush=True)
