# Exact expectation of |g_end|^s + |A_end|^s for the pair (g,A) of the stopped walk, started with g=1, |A|<=1
# at every reachable state (start of a phase, inside the first run, inside later runs). delta(j,n)=2^(N-n) r^(-j), r=4/pi.
import numpy as np, sys
def table(N,nu,s):
    pi=2.0**-nu; r=4/pi; d=lambda j,n: 2.0**(N-n)*r**(-j)
    T=N+2; gam=np.zeros((T+2,T+3))           # gam[j,n]: aligned pair with g=1 at a branching with parameters (j,n)
    F1=np.zeros(T+3)                          # F_n(-1,2)
    def F(n,v,w):                             # start of a phase, first run of length d(0,n)
        tot=0.0; p=1.0
        while True:
            D=d(0,n)
            m=max(abs(v),abs(w),1e-300); v/=m; w/=m; p*=m**s            # normalize: p*(v,w)^s is kept
            if D<=1: return tot+p*(abs(v+w)**s+abs(D*v)**s)
            tot+=p*(1-pi)*abs(v)**s*gam[1,n+1]; v,w=w/pi-v,2*v; p*=pi; n+=1
    for n in range(T,-1,-1):
        for j in range(T,-1,-1):
            D=d(j,n)
            if D<=1: gam[j,n]=1+D**s
            else: gam[j,n]=(1-pi)*gam[j+1,n+1]+pi*(gam[j-1,n+1] if j>=1 else F1[n+1])
        F1[n]=F(n,-1.0,2.0)
    def H(j,n,g,gm):                          # not aligned: g now, gm=A/(W-a) at the branching (j,n)
        tot=0.0; p=1.0
        while True:
            D=d(j,n)
            m=max(abs(g),abs(gm),1e-300); g/=m; gm/=m; p*=m**s
            if D<=1: return tot+p*(abs(g)**s+abs(gm*D)**s)
            tot+=p*(1-pi)*abs(gm)**s*gam[j+1,n+1]; gp=(g-(1-pi)*gm)/pi
            if j==0: return tot+p*pi*F(n+1,gp-2*gm,2*gm)
            gm=gp-(2/r)*(gp-gm); g=gp; j-=1; n+=1; p*=pi
    best=0; arg=None
    for n in range(0,N+1):
        D0=d(0,n)
        if D0<=1: continue
        for xi in (0.0,0.5,1.0):
            for a in (-1.0,0.0,1.0):
                w=xi-a/D0; val=F(n,1-w,w)
                if val>best: best=val; arg=('first run',n,xi,a)
        for j in range(0,n+1):
            D=d(j,n)
            if D<=1: continue
            for prev in ((2*r*D,) if j>=1 else ())+((2*D/r,) if j<n else ()):
                for x in np.linspace(min(D,prev),max(D,prev),3):
                    for a in (-1.0,0.0,1.0):
                        gm=(D-x+a)/D; val=H(j,n,1.0,gm)
                        if val>best: best=val; arg=('later run',j,n,round(x/D,3),a)
    return best,arg
if __name__=='__main__':
    for s in (1.2,1.5,1.8,1.95,2.2):
        for nu in (3,5,8):
            row=[table(N,nu,s) for N in (5,10,20,40)]
            print('s=%.2f nu=%d  sup over states for N=5,10,20,40: '%(s,nu)+'  '.join('%.4g'%b for b,_ in row)+'   worst state (N=40): %s'%(row[-1][1],),flush=True)
