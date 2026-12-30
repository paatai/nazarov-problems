# Curated by Paata Ivanisvili
# Dyadic layer model for the L^p embedding (y_P part).  One cube Q=[0,1], psi(x)=x a polynomial of degree 1,
# sigma = sum_m 2^{m p'} delta_{x_m}, x_m = 2^{-m}, m=0..M  (all layers give the same share of int |psi|^{p'} dsigma).
# Functional  l(f) = int f psi dsigma = the coefficient of the L^2(sigma) projection of f on psi (up to a constant).
# With F_m = f_m 2^{m(p'-1)}:  ||f||_{L^p(sigma)} = ||F||_{l^p},  l(f) = sum F_m.
# Tests: f = 1_S q, S a dyadic interval (layers a<=m<=b; or m>=a if S touches 0), q affine.
# True norm: (M+1)^{1/p'}.  Quadratic (l^2-valued) test constant:
#   p>2: = min over U>=0, ||U||_{(p/2)'}<=1 of sup_tests l(f)^2/sum F^2 U  -> upper bound with U = const.
#   p<2: <= sup_tests |sum F|/||F||_2  (because l^p norm >= l^2 norm).
import numpy as np
def best(M,pp,deg):
    # sup over intervals [a,b] and polynomials q of |sum F| / ||F||_2
    m=np.arange(M+1); s=0
    E=np.array([2.0**(-(l-(pp-1))*(-m)*-1.0) for l in range(deg+1)])   # F_m = f_m 2^{m(p'-1)}, f=x^l=2^{-ml}
    for a in range(M+1):
        for b in sorted(set([a,a+1,a+2,a+4,(a+M)//2,M])):
            if b<a or b>M: continue
            A=E[:,a:b+1]; A=A/np.linalg.norm(A,axis=1,keepdims=True)
            Qm,R=np.linalg.qr(A.T); keep=np.abs(np.diag(R))>1e-9; Qm=Qm[:,keep]
            s=max(s,np.linalg.norm(Qm.T @ np.ones(b-a+1)))
    return s
for p in (4.0,4/3):
    pp=p/(p-1)
    for M in (10,20,40,80,160):
        c=best(M,pp,1)
        quad = c*(M+1)**(0.5-1/p) if p>2 else c
        true=(M+1)**(1/pp)
        print('p=%.3f M=%3d  sup|sum F|/|F|_2 over tests=%.3f  quadratic test<=%.2f  true norm=%.2f  ratio>=%.2f'%(p,M,c,quad,true,true/quad))
# same with p=2: psi itself is a test function, no loss
print('p=2:',[(M,round(best(M,2.0,1),2),round((M+1)**0.5,2)) for M in (10,40,160)])
