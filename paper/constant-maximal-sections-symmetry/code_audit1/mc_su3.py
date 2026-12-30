# Curated by Paata Ivanisvili
# Monte Carlo test (floating point) of the law of X for SU(3): distribution function (first display of Section 6.1) and E|X|, 10^7 samples per case.
import numpy as np
rng=np.random.default_rng(987); r2,r6=np.sqrt(2),np.sqrt(6)
q=np.array([1,0,-1])/r2; qp=np.array([-1,2,-1])/r6; X=lambda t:np.cos(t)*q+np.sin(t)*qp
def samp(n,x,u):
    Z=rng.normal(size=(n,3,3))+1j*rng.normal(size=(n,3,3)); Q,R=np.linalg.qr(Z); d=np.einsum('nii->ni',R); g=Q*(d/np.abs(d))[:,None,:]
    return np.einsum('i,nij,j->n',x,np.abs(g)**2,u)
cases=((0.3,0.1,0.0),(-0.2,0.05,0.1),(0.1,-0.08,-0.05),(0.45,0.0,0.02))
acc={c:[0,0,0.,0.] for c in cases}
for _ in range(10):
    for c in cases:
        v=samp(1_000_000,X(c[0]),X(c[1])); a=acc[c]; a[0]+=np.sum(v>c[2]); a[1]+=len(v); a[2]+=np.sum(v*v); a[3]+=np.sum(np.abs(v))
for (th,ep,tau),a in acc.items():
    c3=np.cos(3*th)*np.cos(3*ep); P=2/(3*c3)*sum(s*max(np.cos(b)-tau,0)**3 for s,b in ((1,th-ep),(-1,th-np.pi/3+ep),(-1,th+np.pi/3+ep)))
    f=(-3+8*np.cos(2*th)*np.cos(2*ep)+2*np.cos(4*th)*np.cos(4*ep))/(24*c3); p=a[0]/a[1]; se=np.sqrt(p*(1-p)/a[1])
    print("th=%.2f eps=%.2f tau=%.2f: P MC %.5f formula %.5f (%.1f sigma) | E X^2 MC %.5f (1/8) | E|X| MC %.5f formula %.5f"%(th,ep,tau,p,P,(p-P)/se,a[2]/a[1],a[3]/a[1],f))
