# Claim C: chain of balls B_0..B_{M-1} with pair kernels (duals on the first ball) plus three-ball kernels X_i for one combination (g,a).
# For every cut position i (function c=(g e1+a e2) on B_0..B_i) the output must vanish on B_1..B_{i+1} and live on B_{i+2}; full functions of any other
# combination must pass with output 0 on the inner balls. Same for the transposed kernel.  1-D grid.
import numpy as np
rng=np.random.default_rng(3); n=60; h_=1/n; worst=0
def setup(M):
    x=(np.arange(M*n)+.5)*h_
    ind=lambda b,j:((x>b+(j-.5)/4*.9+.02)&(x<b+(j-.5)/4*.9+.17)).astype(float)
    def bump(b,j): a=b+(j-.5)/4*.9+.02; t=(x-(a+.075))/.075; return np.where(abs(t)<1,(1-t*t)**2,0.)
    return x,ind,bump
I=lambda f:f.sum()*h_
for trial in range(60):
    M=int(rng.integers(5,9)); x,ind,bump=setup(M); E,Ep=np.exp(rng.uniform(0,3,2)); Phi=1.
    g,a=rng.normal(size=2)*np.exp(rng.uniform(-4,4,2)); s=abs(g)+abs(a); gh,ah=g/s,a/s
    e1=lambda b,A:A*(ind(b,1)-ind(b,2)); e2=lambda b,A:A*(ind(b,3)-ind(b,4)); v=lambda b,A:Phi*bump(b,1)/(A*I(bump(b,1)))
    p1=lambda b,A:bump(b,1)/(A*I(bump(b,1))); p2=lambda b,A:bump(b,3)/(A*I(bump(b,3)))
    on=lambda f,balls,A:sum(f(b,A) for b in balls)
    c=lambda balls,A:gh*on(e1,balls,A)+ah*on(e2,balls,A)
    T=np.zeros((len(x),len(x)))
    for i in range(M-1): T+=np.outer(-v(i,Ep)+v(i+1,Ep),p2(i,E))+np.outer(p2(i,Ep),-v(i,E)+v(i+1,E))
    for i in range(M-2):
        B3=[i,i+1,i+2]; f=[on(e1,B3,E),on(e2,B3,E),c([i],E),c([i,i+1],E)]; F=[on(e1,B3,Ep),on(e2,B3,Ep),c([i],Ep),c([i,i+1],Ep)]
        q3=lambda b,A:Phi*bump(b,3)/(A*I(bump(b,3)))
        r=-gh*Phi*p2(i,Ep)+ah*v(i+1,Ep); R=-gh*Phi*p2(i,E)+ah*v(i+1,E)
        hh=ah*v(i+2,Ep)-gh*q3(i+2,Ep); H=ah*v(i+2,E)-gh*q3(i+2,E)
        beta=[0*x,0*x,-r+hh,0*x]; BETA=[0*x,0*x,-R+H,0*x]
        X,Y=(1/gh,0) if abs(gh)>=.5 else (0,1/ah)
        q=lambda b,A:X*p1(b,A)+Y*p2(b,A)
        psi=[p1(i+2,E),p2(i+2,E),q(i,E)-q(i+1,E),q(i+1,E)-q(i+2,E)]; PSI=[p1(i+2,Ep),p2(i+2,Ep),q(i,Ep)-q(i+1,Ep),q(i+1,Ep)-q(i+2,Ep)]
        D=np.array([[I(f[u]*psi[w]) for w in range(4)] for u in range(4)]); assert abs(D-np.eye(4)).max()<1e-9,D
        G=np.array([[I(beta[u]*F[w]) for w in range(4)] for u in range(4)]); G2=np.array([[I(f[u]*BETA[w]) for w in range(4)] for u in range(4)])
        worst=max(worst,abs(G-G2).max())
        T+=sum(np.outer(beta[u],psi[u]) for u in range(4))+sum(np.outer(PSI[w],BETA[w]) for w in range(4))-sum(G[u,w]*np.outer(PSI[w],psi[u]) for u in range(4) for w in range(4))
    ball=lambda b:(x>b)&(x<b+1)
    for i in range(1,M-2):                       # cut after B_i
        for K,A in ((T,E),(T.T,Ep)):
            out=K@(s*c(range(i+1),A))*h_
            worst=max(worst,max(abs(out[ball(b)]).max() for b in range(1,i+2))/s)
    y=rng.normal(size=2)
    for K,A in ((T,E),(T.T,Ep)):
        out=K@(y[0]*on(e1,range(M),A)+y[1]*on(e2,range(M),A))*h_
        worst=max(worst,max(abs(out[ball(b)]).max() for b in range(1,M-1)))
print('cut-robust chain: largest violation (relative) over 60 random chains, all cut positions: %.1e'%worst)
