# Curated by Paata Ivanisvili
# Proposition 2: consistency test on the class of polynomials of degree <= N (limit of (N+1)-term sums), where the best constant for the ratio r=T/|E| is known
# (Remez), i.e. the same argument with A replaced by the exact value for one fixed E: extremal p = Chebyshev polynomial, I=[0,T], E=[T-d,T].
import numpy as np
from numpy.polynomial import chebyshev as C
for N in (1,2,3,5):
    for d in (1e-1,1e-2,1e-3):
        T=1.0; u=lambda t:(2*t-2*T+d)/d; tn=lambda y: np.abs(C.chebval(y,[0]*N+[1])); M=tn(u(0.0)); s=(1/M)**(1/N); A=d/(T*s)
        t=np.linspace(-3,T-d,4001); lhs=(tn(u(t))/M)**(1/N); print('N',N,'d',d,'A=|E|/(T s)=',round(A,4),' max of |p(t)|^(1/N)/(1-t/T) for t<inf E:',round(float(np.max(lhs/(1-t/T))),6),' (log|p|)\'(0)*T/N =',round(float((np.log(tn(u(1e-6)))-np.log(tn(u(-1e-6))))/2e-6/N),5))
