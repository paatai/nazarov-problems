# Independent numerics for Theorem A (evidence only): smallest leakage delta(E,Sigma) for Sigma = one interval of length b
# or two intervals of length b with gap g, E optimised by alternating maximisation from many starts.
import numpy as np
rng=np.random.default_rng(1)
def setup(S,L,h):
    # periodic model: period L, frequencies k/L in S; time grid step h
    k=np.arange(-int(40*L),int(40*L)+1)/L
    w=np.zeros(len(k),bool)
    for a,b in S: w|=(k>=a-1e-12)&(k<b-1e-12)
    xi=k[w]; t=np.arange(0,L,h); F=np.exp(2j*np.pi*np.outer(t,xi))*np.sqrt(h/L)   # columns orthonormal
    return t,F
def leak(F,mask):
    A=F[~mask]; M=A.conj().T@A; e,v=np.linalg.eigh(M); return max(e[0],1e-300),v[:,0]
def optimise(F,n,starts,it=60):
    best=(1,None); N=F.shape[0]
    for m in starts:
        last=2
        for _ in range(it):
            d,v=leak(F,m); f=np.abs(F@v)**2; idx=np.argsort(-f)[:n]; m2=np.zeros(N,bool); m2[idx]=True
            if d>=last-1e-15*0-last*1e-9: break
            last=d; m=m2
        d,v=leak(F,m)
        if d<best[0]: best=(d,m.copy())
    return best
L,h=16.0,1/64
def comps(m): 
    x=np.concatenate([[m[-1]],m]); return int(np.sum(x[1:]&~x[:-1]))
print("b=1 fixed; columns: -log delta (number of components of the best E)")
for a in (1.0,2.0,3.0):
    n=int(round(a/h)); row=[]
    for S in ([(0,1)],[(0,1),(1.5,2.5)],[(0,1),(2,3)],[(0,1),(3,4)],[(0,1),(6,7)]):
        t,F=setup(S,L,h); N=len(t); st=[]
        m=np.zeros(N,bool); m[:n]=True; st.append(m)
        for q in (2,3,5,8,13):
            m=np.zeros(N,bool)
            for j in range(q): m[(j*int(N/q/2))%N:(j*int(N/q/2))%N+max(1,n//q)]=True
            st.append(m)
        for _ in range(12):
            f=np.abs(F@(rng.normal(size=F.shape[1])+1j*rng.normal(size=F.shape[1])))**2; m=np.zeros(N,bool); m[np.argsort(-f)[:n]]=True; st.append(m)
        # beat patterns for two pieces
        if len(S)==2:
            D=S[1][0]-S[0][0]
            for W in (1.5,2,3,4):
                env=np.exp(-((t-L/2)/(W*a/2))**2)*np.cos(np.pi*D*(t-L/2))**2; m=np.zeros(N,bool); m[np.argsort(-env)[:n]]=True; st.append(m)
        d,m=optimise(F,n,st); row.append("%.2f (%d)"%(-np.log(d),comps(m)))
    print("|E|=%.1f:"%a,"  one: %s   gap .5: %s   gap 1: %s   gap 2: %s   gap 5: %s"%tuple(row), "   pi*b|E| = %.2f"%(np.pi*a))
