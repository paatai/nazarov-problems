# Curated by Paata Ivanisvili
# pointwise reflection test, monotone version. K=[-1/2,1/2]; far clusters given by distances (p,q,beta) right R0 and left L0; N arbitrary within 1/3 (free)
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
def m1(u0,u1,x,side):
    f=lambda s: 2/np.pi*np.arctan(np.sqrt(s/(1+s)*((.5+side*x)/(.5-side*x))))
    return f(u1)-f(u0)
def Ev(W,x,side):
    W=[(max(a,0.),b,w) for a,b,w in W if b>max(a,0.)+1e-12]
    if not W: return 0.
    pts=np.unique([p for w in W for p in (w[0],w[1])]); tot=0.
    for a,b in zip(pts[:-1],pts[1:]):
        m=.5*(a+b); w=max([z[2] for z in W if z[0]<m<z[1]],default=0.)
        if w>0: tot+=w*m1(a,b,x,side)
    return tot
def kextra(cl,xs):
    """cl clusters on one side, xs = x1*side. returns extra weights forced by far mirrors k (cover s in (1/2-xs,2qmax), k in [max(2/3,s),s+1/2-xs])"""
    if not cl: return []
    w=.5-xs; qm=max(c[1] for c in cl); s=w; ex=[]; g=0
    while s<2*qm-1e-9 and g<60:
        g+=1; lo=max(2/3,s); hi=max(2/3,s+w); 
        cand=[lo,hi]+[v for c in cl for v in (c[0],2*c[1]) if lo<=v<=hi]
        best=None
        for k in cand:
            pen=0.; new=[]
            for p,q,b in cl:
                a,bb=max(p,k/2),min(q,k)
                if bb>a+1e-12: new.append((k-bb,k-a,b)); pen+=b*(np.sqrt(k-a)-np.sqrt(max(k-bb,0.)))
            key=(pen/max(k-s+.02,.02),-k)
            if best is None or key<best[0]: best=(key,k,new)
        ex+=best[2]; s=max(best[1],s+1e-3)
    return ex
def cost(x1,R0,L0,shR=None,shL=None):
    R=list(R0)+[(0.,q-1,b) for p,q,b in R0]+[(0.,q-.5+x1,b) for p,q,b in L0]+kextra(R0,x1)
    L=list(L0)+[(0.,q-1,b) for p,q,b in L0]+[(0.,q-.5-x1,b) for p,q,b in R0]+kextra(L0,-x1)
    if shR is not None:   # single mirror with shift shR from right to left
        L+=[(0.,q-shR,b) for p,q,b in R0]; R+=[(0.,q-shR-.5+x1,b) for p,q,b in R0]
    if shL is not None:
        R+=[(0.,q-shL,b) for p,q,b in L0]; L+=[(0.,q-shL-.5-x1,b) for p,q,b in L0]
    return Ev(R,x1,1)+Ev(L,x1,-1)
XS=np.linspace(-1/6,1/6,13)
def bound(u,R0,L0):
    c=[cost(x,R0,L0) for x in XS]; v=max(u(x)+z for x,z in zip(XS,c)); w=v
    if R0 or L0:
        for x in (1/6+1e-9,.2,.25,.3,.4):
            for sd in (1,-1):
                b=9.
                for x1 in XS[::2]:
                    y1=x1*sd
                    if y1<1/3-x-1e-9: continue
                    b=min(b,u(x1)+(cost(x1,R0,L0,shR=x+y1) if sd>0 else cost(x1,R0,L0,shL=x+y1)))
                w=max(w,b)
    return w,v,c
uK=lambda x: np.sqrt(np.maximum(.25-x*x,0.))
if __name__=='__main__':
    from ubd import ubd
    import time
    for d in (.05,.2,1.):
        t=time.time(); print('delta',d,'excess (2 cost - f)/f of the pointwise reflection test, K alone')
        for f in (.05,.1,.2,.3,.4,.5,.6):
            row=[]
            for p in (.02,.05,.1,.2,.3,.4,.6,.8,1.,1.5,2.,3.,5.):
                if p+f<=1/3: row.append(-1.); continue
                T=[(-1.,0.),(p,p+f)]; tot=1+f; b=ubd([(l/tot,r/tot) for l,r in T],d)[1]*tot
                w,v,c=bound(uK,[(p,p+f,b)],[]); row.append((2*w-1-f)/f)
            print('f %.2f'%f,' '.join('%6.2f'%z for z in row),flush=True)
        print('time %.1f'%(time.time()-t))
