# Curated by Paata Ivanisvili
"""Floating-point tests for deep_check_N123_BLOCKS.md. Evidence only: no step of the reading rests on them.
 1. identity (5) of the text for the weight W = exp(-quartic form in the block lengths), which is not Gaussian
 2. rule (8): smallest resultant length of vectors in R^3 with prescribed ("shell") or bounded lengths
 3. Lemma A: K = intersection of two balls (strictly convex, K = -K, with corners or an edge); the body of flotation has no corner
Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 tests.py   (about one minute)"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize,brentq
M=np.array([[.7,.2,.1],[.2,.5,.3],[.1,.3,.9]]); rng=np.random.default_rng(12345)
def W(*r2):
    q=len(r2); e=0.
    for i in range(q):
        for j in range(q): e=e+M[i,j]*r2[i]*r2[j]
    return np.exp(-e)
def rule(m,a,b): x,w=leggauss(m); return a+(b-a)*(x+1)/2,w*(b-a)/2

print('1. identity (5), tensor Gauss rules')
def case12(p,s,m,R=2.8):                              # blocks (1,2), lifted (3,4)
    p1,p2=np.array(p)/np.hypot(*p); u,wu=rule(m,s,s+R+1); x,wx=rule(m,-R-1,R+1)
    U,X,Y=np.meshgrid(u,x,x,indexing='ij'); a,b=p1*U-p2*X,p2*U+p1*X
    left=np.einsum('ijk,i,j,k->',a*b*W(a*a,b*b+Y*Y),wu,wx,wx)
    r,wr=rule(m,0,R); X,P,Z=np.meshgrid(x,r,x,indexing='ij')
    right=np.einsum('ijk,i,j,k->',2*np.pi*P*W(((s-p2*X)**2+(p2*P)**2)/p1**2,X*X+P*P+Z*Z),wx,wr,wx)/p1**3*p1*p2*s/(2*np.pi)
    return left,right
def case113(p,s,m,R=2.6):                             # blocks (1,1,3), lifted (3,3,3)
    p=np.array(p)/np.linalg.norm(p); Q=np.linalg.svd(p[None])[2]; Q=Q*np.sign(Q[0]@p)
    u,wu=rule(m,s,s+R+1); x,wx=rule(m,-R-1,R+1); r,wr=rule(m,0,R)
    U,A,B,S=np.meshgrid(u,x,x,r,indexing='ij'); y=[U*Q[0,k]+A*Q[1,k]+B*Q[2,k] for k in range(3)]
    left=np.einsum('ijkl,i,j,k,l->',2*np.pi*S*y[0]*y[1]*W(y[0]**2,y[1]**2,y[2]**2+S*S),wu,wx,wx,wr)
    x,wx=rule(m,-R,R); t=np.arange(16)*np.pi/8; tot=0.  # z2=(x2,rho2), z3=(x3,rho3), angle t between their parts orthogonal to e1
    X2,P2,X3,P3=np.meshgrid(x,r,x,r,indexing='ij'); w4=np.einsum('i,j,k,l->ijkl',wx,wr*r,wx,wr*r)
    for c in np.cos(t):
        r1=((s-p[1]*X2-p[2]*X3)**2+(p[1]*P2)**2+(p[2]*P3)**2+2*p[1]*p[2]*P2*P3*c)/p[0]**2
        tot+=(w4*W(r1,X2**2+P2**2,X3**2+P3**2)).sum()
    return left,tot*(np.pi/8)*2*np.pi/p[0]**3*p[0]*p[1]*s/(2*np.pi)
for p,s in (((.6,.8),.5),((.9,.3),.2),((.5,.7),1.1)): print('   blocks (1,2), p=%s, s=%.1f: left %.10f right %.10f'%((p,s)+case12(p,s,60)))
for p,s in (((.7,.5,.5),.4),((.8,.4,.3),.9)): print('   blocks (1,1,3), p=%s, s=%.1f: left %.7f right %.7f'%((p,s)+case113(p,s,30)))

print('2. rule (8)'); below=missed=0
for _ in range(300):
    q=rng.integers(2,5); b=rng.exponential(size=q); shell=rng.random(q)<.6; S=b.sum(); lo=max([0]+[2*b[l]-S for l in range(q) if shell[l]])
    def length2(v):
        w=v.reshape(q,4); n=np.linalg.norm(w[:,:3],axis=1)+1e-12; l=np.where(shell,b,b*np.sin(w[:,3])**2); return ((w[:,:3]/n[:,None]*l[:,None]).sum(0)**2).sum()
    m=9.
    for k in range(200):                              # local searches from random starts, until the predicted value is reached
        m=min(m,minimize(length2,rng.normal(size=4*q)).fun**.5)
        if m<lo+2e-3*(1+S): break
    below+=m<lo-1e-6; missed+=m>lo+2e-3*(1+S)
print('   300 random cases: a length below the predicted minimum in %d, minimum not reached in %d'%(below,missed))

print('3. Lemma A: K = intersection of two unit balls with centres (+-0.6,0,...); section of the picture by a plane through both centres')
h=.6; gx,gw=leggauss(60); q=np.pi/4*(gx+1); sq,cq=np.sin(q)**2,gw*np.pi/4*np.sin(2*q)
def area(th,u,n):                                     # (n-1)-volume of the section at height u, normal angle th
    c,s=np.cos(th),np.sin(th); lo,hi=-9.,9.
    for e in (h,-h):
        a,b=u*c+e,u*s; B=-a*s+b*c; D=B*B-(a*a+b*b-1)
        if D<=0: return 0.
        lo,hi=max(lo,-B-D**.5),min(hi,-B+D**.5)
    if hi<=lo: return 0.
    br=[lo]+([u*c/s] if s>1e-14 and lo<u*c/s<hi else [])+[hi]; A=0.
    for a,b in zip(br[:-1],br[1:]):
        w=a+(b-a)*sq; x,y=u*c-w*s,u*s+w*c; g=np.maximum(1-(abs(x)+h)**2-y*y,0); A+=((b-a)*cq*{2:g**0,3:2*np.sqrt(g),4:np.pi*g}[n]).sum()
    return A
def top(th): c,s=abs(np.cos(th)),abs(np.sin(th)); return 1-h*c if c>h else s*(1-h*h)**.5
def vol(th,s0,n):
    z=np.sin(th)*(1-h*h)**.5; cuts=[s0]+([z] if s0<z<top(th) else [])+[top(th)]
    return sum((b-a)*sum(k*area(th,a+(b-a)*x,n) for x,k in zip(sq,cq)) for a,b in zip(cuts[:-1],cuts[1:]))
for n in (2,3,4):
    K=2*vol(.3,0.,n)
    for dl in (.05,.25,.45):
        rad=[]; e=.01
        for th in np.linspace(.02,np.pi/2,14):
            T=[brentq(lambda s:vol(a,s,n)-dl*K,1e-9,top(a)-1e-9,xtol=1e-14) for a in (th-e,th,min(th+e,np.pi-th-e))]
            rad.append((T[0]-2*np.cos(e)*T[1]+T[2])/(2-2*np.cos(e)))
        print('   n=%d, delta=%.2f|K|: t+t\'\' between %.4f and %.4f (positive: no corner)'%(n,dl,min(rad),max(rad)),flush=True)
