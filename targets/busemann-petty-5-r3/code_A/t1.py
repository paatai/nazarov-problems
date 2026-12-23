# Curated by Paata Ivanisvili
from lab import *
import sys
def bodies():
    rng=np.random.default_rng(5); B={}
    I=np.eye(3)
    B['cube']=Body(I,np.ones(3))
    B['octa']=Body(np.array([[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1.]]),np.ones(4))
    f=(1+5**.5)/2
    ico=np.array([[0,1,f],[0,-1,f],[1,f,0],[-1,f,0],[f,0,1],[-f,0,1]]); ico/=np.linalg.norm(ico,axis=1)[:,None]
    dod=[]
    from itertools import product
    for a in product((1,-1),repeat=3): dod.append(a)
    for a in product((1,-1),repeat=2): dod+= [(0,a[0]/f,a[1]*f),(a[0]/f,a[1]*f,0),(a[0]*f,0,a[1]/f)]
    dod=np.array(dod,float); dod/=np.linalg.norm(dod,axis=1)[:,None]; dod=dod[(dod@np.array([1,.123,.0157]))>0]
    B['dodeca(12)']=Body(ico,np.ones(6)); B['icosa(20)']=Body(dod,np.ones(10))
    ball=fib(220)
    for d in (16,20,24,28,31.7): 
        far=ball[(np.abs(ball@ico.T).max(1)<np.cos(np.radians(d-1)))]
        B['ball-12caps%g'%d]=Body(np.r_[ico,far],np.r_[np.full(6,np.cos(np.radians(d))),np.full(len(far),.9985)])
    for d in (16,20.9):
        far=ball[(np.abs(ball@dod.T).max(1)<np.cos(np.radians(d-1)))]
        B['ball-20caps%g'%d]=Body(np.r_[dod,far],np.r_[np.full(10,np.cos(np.radians(d))),np.full(len(far),.9985)])
    for d in (20,30,45):
        far=ball[(np.abs(ball@I.T).max(1)<np.cos(np.radians(d-1)))]
        B['ball-6caps%g'%d]=Body(np.r_[I,far],np.r_[np.full(3,np.cos(np.radians(d))),np.full(len(far),.9985)])
    for d in (15,25):
        far=ball[np.abs(ball[:,2])<np.cos(np.radians(d-1))]
        B['ball-2caps%g'%d]=Body(np.r_[I[2:],far],np.r_[np.cos(np.radians(d)),np.full(len(far),.9985)])
    # bicone and cylinder with round base
    t=np.linspace(0,np.pi,24,endpoint=False); c=np.stack([np.cos(t),np.sin(t),0*t],1)
    B['cylinder']=Body(np.r_[c,I[2:]],np.ones(25))
    t=np.linspace(0,2*np.pi,48,endpoint=False); c=np.stack([np.cos(t),np.sin(t),0*t+1],1); B['bicone']=Body(c,np.ones(48))
    B['rhombic12']=Body(np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1.]]),np.ones(6))
    for k in (4,6,8,12,20):
        for j in range(3):
            N=rng.normal(size=(k,3)); N/=np.linalg.norm(N,axis=1)[:,None]; B['randpoly%d.%d'%(k,j)]=Body(N,rng.uniform(.9,1,k))
            B['randhull%d.%d'%(k,j)]=Body.hull(N)
    return B
if __name__=='__main__':
    rng=np.random.default_rng(1)
    for name,K in bodies().items():
        K=pos(K); q,_=np.linalg.qr(rng.normal(size=(3,3)))
        d=data(K,1500,360,q); ph,ps,a=np.log(d['r']),np.log(d['h']),np.log(d['A']); m=lambda f:f-f.mean(); ph,ps0,a=m(ph),ps-ps.mean(),m(a)
        v=(ph**2).mean(); e=lambda x,y:(x*y).mean(); g=lambda x,y:np.sum(x*y,1).mean(); G,P,Q=d['gphi'],d['gpsi'],d['ga']
        gg=g(G,G); H=ps0+a
        print('%-16s R/r %.3f |phi| %.3f | p %.3f s %.3f <phi,a> %.3f |a|2 %.3f |H|2 %.3f | grad: psi/phi %.3f a/phi %.3f  T1 %.3f  T2 %.3f  |gH|2/|gpsi|2 %.3f'%(name,d['h'].max()/d['r'].min(),v**.5,e(ph,ps0)/v,e(ps0,ps0)/v,e(ph,a)/v,e(a,a)/v,e(H,H)/v,g(P,P)/gg,g(Q,Q)/gg,(g(P,P)+g(P,Q))/g(P,P),(g(G,P)+g(G,Q))/gg,g(P+Q,P+Q)/g(P,P)),flush=True)
