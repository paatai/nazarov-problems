# Remark 5.3(a): cube [-sqrt3,sqrt3]^n.  int r Q -> -6/(5n), ||Q||^2 n^3 -> 24, nu_4 mu_4^2 (int rQ)^2/||Q||^2 n^2 -> 2.16.   Monte Carlo; second part: 0.54 from the quadratic form.
import numpy as np
rng=np.random.default_rng(5)
for n in (50,200,800):
    s0=s1=0.0; m=0
    for _ in range(40):
        X=rng.uniform(-3**.5,3**.5,(4000,n)); R2=(X**2).sum(1)
        Q=(X**4).sum(1)-3/(n+2)*R2**2
        s0+=(R2**-.5).sum(); s1+=(R2**-2.5*Q).sum(); m+=len(R2)
    I=s1/s0
    q2=n*(1-3/(n+2))      # |proj of sum e_i^4|^2 = n - 3n/(n+2)
    Q2=24*q2/(n*(n+2)*(n+4)*(n+6))
    num=4*(n+2)*(3/((n-1)*(n+1)))**2
    print(n,'n*int rQ',round(n*I,4),'(limit -1.2)  n^3||Q||^2',round(n**3*Q2,3),' n^2*E_4 >=',round(n*n*num*I*I/Q2,4))
# exact check of ||Q||^2 on the sphere: moments E u_i^8, E u_i^4 u_j^4
for n in (5,12,40):
    P=lambda k:np.prod([n+2*i for i in range(k)],dtype=float)
    e8=105/P(4); e44=9/P(4); e4=3/P(2)
    v=n*e8+n*(n-1)*e44-(n*e4)**2
    print(n,v,24*n*(1-3/(n+2))/P(4))
