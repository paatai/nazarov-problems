# Numerical test (not a proof) of the first estimate of Lemma 2.4 for functionals in the chaos of order 4, on the sphere.
# P = projection of H_n^{(x)4} to SO(3)-invariants = sum_J iota_J iota_J^*, iota_J built from Clebsch-Gordan vectors.
# Printed: 4 pi n^2 || P restricted to V^{(x)4} ||^2, V = modes |m|<=M about a point; the bound is C M^3 (1+log_+(n/M^2)) (M is K in the paper).
import numpy as np
def top(n,M):
    N=2*n+1; S=np.zeros((N,N))
    for m in range(0,2*M+1):
        m1=np.arange(max(-n,m-n),min(n,m+n)+1); m2=m-m1; c=n*(n+1.)
        off=np.sqrt(c-m1[:-1]*(m1[:-1]+1.))*np.sqrt(c-m2[:-1]*(m2[:-1]-1.))
        A=np.diag(2*c+2.*m1*m2)+np.diag(off,1)+np.diag(off,-1); ev,Q=np.linalg.eigh(A)
        J=np.rint((np.sqrt(1+4*np.maximum(ev,0))-1)/2).astype(int); assert (J==np.arange(m,2*n+1)).all()
        R=Q[(abs(m1)<=M)&(abs(m2)<=M)]; g=R.T@R; S[m:,m:]+=(1 if m==0 else 2)*g*g
    d=1/np.sqrt(2*np.arange(N)+1.); return np.linalg.eigvalsh(S*np.outer(d,d))[-1]
print('  n   M   4 pi n^2 lambda   /M^3(1+log+)   /M^4(1+log+)')
for n in (40,80,160,320):
    for M in (1,2,3,4,6,8,12):
        if M*M>n: continue
        v=4*np.pi*n*n*top(n,M); l=1+np.log(max(n/M**2,1)); print(f'{n:4d} {M:3d} {v:14.2f} {v/(M**3*l):13.3f} {v/(M**4*l):13.3f}',flush=True)
