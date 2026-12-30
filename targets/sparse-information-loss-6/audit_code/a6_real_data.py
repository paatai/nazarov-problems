# Curated by Paata Ivanisvili
# n028_A6 on actual functions: f = Gaussian mixtures in R^3, m = 2.  Data (T, D, p, S) from the heat formula; checks: (T,D,p,S) lies in K;
# lambda I_lambda(data) = I_1(scaled data) >= delta(...) for random c = P/|F|, random direction of V and random lambda = s/t (inequality (3.3)).
import os, numpy as np
from fractions import Fraction as Fr
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'a6_cert_indep.py'),encoding='utf-8').read()
exec(src[:src.index('# ------------- the matrices M_k from the text')])
ex=np.array([[int(a) for a in e] for e in I1.to_dict()]); cf=np.array([float(Fr(int(v.p),int(v.q))) for v in I1.to_dict().values()])
def I1num(X): return (cf[:,None]*np.prod([X[i][None,:]**ex[:,i][:,None] for i in range(13)],axis=0)).sum(0)
rng=np.random.default_rng(8); n=3; m=2; N=6; ls=np.linspace(-16,18,5001); sg=np.exp(ls); w=sg*(ls[1]-ls[0]); viol=np.inf; quot=np.inf; cnt=0
for trial in range(1500):
    k=rng.integers(1,6); ctr=rng.normal(size=(k,n))*rng.choice([.2,1,4],size=(k,1)); a=np.exp(rng.normal(size=k)*2.5); v=np.exp(rng.normal(size=k)*2-2); x=rng.normal(size=n)*rng.choice([.2,1,4]); t=np.exp(rng.normal())
    sv=sg[None]+v[:,None]; d=x[None]-ctr; lg=np.log(a)[:,None]-n/2*np.log(4*np.pi*sv)-(d**2).sum(1)[:,None]/(4*sv); e=np.exp(lg-lg.max(0)); u=e.sum(0); lu=np.log(u)+lg.max(0)
    gu=-(e[:,None,:]*d[:,:,None]/(2*sv[:,None,:])).sum(0)/u; H=(e[:,None,None,:]*(d[:,:,None,None]*d[:,None,:,None]/(4*sv[:,None,None,:]**2))).sum(0)/u-np.eye(n)[:,:,None]*(e/(2*sv)).sum(0)/u
    kk=.5*t*sg**-1.5*np.exp(-t*t/(4*sg)); G=sg**-.5*np.exp(-t*t/(4*sg)); dk=kk*(1/t-t/(2*sg)); um=np.exp(m*lu-(m*lu).max()); I=lambda f:(f*w).sum(-1); g2=(gu**2).sum(0)
    P=I(kk*um); T_=t*I(dk*um)/P; p_=t*I(kk*um*m*gu)/P; D_=-t*I(G*um*(m*H+m*(m-1)*gu[:,None]*gu[None]))/P; S_=t*t*I(kk*um*m*(m-1)*g2)/P; ka=-T_-np.trace(D_); z=1-T_
    B=np.block([[np.array([[z]]),p_[None]],[p_[:,None],m*np.eye(n)-D_]]); c_=[z,ka,N+T_-ka,np.linalg.eigvalsh(B)[0],ka*z-p_ @ p_/2,S_-p_ @ p_/2,z*(9-z)-S_]; viol=min(viol,min(c_)/(1+max(map(abs,c_))))
    M=40; c0=rng.uniform(.001,.999,size=M); lam=rng.uniform(0.001,1,size=M); X=np.zeros((13,M)); nn=T_**2+(D_**2).sum()+p_ @ p_
    for j in range(M):
        q,_=np.linalg.qr(rng.normal(size=(n,n))); D1=q.T @ D_ @ q; p1=q.T @ p_; l=lam[j]
        X[:,j]=[c0[j],np.sqrt(1-c0[j]**2),l*T_,l*D1[0,0],l*D1[0,1],l*D1[0,2],l*D1[1,1],l*D1[1,2],l*D1[2,2],l*p1[0],l*p1[1],l*p1[2],l*l*S_]
    val=I1num(X)/lam/(ka+lam*c0*nn); quot=min(quot,val.min()); cnt+=M
print('functions: 1500, smallest relative slack in the constraints of K: %.1e (>= 0 up to quadrature)'%viol); print('(3.3) tested at %d points (c, V, s/t): smallest quotient %.4f'%(cnt,quot))
