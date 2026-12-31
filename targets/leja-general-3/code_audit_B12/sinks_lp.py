# Curated by Paata Ivanisvili
# B11, Lemma 1 (mu_e=0): Y = int P dnu - sum_k g_B(.,x_k) in B(0,64), nu>=0 on the circle, conditions "regularised value >=0 at x_k" with delta_*=1/Theta. Minimise Y(0) (linear programme),
# then random search over the sink positions (distance of 0 from the sinks = 1) to make Y(0)/log(Theta) small.
import numpy as np
from scipy.optimize import linprog
R=64.; th=2*np.pi*np.arange(360)/360; E=R*np.exp(1j*th); rng=np.random.default_rng(1)
g=lambda z,x: np.log(np.abs((R*R-np.conj(x)*z)/(R*(z-x)+1e-300)))
def solve(x,lT):
    n=len(x); Pm=(R*R-np.abs(x)[:,None]**2)/np.abs(E[None,:]-x[:,None])**2/360; G=g(x[:,None],x[None,:]+0*x[:,None]); reg=np.log((R*R-np.abs(x)**2)/R); np.fill_diagonal(G,0)
    # value at x_k of Y-log(|.-x_k|/delta) = P nu - sum_{i!=k} g(x_k,x_i) - reg_k - log(1/delta)... >= 0
    rhs=G.sum(1)+reg+lT; r=linprog(np.ones(360)/360,A_ub=-Pm,b_ub=-rhs,bounds=(0,None),method="highs"); 
    return r.fun-g(np.zeros(1,complex)[:,None],x[None,:]).sum() if r.status==0 else np.nan
def pos(x,lT):                                                     # Y>=0 outside the discs is implied by the values at the sinks (minimum principle); separation of the sinks >= 4 delta
    d=np.abs(x[:,None]-x[None,:])+9*np.eye(len(x)); return d.min()>4*np.exp(-lT)
for lT in [np.log(1e4),np.log(1e8),np.log(1e16)]:
    out=[]
    for n in [1,2,4,8,16,40]:
        best=9
        for start in range(5):
            x=np.exp(rng.uniform(0,[np.log(1.3),np.log(4),np.log(30)][start%3],n)+2j*np.pi*rng.random(n)); x[0]/=abs(x[0]); v=solve(x,lT)
            for it in range(60 if n<40 else 25):
                y=x.copy(); i=rng.integers(n); y[i]=y[i]*np.exp(rng.normal(0,.4)+1j*rng.normal(0,.6)) if rng.random()<.6 else x[rng.integers(n)]*(1+10**rng.uniform(-lT/2.4,-.3)*np.exp(2j*np.pi*rng.random()))
                m=np.abs(y).min(); y=y/m
                if np.abs(y).max()>60 or not pos(y,lT): continue
                w=solve(y,lT)
                if w<v: x,v=y,w
            best=min(best,v/lT)
        out.append("n=%d: %.3f"%(n,best))
    print("log Theta=%.1f: smallest Y(0)/log Theta found: "%lT+"  ".join(out),flush=True)
print("equally spaced sinks on |x|=1 (LP value against 1-log n/log Theta):")
for lT in [np.log(1e4),np.log(1e8)]:
    print("  log Theta=%.1f: "%lT+"  ".join("n=%d: %.3f (%.3f)"%(n,solve(np.exp(2j*np.pi*np.arange(n)/n),lT)/lT,1-np.log(n)/lT) for n in [3,10,40,150]))
