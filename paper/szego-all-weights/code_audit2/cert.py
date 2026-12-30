# Curated by Paata Ivanisvili
# Certificate for the solver: for distinct lambda_i in C_+ the 2k+1 equations of Proposition 6.1(b) force ell=0; here ell is recomputed by quadrature.
from core import *
import random
mp.dps=30; random.seed(5)
for name,zeros in (('x^2',[0]),('(2-x)^2',[2]),('(4-x^2)^2',[2,-2]),('(x-1)^4',[1,1])):
    W=Weight(zeros);k=W.k;w=mpf(0);mass=0
    for tr in range(4):
        e=mpf(10)**(-random.uniform(.8,1.6)); s=[ (e*mpf(random.gauss(0,1)) if i%2==0 else 1+e*mpf(random.gauss(0,1))/2) for i in range(2*k)]
        st=solve(W,s); c=moments(s,2*k)
        pts=sorted([mpf(0),M.pi]+[M.acos(min(max(l.real/2,-1),1)) for l in st.lams])
        for j in range(2*k+1):
            I=quad(lambda t:(2*M.cos(t))**j*peval(W.A,2*M.cos(t))/peval(st.rho,2*M.cos(t))*2/M.pi*M.sin(t)**2,pts,maxdegree=9)
            w=max(w,abs(I+sum(t*l.real**j for t,l in zip(st.tau,st.lams))-c[j]))
        mass+=sum(t>0 for t in st.tau)
    print('%-10s max |moment of sigma_s - prescribed moment| = %s, point masses %d'%(name,M.nstr(w,3),mass))
