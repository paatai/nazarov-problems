# Audit of Proposition 6 (b): t_m = |P^z_{M'} Y_m|^2 = sum_{|k|<=M'} d^n_{km}(d)^2 for |m|<=M, d = d(o,z).
# The proposition says max_{|m|<=M} t_m <= C M'/(n d) if d >= C (M+M')/n. Numerical evidence, not a proof.
# Last column: s = norm of the block (d^n_{km}(d)), |k|<=M', |m|<=M, that is, of P^z_{M'} P^o_M without the average
# over the rotations about o. It is close to 1 if M M' is large compared with n d (wave packets along the line
# through both discs). So the invariance of the observable cannot be dropped in (b).
import numpy as np
from averaged_projection_norm import wigner_setup
def tm(n,Mp,d,w,V):
    lo,hi=n-Mp,n+Mp+1
    D=(V[lo:hi]*np.exp(-1j*d*w))@V.conj().T
    return np.sum(np.abs(D)**2,axis=0),D
n=300; w,V=wigner_setup(n); worst=0
for d in (0.1,0.2,0.4,0.8,1.0):
    for M in (1,4,8,16):
        for Mp in (1,4,8,16):
            if d<3*(M+Mp)/n: continue
            t,D=tm(n,Mp,d,w,V); a=t[n-M:n+M+1].max(); worst=max(worst,a*n*d/Mp)
            sv=np.linalg.svd(D[:,n-M:n+M+1],compute_uv=False)[0]
            print("n=%d d=%.1f M=%d M'=%d  max t_m = %.3f  max t_m*n*d/M' = %.3f   s = %.3f"%(n,d,M,Mp,a,a*n*d/Mp,sv))
print("largest value of max t_m*n*d/M':",worst)
