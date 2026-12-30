# Curated by Paata Ivanisvili
# Paper audit 1, N047 (paper/riesz-max-principle, version 2): numerical check of the identities of Lemma 9.4,
# of c^2 = 4|a^b|^2/(|a|^2|b|^2|a+b|^2), of the factor 1/2 in (9.7), of the energy identities of Lemma 9.6 for
# discrete measures (sums over triples of distinct points), of Remark 9.23 and of the constants in Remarks 9.11, 9.24.
import numpy as np
from itertools import permutations
rng=np.random.default_rng(1)
def K(v): return v/np.dot(v,v)
def c2(x,y,z):
    a=y-x;b=z-y;c=z-x
    g=np.dot(a,a)*np.dot(b,b)-np.dot(a,b)**2
    return 4*g/(np.dot(a,a)*np.dot(b,b)*np.dot(c,c))
err1=err2=0; mx=0
for d in (2,3,4,5,7):
    for _ in range(2000):
        x,y,z,e=rng.normal(size=(4,d))
        cyc=[(x,y,z),(y,z,x),(z,x,y)]
        s1=sum(np.dot(K(q-p),K(r-p)) for p,q,r in cyc)
        s2=sum(np.dot(e,K(q-p))*np.dot(e,K(r-p)) for p,q,r in cyc)
        C=c2(x,y,z)
        Q,_=np.linalg.qr(np.array([y-x,z-x]).T)
        pe=np.linalg.norm(Q.T@e)
        err1=max(err1,abs(s1-C/2)/(1+C)); err2=max(err2,abs(s2-pe**2*C/4)/(1+C*pe**2))
        eu=e/np.linalg.norm(e); mx=max(mx,(sum(np.dot(eu,K(q-p))*np.dot(eu,K(r-p)) for p,q,r in cyc))/s1)
print('Lemma 9.4: max rel errors',err1,err2,' max ratio direction/total =',mx,'(<= 1/2)')
# Lemma 9.6 for a discrete measure: replace the integrals over dmu^3 by sums over triples of distinct points
d=3;n=14
X=rng.normal(size=(n,d));m=rng.random(n);f=rng.random(n);ph=rng.random(n);e=rng.normal(size=d);e/=np.linalg.norm(e)
D=X[None,:,:]-X[:,None,:]            # D[i,j]=x_j-x_i
R2=(D**2).sum(-1)+np.eye(n)
KK=D/R2[:,:,None]
for i in range(n): KK[i,i]=0
T=[(i,j,k) for i in range(n) for j in range(n) for k in range(n) if len({i,j,k})==3]
lhs=0.5*sum(c2(X[i],X[j],X[k])*f[i]*ph[j]*ph[k]*m[i]*m[j]*m[k] for i,j,k in T)
A=sum(np.dot(KK[i,j],KK[i,k])*f[i]*ph[j]*ph[k]*m[i]*m[j]*m[k] for i,j,k in T)
B=2*sum(np.dot(KK[j,i],KK[j,k])*f[i]*ph[j]*ph[k]*m[i]*m[j]*m[k] for i,j,k in T)
print('(9.8) off-diagonal form: lhs, rhs =',lhs,A+B)
Rph=np.einsum('ijk,j->ik',KK,ph*m); vir=np.sum(np.einsum('ik,ik->i',X,Rph)*ph*m)
print('(9.10) off-diagonal form:',vir,-0.5*((ph*m).sum()**2-((ph*m)**2).sum()))
Rf=np.einsum('ijk,j->ik',KK,f*m)
print('(9.9):',np.abs((Rf*(ph*m)[:,None]).sum(0)+(Rph*(f*m)[:,None]).sum(0)).max())
# Remark 9.23
Ks=lambda u,s: np.sign(u)*abs(u)**(-s)
for s in (0.5,1.0,1.5):
    p=[0.,1.,2.]; S=0
    for i in range(3):
        j,k=[t for t in range(3) if t!=i]; S+=Ks(p[j]-p[i],s)*Ks(p[k]-p[i],s)
    print('Remark 9.23: s=',s,S,2**(1-s)-1)
import mpmath as mp
print('int_0^oo |log|(1-x)/(1+x)|| dx/x =',mp.quad(lambda x: abs(mp.log(abs((1-x)/(1+x))))/x,[0,0.5,1,2,10,mp.inf]),mp.pi**2/2)
# Remark 9.11 with phi=exp(-t^2): pv int phi(u)/(u-t)du = -2 sqrt(pi) D(t) (Dawson); int (..)^2 phi vs pi^2/3 int phi^3
Daw=lambda t: mp.sqrt(mp.pi)/2*mp.exp(-t*t)*mp.erfi(t)
I=mp.quad(lambda t:(2*mp.sqrt(mp.pi)*Daw(t))**2*mp.exp(-t*t),[-8,-2,0,2,8]); J=mp.pi**2/3*mp.quad(lambda t: mp.exp(-3*t*t),[-8,0,8])
print('Remark 9.11 (Tricomi):',I,J)
