# Curated by Paata Ivanisvili
"""Independent checks.  T1 (exact): for l<l0 the number of real zeros of P(X_l,.) in [0,oo) is 0 by Sturm sequences (second exact method besides verify60.py).
T2 (floating point): the multipliers of the explicit kernels in dimension 60, by two-dimensional quadrature of the definition, agree with the formula used in verify60.py.
T3 (exact): bookkeeping of Theorem 13: every pair is obtained from the seven certificates, Theorem 12, the pairs (15,76), (61,76), duality and Theorem 3."""
from verify60 import *
import numpy as np, math
from scipy.special import roots_gegenbauer, loggamma, gammaln
def load(s):
    D=json.load(open(os.path.join(HERE,f'cert_{s}.json'))); H=(s+1)//2; K=D['K']; beta={(k,u,v):Fr(b) for k,u,v,b in D['beta']}; mono={}
    for (k,u,v),b in beta.items():
        for t,w in expand(k,u,v).items(): mono[t]=mono.get(t,0)+w*b
    mono={t:x for t,x in mono.items() if x}; return H,K,beta,mono,Ppoly(H,K,mono)
def sturm_zeros(p):          # number of distinct real zeros in (0,oo), p(0)!=0
    ch=[p,p.derivative()]
    while ch[-1].degree()>0: 
        r=-(ch[-2]%ch[-1])
        if r.degree()<0: break
        ch.append(r)
    sg=lambda x:(x>0)-(x<0); var=lambda L:sum(1 for a,b in zip(L[:-1],L[1:]) if a*b<0)
    at0=[sg(q[0]) for q in ch]; inf=[sg(q[q.degree()]) for q in ch]; return var([x for x in at0 if x])-var([x for x in inf if x])
def uni(P,l):
    U=P.compose(MC.constant(q_(Fr((l-1)*(l+d-1),4))),GE,ctx=MC); co=[fmpq(0)]*(max(m[1] for m,c in U.terms())+1)
    for m,c in U.terms(): co[m[1]]=c
    return fmpq_poly(co)
data={s:load(s) for s in (17,19,21,31,33,35,37)}
for s,(H,K,beta,mono,P) in data.items():
    L=100; bad=[l for l in range(L) if not (uni(P,l)[0]>0 and sturm_zeros(uni(P,l))==0)]; print(f'T1 s={s}: P(X_l,0)>0 and no zero in [0,oo) for l=0,...,{L-1}:',not bad,flush=True)
def dell(H,beta,t,C):        # B on the curve: d/dt of sum_k (C^2-4)^k sum beta (x^{2v-1}-x^{2u-1}) f^{1-u-v}, x=e^{-t}, f=1-Cx+x^2
    x=np.exp(-t)[:,None]; f=1-C[None,:]*x+x*x; df=C[None,:]*x-2*x*x; val=np.zeros(f.shape)
    for (k,u,v),b in beta.items():
        c=1-u-v; e1=x**(2*v-1.); e2=x**(2*u-1.); val+=float(b)*(C[None,:]**2-4)**k*(((1-2*v)*e1-(1-2*u)*e2)*f**c+(e1-e2)*c*f**(c-1.)*df)
    return val
def quad(H,beta,l,tau,nx=90,h=1/64,T=16.):
    X,W=roots_gegenbauer(nx,(d-2)/2); t=np.arange(0,int(T/h)+1)*h; B=dell(H,beta,t,2*X)
    p0,p1=np.ones(nx),X.copy()                       # P_l normalized by P_l(1)=1: (l+d-2)P_{l+1}=(2l+d-2)xP_l-lP_{l-1}
    for j in range(1,l): p0,p1=p1,((2*j+d-2)*X*p1-j*p0)/(j+d-2)
    pl=p0 if l==0 else p1; S=2*math.pi**((d-1)/2)/math.exp(gammaln((d-1)/2)); wt=np.full(len(t),2*h); wt[0]=h; return S*float((wt*np.cos(tau*t))@(B@(W*pl)))
def formula(H,K,beta,l,tau):
    mono={}
    for (k,u,v),b in beta.items():
        for t,w in expand(k,u,v).items(): mono[t]=mono.get(t,0)+w*b
    mono={t:x for t,x in mono.items() if x}; P=Ppoly(H,K,mono); eta=tau/2; x=(l-1)/2; De=d/2+1; M=max(u+v for u,v in mono); r=uni(P,l)(fmpq(round(eta*eta*10**6),10**6)); val=float(Fr(int(r.p),int(r.q)))
    lg=gammaln(De-M)-gammaln(M-1)+2*(loggamma(x-K+1j*eta).real-loggamma(x+De+K-1j*eta).real); return 2*math.pi**(d/2)*tau*eta*math.exp(lg)*val
print('T2 certificates, (s,l,tau): quadrature/formula - 1:',[(s,l,tau,float('%.1e'%(quad(data[s][0],data[s][2],l,tau)/formula(*data[s][:3],l,tau)-1))) for s,l,tau in ((17,0,2.),(17,1,1.),(17,3,6.),(19,2,3.),(21,2,4.))],flush=True)
F1=Fr(1); forms=[(16,1,{(1,5,0):F1,(1,3,0):-F1}),(16,1,{(1,10,7):F1}),(16,1,{(1,16,1):F1}),(16,1,{(0,9,6):F1}),(17,1,{(1,17,0):F1,(1,1,0):-F1}),(17,1,{(1,12,6):F1}),(18,0,{(0,13,5):F1}),(19,0,{(0,19,0):F1,(0,1,0):-F1}),(19,0,{(0,8,7):F1})]
print('T2 single elements of the class (the formula is linear in beta), (H,K,element,l,tau):',[(H,K,[k for k in b],l,tau,float('%.1e'%(quad(H,b,l,tau)/formula(H,K,b,l,tau)-1))) for H,K,b in forms for l,tau in ((0,1.),(3,4.))],flush=True)
# T3
base={(s,60) for s in (17,19,21,31,33,35,37)}; dual={(60-s,60) for s,_ in base}; assert all(2*s-60>=1 for s in (31,33,35,37)) and base|dual=={(s,60) for s in range(17,44,2)}
gen=base|dual|{(15,76),(61,76)}
def pos(s,dd):               # s Fraction, dd integer
    if s<=14 or dd-s<=14: return True
    for s1,d1 in gen:
        if s==s1 and dd<=d1: return True
        j=s1-s
        if dd<d1 and 1<=j<=d1-dd: return True
    return False
assert all(pos(Fr(n),dd) for dd in range(3,60) for n in range(2,dd)); bad=[(float(Fr(m,16)),dd) for dd in range(3,58) for m in range(17,16*dd) if not pos(Fr(m,16),dd)]; assert not bad
print('T3: all integer pairs 1<n<d<=59 and all pairs with s in (1/16)Z, d<=57 are covered; real s follow since all intervals of coverage are closed with integer end points. Not covered for d=58, real s, e.g.:',[(float(Fr(m,2)),58) for m in range(3,116) if not pos(Fr(m,2),58)][:4])
