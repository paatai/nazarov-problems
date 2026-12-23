# Curated by Paata Ivanisvili
# Theorem E of constructor_A2.md: (1) exact check of the polynomials and of the final inequality for n=3 (Sturm-free: subdivision with exact rational bounds);
# (2) exact extremal values in dimension n; (3) floating-point test of m_- <= m(u) <= m_+ on random symmetric polytopes (illustration).
from fractions import Fraction as F
import numpy as np
def mul(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def add(*L):
    r=[F(0)]*max(map(len,L))
    for a in L:
        for i,x in enumerate(a): r[i]+=x
    return r
sc=lambda c,a:[F(c)*x for x in a]; ev=lambda a,t:sum(c*t**i for i,c in enumerate(a)); der=lambda a:[i*c for i,c in enumerate(a)][1:]
L=[F(0),F(3,2),F(-1,2)]                                         # L=(3 tau - tau^2)/2
D=add([F(1,3)],sc(F(-2,3),L),sc(F(1,2),mul(L,L)),sc(F(-2,15),mul(L,mul(L,L)))); N=[F(1,3),F(-1,2),F(1,5)]
assert D==[F(1,3),F(-1),F(35,24),F(-6,5),F(23,40),F(-3,20),F(1,60)]; print('D(tau) as printed: ok')
t0=F(529,1000); assert 1-t0+t0*t0/3<1/(2*F(886,1000)); W=add(sc(F(169,100),D),sc(-1,N)); W1=der(W); W2=der(W1)
print('W(0.529) =',float(ev(W,t0)),' W\'(0.529) =',float(ev(W1,t0)))
assert ev(W,t0)>0>ev(W1,t0)
K=2000                                                          # W''>0 on [0,t0]: exact values on a grid minus an exact Lipschitz bound
lip=sum(abs(c)*t0**i for i,c in enumerate(der(W2))); m=min(ev(W2,t0*i/K) for i in range(K+1)); assert m-lip*t0/K>0
print('min W\'\' on [0,0.529] >=',float(m-lip*t0/K),' so W is convex and decreasing, W>0: m_+/m_- < 1.69')
for n in (2,3,4,5,6,7,10,100): print('n=%d: sharp constant in f(0)^2 int s^2 f <= n^2/(2(n+1)(n+2)): c_n=sqrt(6 n^2/((n+1)(n+2))) = %.4f; John sqrt(n) = %.4f; sqrt 6 = %.4f'%(n,(6*n*n/((n+1)*(n+2)))**.5,n**.5,6**.5))
from scipy.spatial import ConvexHull
from scipy.optimize import brentq
rng=np.random.default_rng(3); worst=[9,9]; cnt=0; gam=[9,0]
for trial in range(300):
    k=int(rng.integers(4,30)); X=rng.normal(size=(k,3))*rng.uniform(.3,1,3)
    if trial%3==0: X/=np.linalg.norm(X,axis=1)[:,None]
    X=np.vstack([X,-X]); H=ConvexHull(X); T=X[H.simplices]; v=abs(np.einsum('ij,ij->i',T[:,0],np.cross(T[:,1],T[:,2])))/6; V=v.sum()
    for u in rng.normal(size=(20,3)):
        u/=np.linalg.norm(u); a=T@u; Q=np.sum(v/20*(a.sum(1)**2+(a*a).sum(1)))/V; h=np.max(X@u)
        b=np.cross(u,np.eye(3)[np.argmin(abs(u))]); b/=np.linalg.norm(b); c=np.cross(u,b); pts=[]
        for (i,j) in {tuple(sorted(e)) for s in H.simplices for e in ((s[0],s[1]),(s[1],s[2]),(s[0],s[2]))}:
            s,t=X[i]@u,X[j]@u
            if s*t<0: x=X[i]+(X[j]-X[i])*s/(s-t); pts.append((x@b,x@c))
        A=ConvexHull(np.array(pts)).volume; g=h*A/V; m=Q/h/h; gam=[min(gam[0],g),max(gam[1],g)]
        y=1/(2*g); tau=brentq(lambda t:1-t+t*t/3-y,0,1) if y>1/3 else 1.; l=1.5*(1-y)
        mp=2*g*(1/3-tau/2+tau*tau/5); mm=2*g*(1/3-2*l/3+l*l/2-2*l**3/15); worst=[min(worst[0],m/mm-1),min(worst[1],1-m/mp)]; cnt+=1
print('random polytopes, %d pairs (K,u), h_K A_K/|K| in [%.3f,%.3f]: min(m/m_- - 1) = %.2e, min(1 - m/m_+) = %.2e (both must be >= 0)'%(cnt,gam[0],gam[1],worst[0],worst[1]))
