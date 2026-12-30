# Curated by Paata Ivanisvili
import numpy as np, sympy as sp
rng=np.random.default_rng(11)
# Lemma 4.1 (a)-(d), m=2, gamma=1/40
def test41(eps,n=400000):
    m=2;g=1/40
    s=rng.uniform(-m,m,n);t=rng.uniform(-eps,eps,n);z1,z2=rng.uniform(-eps,eps,(2,n))
    k=(z2-s*z1)/(1-t*z1);al=s-k*t
    bad_a=(np.abs(al)>m+4*eps**2).sum()+(np.abs(k)>4*eps).sum()
    y1=rng.uniform(-g,g,n);y3=rng.uniform(-eps,eps,n)
    k2=(z1-y1*z2)/(1-y3*z2);a2=y1-k2*y3
    bad_a+=(np.abs(a2)>g+2*eps**2).sum()+(np.abs(k2)>2*eps).sum()
    det=np.linalg.det(np.stack([np.stack([np.ones(n),s,t],1),np.stack([y1,np.ones(n),y3],1),np.stack([z1,z2,np.ones(n)],1)],1))
    # (d): line a: s=al+k t ; line b through (sb,tb) with own (z1',z2')
    sb=rng.uniform(-m,m,n);tb=rng.uniform(-eps,eps,n);w1,w2=rng.uniform(-eps,eps,(2,n))
    kb=(w2-sb*w1)/(1-tb*w1);ab=sb-kb*tb
    tb2=rng.uniform(-eps,eps,n);sb2=ab+kb*tb2;ok=np.abs(sb2)<=m
    def tst(s_,t_):
        sig=(y3-t_*y1)/(1-s_*y1);return (t_+sig*(al-s_))/(1-sig*k)
    r=(tst(sb2,tb2)-tst(sb,tb))/(tb2-tb)
    return bad_a,det.min(),det.max(),r[ok].min(),r[ok].max()
for e in (0.01,0.003,1e-4): print('Lemma 4.1 eps',e,test41(e))
# (6.4) and Lemma 6.2: compare zeta_q with direct Lambda
def Lam(X):
    d=len(X);D=abs(np.linalg.det(X));S=0
    for i in range(d):
        Y=np.delete(X,i,0);S+=0.5*np.log(np.linalg.det(Y @ Y.T))
    return S-(d-2)*np.log(D),D
err=0
for d in (3,4,5,6):
    for _ in range(200):
        y=rng.normal(size=d);y/=np.linalg.norm(y);q=rng.integers(d);X=np.eye(d);X[q]=y
        L,D=Lam(X); z=abs(y[q])/2*max(sum(np.log(y[q]**2+y[k]**2) for k in range(d) if k!=q)-(d-2)*np.log(y[q]**2),0)
        err=max(err,abs(max(L,0)*D-z))
print('formula (6.4): max error',err)
# identity Lambda = log |det X|/|det a|
err=0
for d in (3,4,5):
    for _ in range(200):
        X=rng.normal(size=(d,d));X/=np.linalg.norm(X,axis=1,keepdims=True)
        A=np.linalg.inv(X).T;A/=np.linalg.norm(A,axis=1,keepdims=True)
        err=max(err,abs(Lam(X)[0]-np.log(abs(np.linalg.det(X))/abs(np.linalg.det(A)))))
print('formula (3.2): max error',err)
h=sp.symbols('h');print('Remark 3.2:',sp.series(sp.Rational(1,2)*(3*sp.log(1-h**2)-sp.log(1-3*h**2-2*h**3)),h,0,6))
r,k=sp.symbols('r k')
c=(1+2*r*k)*(1+8*r*k)+4*r*k-sp.Rational(1,2)-8*r**2*k**2-((2*r+k)*(2*r+4*k)+r*k-2*r**2-2*k**2)-12*r**3*k
print('Prop 10.1(c):',sp.simplify(c-sp.Rational(1,2)*(1-4*r**2)*(1+6*r*k-4*k**2)))
P=lambda l:sp.legendre(l,0)
for l in (2,4,6,8):
    rr=P(l);kk=-2*rr/((l-1)*(l+2));print(l,rr,sp.Rational(1,2)*(1-4*rr**2)*(1+6*rr*kk-4*kk**2),float(abs(6*rr*kk)),float(4*kk**2))
