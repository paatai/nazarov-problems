# Curated by Paata Ivanisvili
# test: linearization at psi=-sin(ax) sin y, class odd in x and odd in y, periods 2pi/a and 4pi; bound of the text: growth <= 0.118 a
import numpy as np
from scipy.linalg import eigvals
def rate(a,N,J):
    le=np.sqrt(1+a*a); idx={}
    for n in range(1,N+1):
        for j in range(1,J+1): idx[(j,n)]=len(idx)
    L=np.zeros((len(idx),)*2)
    # zeta_t=-(u.grad) q, u=(-psi_y,psi_x), psi=-sin(ax)sin y: u=(sin(ax)cos y, -a cos(ax) sin y), q=(1-le/|k|)zeta
    for (j,n),c in idx.items():
        g=1-le/np.hypot(j*a,n/2)
        # q=sin(jax)sin(ny/2): u1 q_x= ja sin(ax)cos(jax) cos y sin(ny/2); u2 q_y=-a(n/2) cos(ax) sin(jax) sin y cos(ny/2)
        for sj in (1,-1):
            for sn in (2,-2):
                A=.5*sj*1.0   # sin(ax)cos(jax)=1/2[sin((j+1)ax)-sin((j-1)ax)]
                B=.5          # cos(ax)sin(jax)=1/2[sin((j+1)ax)+sin((j-1)ax)]
                C=.5          # cos y sin(ny/2)=1/2[sin((n+2)/2 y)+sin((n-2)/2 y)]
                D=.5*(1 if sn==2 else -1) # sin y cos(ny/2)=1/2[sin((n+2)/2 y)-sin((n-2)/2 y)]
                co=-(j*a*A*C-a*(n/2)*B*D)*g
                J1,N1=j+sj,n+sn; s=1
                if J1==0 or N1==0: continue
                if N1<0: N1=-N1; s=-s
                r=idx.get((J1,N1))
                if r is not None: L[r,c]+=s*co
    return np.sort(eigvals(L).real)[-1]/a
for a in (0.75,):
    for N,J in ((12,6),(20,10),(32,16),(48,20)): print("a",a,"N",N,"J",J,"largest growth/a = %.4f"%rate(a,N,J))
w=lambda k:1-1.25/k
a=.75; w21=w(np.hypot(2*a,.5)); w23=w(np.hypot(2*a,1.5)); w11=w(np.hypot(a,.5))
print("w11,w21,w23",round(w11,4),round(w21,4),round(w23,4)," bound/a =",round(.5*np.sqrt(w23/16+9*w21/16)*np.sqrt(-w11),4))
