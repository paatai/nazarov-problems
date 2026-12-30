# Curated by Paata Ivanisvili
# Numerical test of the inequalities of Lemma 1 and Lemma 2 of constructor_A.md (evidence only; the proofs are in the text).
import numpy as np
def D(y,n):
    s=np.abs(np.sin(np.pi*y)); s=np.maximum(s,1e-15)
    return np.minimum(np.abs(np.sin(np.pi*n*y))/s,n)**4/n**3
worst={}
def rec(name,val):
    worst[name]=max(worst.get(name,0),val)
for n in (1,2,3,5,10,40,150):
    M=max(20000,400*n); y=(np.arange(M)+0.5)/M; d=D(y,n)
    rec('1a int|D|<=1',d.mean()); rec('1a int|D|^2<=n',(d**2).mean()/n)
    rec('1b <=4/n',(d*np.abs(np.sin(np.pi*y))).mean()*n/4)
    for eta in (0.01,0.05,0.1,0.25):
        m=(y>eta)&(y<1-eta); rec('1c',d[m].sum()/M*24*(n*eta)**3)
for L in (2,3,8,33,200):
    for n in (1,2,6,25,60):
        for a in (0.5,0.3,0.1,0.02):
            P=L+1-a; eta=a/2; M=int(24*(4*n*P+L))+4000
            t=(np.arange(M)+0.5)/M; g=D(P*t+eta,n)*np.abs(np.sin(np.pi*L*t)/np.sin(np.pi*t))
            rec('2(2) symmetry',np.max(np.abs(g-g[::-1]))/(n*L))
            for de in (0.001,0.01,0.05,0.2,0.4,0.499):
                lhs=g[t<de].sum()/M; rhs=8*(de+1/L+(a+1/n)*np.log(L+1)+(n*a)**-3.0)
                rec('2(3)',lhs/rhs)
                m=(t>de)&(t<1-de); rec('2(4)',(g[m]**2).sum()/M/(n/(3*de**2)))
print("largest quotient left side / right side (must be <= 1; symmetry must be ~0):")
for k,v in worst.items(): print(f"  {k:18s} {v:.4g}")
