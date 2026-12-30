# Curated by Paata Ivanisvili
# Paper audit 2, N131 (paper/abn-constant, Section 6): numerical sanity checks.
#  (A) Corollary 6.2:  sum|c_n| <= 2^{N/m} exp( (1/m) int_F log|f| )
#  (B) algebra used in the auditor's own proof of Remark 6.4(b) (induction t -> 2t without loss)
#  (C) constants: 8 log 2, 9 log 2, 4 log 2, threshold m = 0.155
import numpy as np, math
rng=np.random.default_rng(1)

def cor62(trials=1500,M=2048):
    worst=-1e9
    x=(np.arange(M)+0.5)/M
    for _ in range(trials):
        N=rng.integers(1,9)
        typ=rng.integers(0,3)
        if typ==0: m=np.sort(rng.choice(np.arange(0,40),N+1,replace=False))
        elif typ==1: m=np.arange(N+1)
        else: m=2**np.arange(N+1)-1
        if rng.random()<0.4 and typ==1:
            th=rng.random(); z0=np.exp(2j*np.pi*th); c=np.array([math.comb(N,j)*(-z0)**(N-j) for j in range(N+1)])
            f=(2*np.abs(np.sin(np.pi*(x-th))))**N      # |z-z0|^N without cancellation
        else:
            c=rng.normal(size=N+1)+1j*rng.normal(size=N+1)
            f=np.abs(np.exp(2j*np.pi*np.outer(x,m)) @ c)
        # worst F of given measure = where |f| is smallest
        o=np.sort(np.log(f+1e-300))
        for frac in (0.1,0.25,0.5,0.75,1.0):
            k=int(frac*M); mm=k/M
            rhs=N/mm*math.log(2)+o[:k].mean()
            worst=max(worst,(math.log(np.abs(c).sum())-rhs)/N)
    return worst
print("(A) max of [log W - (N/m)log2 - mean_F log|f|]/N  (must be <= 0 up to quadrature):",cor62())

def B(trials=300000):
    A=10**rng.uniform(-2,2,trials); n0=rng.uniform(0,1,trials); n1=rng.uniform(0,1,trials)
    u=rng.uniform(0,.5,trials); v=rng.uniform(0,.5,trials)
    a1=np.exp(-A*n0*u); b1=np.exp(-A*n1*u); a=np.exp(-A*n0*(u+v)); b=np.exp(-A*n1*(u+v)); r=np.exp(-A*(n0+n1)*(u+v/2))
    f1=a+a1*b-r*(1+a+a1+b)+2*r*r
    f2=b+b1*a-r*(1+a+b1+b)+2*r*r
    # direct minimisation of the lower bound for Q over x+y=1 and admissible X',Y'
    worst=1e9
    for s in np.linspace(0,1,41):
        x=s; y=1-s
        X0=(a1-a)*x; X1=(1-a)*x; Y0=(b1-b)*y; Y1=(1-b)*y
        gap=np.where(X0>Y1,np.sqrt(X0)-np.sqrt(Y1),np.where(Y0>X1,np.sqrt(Y0)-np.sqrt(X1),0.0))
        Q=a*x+b*y+0.5*gap**2
        worst=min(worst,(Q-r).min())
    return f1.min(),f2.min(),worst
print("(B) min f1, min f2, min(Q-r) (must be >= -1e-15):",B())
print("(C) 8log2=%.6f 9log2=%.6f 4log2=%.6f; at m=.155: 2^(1/m)=%.3f, 16e/(pi m)=%.3f"%(8*math.log(2),9*math.log(2),4*math.log(2),2**(1/.155),16*math.e/(math.pi*.155)))
g=lambda al:2/al*math.log(16*math.e/math.pi/(1-al))
al=np.linspace(.01,.99,9801); print("    w = min 2/alpha log(16e/(pi(1-alpha))) =",min(g(t) for t in al))
