# Curated by Paata Ivanisvili
# Paper audit 2, issue 1.  (a) n = 2: for sets A_1 = A_0 minus a small ball (|K\A_1| > |B_0|) one instance of Theorem 1.2(a), chosen AFTER A_1, excludes A_1.
# (b) n = 1: the tight instance e^{t-1} does not exclude K \ [u-e1, 1-e2] although |K\A| > |B_0|.
import numpy as np
dl,s,t0=.4,.3,.7; u=1-dl+dl*s
for eps in (.1,.03,.01,.001,1e-4):
    r=(s+u)/2                                             # centre of the ball on the axis: omega = e_1, chord length 2 eps on the ray
    missing=(1-u)+2*eps
    R=1.
    while (R+1)*(1-(1-(1-s)/(R+1))**dl)>=missing: R*=2
    bound=(R+1)*(1-(1-(1-s)/(R+1))**dl)
    print('n=2, eps=%g: missing length on the ray %.6f > bound of one instance %.6f for R = %g'%(eps,missing,bound,R))
beta=1-np.exp(-dl*(1-s)); e2=.01
for q in (1.05,1.2,.99*np.exp(1-u)):
    e1=q*e2; nu=np.exp(-e2)-np.exp(u-1-e1); print('n=1: |K\\A|-|B_0| = %+.5f, nu(K\\A)-beta = %+.3e'%(e1-e2,nu-beta))
for R in (1,10,100): print('n=1, uniform, R=%d: bound - |B_0| = %.6f'%(R,(R+1)*(1-(1-(1-s)/(R+1))**dl)-(1-u)))
