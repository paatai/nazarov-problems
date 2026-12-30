# Curated by Paata Ivanisvili
# test: growth rates of the linearization at psi = sin(a x) sin y (Lambda psi = le psi), period 2pi/a in x, 4pi in y, class odd in y (no symmetry in x)
import numpy as np, sys
from scipy.linalg import eigvals
def rate(a,N,J):
    le=np.sqrt(1+a*a); idx={}
    for n in range(1,N+1):
        for j in range(-J,J+1): idx[(n,j)]=len(idx)
    d=len(idx); L=np.zeros((d,d),complex)
    # basis f=sin(n y/2) e^{i j a x}; zeta_t=-(psi_? ) : u=(-psi_y,psi_x); zeta_t=-u.grad q, q=(1-le/|k|) zeta  => zeta_t = psi_y q_x - psi_x q_y
    # psi_y=sin(ax)cos y, psi_x=a cos(ax) sin y
    for (n,j),c in idx.items():
        k=np.hypot(n/2,j*a); g=1-le/k
        # q_x = i j a sin(ny/2)e; q_y=(n/2)cos(ny/2)e
        # sin(ax)=(e^{+}-e^{-})/(2i); cos y sin(ny/2)=1/2[sin((n+2)y/2)+sin((n-2)y/2)]
        for sj,cs,cc in ((1,1/(2j) if False else 1/(2*1j),.5),(-1,-1/(2*1j),.5)):
            for sn in (2,-2):
                m=n+sn; coef=0
                # term1: psi_y q_x
                t1=cs*(1j*j*a)*0.5
                # term2: -psi_x q_y = -a cos(ax) sin y (n/2) cos(ny/2); sin y cos(ny/2)=1/2[sin((n+2)y/2)-sin((n-2)y/2)]
                t2=-a*cc*(n/2)*0.5*(1 if sn==2 else -1)
                coef=(t1+t2)*g; sg=1
                if m==0: continue
                if m<0: m=-m; sg=-1
                r=idx.get((m,j+sj))
                if r is not None: L[r,c]+=sg*coef
    w=eigvals(L); w=w[np.argsort(-w.real)]
    return w[:6]/a
for a in (0.6,0.75,0.9,1.0):
    for N,J in ((16,6),(24,9),(32,12)):
        w=rate(a,N,J); print("a=%.2f N=%d J=%d growth/strain:"%(a,N,J),np.round(w,3))
