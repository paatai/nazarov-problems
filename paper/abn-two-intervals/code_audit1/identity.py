# Curated by Paata Ivanisvili
# identity of Proposition 6.2, integrated in the variable y=m(xi) on every branch
import numpy as np
from functions import *
from transforms import *
rng=np.random.default_rng(5)
class Boole:
    def __init__(s,l,r):
        s.l,s.r=np.array(l,float),np.array(r,float); s.N=len(l); s.be=np.sum(s.r-s.l)/2
        A,B=np.poly(s.l),np.poly(s.r); s.A,s.B=A,B; s.C=(A-B)[1:]; s.mu=np.sort(np.roots(s.C).real) if s.N>1 else np.array([])
        s.ck=np.array([-2*s.be*np.polyval(A,u)/np.polyval(np.polyder(s.C),u) for u in s.mu]); x0=s.r[-1]+1.234; s.d=s.m0(x0)-x0+np.sum(s.ck/(x0-s.mu))
    def m0(s,x): return s.be*(np.polyval(s.A,x)+np.polyval(s.B,x))/(np.polyval(s.A,x)-np.polyval(s.B,x))
    def m(s,x): x=np.asarray(x); return x+s.d-(s.ck/(x[...,None]-s.mu)).sum(-1)
    def dm(s,x): x=np.asarray(x); return 1+(s.ck/(x[...,None]-s.mu)**2).sum(-1)
    def inv(s,y):  # all N preimages of y (rows)
        out=np.zeros((s.N,len(y)))
        for i,v in enumerate(y): out[:,i]=np.sort(np.roots(np.polyadd(np.polymul([1,s.d-v],np.poly(s.mu)),-sum(c*np.poly(np.delete(s.mu,k)) for k,c in enumerate(s.ck))) if s.N>1 else [1,s.d-v]).real)
        return out
def bump(a,c,co):  # smooth function on [a,a+c] vanishing to order 4 at the ends; returns Fourier transform and norm^2
    g=lambda t:(((t-a)/c)*(1-(t-a)/c))**4*np.polyval(co,(t-a)/c-.5)*256; L=legcoef(g,a,c,16); t,w=gl(a,a+c,60); return (lambda xi:ft(L,a,c,xi)),np.sum(w*abs(g(t))**2)
class Fast(Pro):   # b on the real line by Bessel functions
    def b(s,z):
        if not hasattr(s,'Lb'): s.Lb=legcoef(s.psi,0,s.c,40)
        return ft(s.Lb,0,s.c,np.real(z)) if np.abs(np.imag(z)).max()==0 else Pro.b(s,z)
def ygrid(be,Y):
    ed=[0]; 
    for k in range(1,26): ed.append(be*(1-2.0**-k))
    ed+= [be]+[be*(1+2.0**-k) for k in range(25,-1,-1)]; v=ed[-1]
    while v<Y: v+=.25; ed.append(v)
    ys,ws=zip(*[gl(a,b,12) for a,b in zip(ed[:-1],ed[1:])]); y=np.concatenate(ys); w=np.concatenate(ws); return np.concatenate([-y[::-1],y]),np.concatenate([w[::-1],w])
def test(l,r,c,x1,x2,Y=400):
    S=Boole(l,r); P=Fast(c,S.be); co=lambda:rng.normal(size=4)+1j*rng.normal(size=4); F1,n1=bump(x1-c,c,co()); F2,n2=bump(x2,c,co())
    y,w=ygrid(S.be,Y); D=np.concatenate([P.Dth(q)[0] for q in np.array_split(y,40)]); th=np.concatenate([P.Dth(q)[1] for q in np.array_split(y,40)]); X=S.inv(y); R=0; tail=0
    for x in X:
        a,b=F1(x),F2(x); R+=np.sum(w*D*abs(a-th*b)**2/S.dm(x))
    # tails |y|>Y near the poles: mean value of D|a-theta b|^2 times c_k/Y (two sides)
    p0,pc=P.pp @ P.wp*0+P.psi(np.array([0.]))[0],P.psi(np.array([c]))[0]; mD=P.lam; mDth=-P.lam*(1-pc**2/p0**2)
    for u,k in zip(S.mu,S.ck):
        a,b=F1(np.array([u]))[0],F2(np.array([u]))[0]; tail+=2*k/Y*(mD*(abs(a)**2+abs(b)**2)-2*(mDth*b*np.conj(a)).real)
    L=P.lam*(n1+n2)
    for p,q in zip(l,r): z,v=gl(p,q,60); L-=np.sum(v*abs(F1(z)+F2(z))**2)
    print('N=%d c=%.2f x2-x1=%5.2f lam=%.6f  left=%.9f right=%.9f  diff=%.1e (without tail %.1e)  min D on the grid=%.3e 1-lam=%.3e'%(S.N,c,x2-x1,P.lam,L,R+tail,L-R-tail,L-R,D.min(),1-P.lam),flush=True)
if __name__=="__main__":
    test([-.4],[.5],.8,.1,.1); test([-.4],[.5],.8,-.3,1.4)
    test([-1.,.2],[-.3,.9],.6,0.,0.); test([-1.,.2],[-.3,.9],.6,-.7,.55); test([-1.,1.2,1.5],[-.6,1.4,2.3],.7,.2,.9); test([-1.,1.2,1.5],[-.6,1.4,2.3],.7,.2,5.3)
    print('x1 > x2 (hypothesis violated):'); test([-.4],[.5],.8,.3,.1); test([-1.,.2],[-.3,.9],.6,.4,0.)
