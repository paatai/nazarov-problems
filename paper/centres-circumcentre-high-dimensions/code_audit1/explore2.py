# Curated by Paata Ivanisvili
# Paper audit 1 of N121: floating point values of both sides of Lemma 2.3 and (2.13), used by soundness.py
from explore import *
def rhs2(c,t): return c+max(c-t,0)/6+2*(1-t)/6
def F2(x):
    s,t,y,h=x
    t=min(max(t,0.9),0.9875);s=min(max(s,0),1);y=min(max(y,0),1);h=min(max(h,0),1)
    c=c0(t)+s*(1-c0(t))
    return lhs(c,t,y,h)[0]-rhs2(c,t)
if __name__=="__main__":
    best=[]
    for t in np.linspace(0.9,0.9875,6):
        res=[]
        for s in np.linspace(0,1,6):
            for y in np.linspace(0.,1,11):
                for h in np.linspace(0,1,6):
                    res.append((F2((s,t,y,h)),s,t,y,h))
        res.sort();print(round(t,4),[tuple(round(float(v),4) for v in r) for r in res[:3]])
        best+=res[:3]
    best.sort()
    for b in best[:8]:
        r=minimize(F2,b[1:],method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-10,maxiter=2000))
        print(r.fun,r.x)
