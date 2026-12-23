# Curated by Paata Ivanisvili
# relaxed system: psi+a = kappa (all u), phi+Pi >= kappa (all w).  Pi = log(|K|w^perp|/pi), a = log(mean rho^2).
from lab import *
from t1 import bodies
from t3 import facets, circ
rng=np.random.default_rng(1)
for name,K in bodies().items():
    if name.startswith('rand') and not name.endswith('.0'): continue
    K=pos(K); q,_=np.linalg.qr(rng.normal(size=(3,3))); u=fib(2000)@q.T
    h,x=K.sup(u); r,_n=K.rad(u); A=circ(K,u)/np.pi; n,d,a_,vol=facets(K); Pi=np.log((np.abs(u@n.T)@a_)/2/np.pi)
    ps,ph,a=np.log(h),np.log(r),np.log(A); H=ps+a; J=ph+Pi; de=ps-ph; N=J-H
    m=H.mean(); G1=ps.max()-ps; G2=ph.max()-ph; G3=de; E=lambda g:g.mean()
    f=lambda G:(E(G*J)/E(G)-m)/E(de); g=lambda G:(E(G*N)/E(G))/E(de)
    print('%-16s e %.4f | (units e) EN %.2f  minJ-m %.2f maxH-m %.2f | nu-avg of J - mean H: psimax-psi %.2f phimax-phi %.2f delta %.2f | N-avg: %.2f %.2f %.2f'%(name,E(de),E(N)/E(de),(J.min()-m)/E(de),(H.max()-m)/E(de),f(G1),f(G2),f(G3),g(G1),g(G2),g(G3)),flush=True)
