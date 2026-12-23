# Test (not a proof) of Lemma 1 of report B: mass of e_m in {r(x,z)<=rho} is <= C(rho+M) for |m|<=M,
# and of the eigenvalues t_m <= C M^3 (1+log_+(n/M^2)) (upper bound CM * int min(1,M^2/r) e_m^2, constant dropped).
# Also the multiplier norm of K(z,w) chi(d/rho) used in Section 6: max_l |lambda_l| / rho.
import numpy as np
from check_modes_import import R_all
for n in (100,300,600):
    th=(np.arange(20000)+.5)/20000*np.pi/2; w=th[1]-th[0]; R=R_all(n,th); r=n*np.sin(th); worst=0; ev=0
    for M in (1,2,4,8,16,32):
        if M>n/12: continue
        d=2*np.pi*n*n*R[:M+1]**2*np.sin(th)*w; c=np.cumsum(d,axis=1); worst=max(worst,(c/(r+M)).max())
        t=2*(d*np.minimum(1,M*M/r)).sum(1); ev=max(ev,t.max()/(M*M*(1+np.log(max(n/M**2,1)))))
    print(f'n={n}: max mass/(rho+M) = {worst:.3f}   max of int min(1,M^2/r) e_m^2 / (M^2(1+log+)) = {ev:.3f}')
    out=[]
    for rho in (10,30,90):
        x=nn=None; chi=np.clip(2-n*th/rho,0,1); chi=chi*chi*(3-2*chi); P0=np.ones_like(th); P1=np.cos(th); lam=[2*np.pi*n*n*(P0*R[0]*chi*np.sin(th)).sum()*w,2*np.pi*n*n*(P1*R[0]*chi*np.sin(th)).sum()*w]
        for l in range(1,3*n): P0,P1=P1,((2*l+1)*np.cos(th)*P1-l*P0)/(l+1); lam.append(2*np.pi*n*n*(P1*R[0]*chi*np.sin(th)).sum()*w)
        out.append(f'rho={rho}: {np.abs(lam).max()/rho:.3f}')
    print('      multiplier norm / rho:',', '.join(out))
