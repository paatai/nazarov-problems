# Curated by Paata Ivanisvili
# Test 7: TWO levels. Atom at 0, intervals [a,b] (level 0) and [-d,-c] (level h > 0) on the line, F = (1/z)((z-a)(z+c)/((z-b)(z+d)))^{1/2} with free c.
# Comb: H = 0 on B', H = h on B'', J(B'',everything) = h. Surface: half-cylinder over A (u<0), cylinder over Sm\B'' (0<u<h), half-cylinder over Sm (u>h).
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from combdisc import M_matrix, graded, gx, gw
from test3 import crange
pi=np.pi
def data(a,b,c,d):
    m1=np.sqrt(a*c/(b*d)); r=min(a,c)/2
    g1=quad(lambda x: 1/x*np.sqrt((a-x)*(x+c)/((b-x)*(x+d))),r,a)[0]
    g2=quad(lambda x: 1/x*np.sqrt((a+x)*(c-x)/((b+x)*(d-x))),r,c)[0]
    f=lambda t: (np.sqrt((r*np.exp(1j*t)-a)*(r*np.exp(1j*t)+c)/((r*np.exp(1j*t)-b)*(r*np.exp(1j*t)+d)))*1j)
    g3=quad(lambda t: f(t).real,0,pi)[0]
    h=(g3+g2)-g1                                   # U(-c)-U(a)
    m=(a+b)/2; rr=(b-a)/2
    mr=quad(lambda t: abs(1/(m+rr*np.cos(t))*np.sqrt((m+rr*np.cos(t)-a)*(m+rr*np.cos(t)+c)/((b-m-rr*np.cos(t))*(m+rr*np.cos(t)+d))))*rr*np.sin(t),0,pi)[0]/pi
    ml=1-m1-mr
    I=quad(lambda x: (np.sqrt((a-x)*(x+c)/((b-x)*(x+d)))/m1-1)/x,0,a)[0]
    A=a*np.exp(I); C1=m1*0.5*(-1/a+1/c+1/b-1/d)
    return h,m1,mr,ml,A,-A*C1/m1
class UF:
    def __init__(s,n): s.p=np.arange(n); s.s=np.ones(n)
    def find(s,i):
        t=1.
        while s.p[i]!=i: t*=s.s[i]; i=s.p[i]
        return i,t
    def join(s,i,j,e):
        a,x=s.find(i); b,y=s.find(j)
        if a==b: assert x==e*y; return
        s.p[a]=b; s.s[a]=x*e*y
def mesh(segs,nmid,ratio,hmin):
    v=0.; nodes=[0.]; info=[]
    for ty,L in segs:
        g=graded(L,1,1,nmid,ratio,hmin); i0=len(nodes)-1; nodes+=list(v+g[1:]); v+=L; info.append((ty,i0,len(nodes)-1))
    return np.array(nodes),info
def solve2(h,m1,mr,ml,foldR='F',foldL='F',nmid=16,ratio=0.55,hmin=1e-6):
    LA=pi*(1-mr-ml); mu=1-ml
    n1,i1=mesh([('A',LA),('A',LA),(foldR,2*pi*mr)],nmid,ratio,hmin)            # level 0, circle Sm\B''
    n2,i2=mesh([('A',LA),(foldL,2*pi*ml),('A',LA),('B',2*pi*mr)],nmid,ratio,hmin) # level h, circle Sm
    N1=len(n1); N2=len(n2); uf=UF(N1+N2)
    uf.join(N1-1,0,-1.); uf.join(N1+N2-1,N1,-1.)
    uf.join(i1[1][2],0,-1.)                      # end of A'' = - start of A' (lower circle); A',A'' adjacent already
    def fold(i,j,off):
        for r in range((j-i)//2+1): uf.join(off+i+r,off+j-r,1.)
    if foldR=='F': fold(i1[2][1],i1[2][2],0)
    if foldL=='F': fold(i2[1][1],i2[1][2],N1)
    else: uf.join(N1+i2[1][1],N1+i2[1][2],1.)    # ends of the gap are one point of the circle below
    roots=sorted({uf.find(i)[0] for i in range(N1+N2)}); pos={r:k for k,r in enumerate(roots)}
    T=np.zeros((N1+N2,len(roots)))
    for i in range(N1+N2):
        r,e=uf.find(i); T[i,pos[r]]=e
    T1=T[:N1]; T2=T[N1:]
    def part(Tn,nodes,els,scale):
        el=np.concatenate([np.arange(i,j) for i,j in els]); hh=np.diff(nodes)[el]/scale
        yb=np.cumsum(hh); ya=np.concatenate([[0.],yb[:-1]]); assert abs(yb[-1]-2*pi)<1e-9
        D=Tn[el+1]-Tn[el]; M=M_matrix(ya,yb)/(hh[:,None]*hh[None,:])
        Y=(ya+yb)[:,None]/2+hh[:,None]/2*gx[None,:]; W=hh[:,None]/2*gw[None,:]; lam=(1+gx)/2
        def mom(k):
            out=[]
            for fun in (np.cos,np.sin):
                F=fun(k*Y)*W; out.append(Tn[el].T @ ((F*(1-lam)).sum(1))+Tn[el+1].T @ ((F*lam).sum(1)))
            return out
        return D.T @ M @ D,mom
    allseg=lambda info:[(i,j) for _,i,j in info]
    Kup,_=part(T2,n2,allseg(i2),1.)
    Kl,moml=part(T1,n1,allseg(i1)[:2],m1)
    Kb,momb=part(T1,n1,allseg(i1),mu)
    e2=[allseg(i2)[0],allseg(i2)[2],allseg(i2)[3]]
    Kt,momt=part(T2,n2,e2,mu)
    K=Kup+Kl+Kb+Kt; eta=h/mu; j=0
    while (j+.5)*eta<20 and j<400:
        k=j+.5; cb=momb(k); ct=momt(k); co=1/np.tanh(k*eta)-1; cs=1/np.sinh(k*eta)
        for x,y in zip(cb,ct):
            K+=k/pi*(co*(np.outer(x,x)+np.outer(y,y))-cs*(np.outer(x,y)+np.outer(y,x)))
        j+=1
    mc,ms=moml(.5)
    def beta(Ac):
        f=np.linalg.solve(K,Ac.real*mc+Ac.imag*ms)
        return (f @ mc-1j*(f @ ms))/pi-np.conj(Ac)
    return beta(1+0j),1j*beta(-1j)
if __name__=="__main__":
    for (a,b,c,d) in ((1.,2.,1.5,3.),(1.,2.,2.,3.),(1.,3.,3.,4.),(1.,3.,2.9,20.)):
        h,m1,mr,ml,A,c0=data(a,b,c,d)
        p,pp=solve2(h,m1,mr,ml)
        q,qq=solve2(h,m1,mr,ml,'N','N')
        lo,hi=crange(a,b,c,d,A,c0); cs=-(q+qq).real; R=(q-qq).real
        print("a,b,c,d=%g %g %g %g level h=%.4f m1=%.4f: direct c(Z_0)=%.6f, comb -(p+p')=%.6f, p-p'=%.0e"%(a,b,c,d,h,m1,c0,-(p+pp).real,(p-pp).real))
        print("     free holes: disc %.5f to %.5f, criterion %s; explicit maps %.5f to %.5f"%(cs-R,cs+R,abs(cs)<=R,lo,hi),flush=True)
