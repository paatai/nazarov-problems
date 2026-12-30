# Curated by Paata Ivanisvili
# Section 9: for V (real functions, symmetric list with multiplicities) and |E|=delta in [0,1], b=1:
# largest q(1) under |q|<=1 on E (linear programming on a grid) for random unions of intervals against the best interval of the same measure
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(11)
def basis(lst,x):
    out=[]
    for a,m in lst:      # frequencies a>0 (cos,sin) or 0, multiplicity m
        for r in range(m):
            if a==0: out.append((x-.5)**r)
            else: out+= [(x-.5)**r*np.cos(a*(x-.5)),(x-.5)**r*np.sin(a*(x-.5))]
    return np.array(out)
def val(lst,E,M=260):
    L=sum(b-a for a,b in E); xs=np.concatenate([np.linspace(a,b,max(6,int(M*(b-a)/L))) for a,b in E])
    A=basis(lst,xs).T; c=basis(lst,np.array([1.0]))[:,0]
    Q,R=np.linalg.qr(A); c2=np.linalg.solve(R.T,c)
    r=linprog(-c2,A_ub=np.vstack([Q,-Q]),b_ub=np.ones(2*len(xs)),bounds=[(None,None)]*len(c2),method='highs')
    return -r.fun
def cn(n,r):
    x=2*r-1; P=[1.0,x]
    for k in range(1,n): P.append(((2*k+1)*x*P[k]-k*P[k-1])/(k+1))
    return sum((2*k+1)*P[k]**2 for k in range(n))**.5
for name,lst in [('{-a,-a,a,a}, a=3.1',[(3.1,2)]),('{-a,-a,0,0,a,a}, a=6.2',[(6.2,2),(0,2)]),('{-a,-b,0,b,a}, a=6.2,b=3.0',[(6.2,1),(3.0,1),(0,1)]),('{-3a,-a,a,3a}+{0,0}, a=3.1',[(9.3,1),(3.1,1),(0,2)])]:
    n=sum(m*(2 if a else 1) for a,m in lst)
    for d in (.3,.6):
        best=max(val(lst,[(s,s+d)]) for s in np.linspace(0,1-d,15))
        w=0
        for _ in range(120):
            k=rng.integers(2,4); g=np.sort(rng.random(2*k-1)); 
            le=rng.dirichlet(np.ones(k)*rng.choice([.5,2]))*d; ga=rng.dirichlet(np.ones(k+1)*rng.choice([.4,2]))*(1-d)
            p=0;E=[]
            for i in range(k): p+=ga[i]; E.append((p,p+le[i])); p+=le[i]
            w=max(w,val(lst,E))
        print(name,'n',n,'delta',d,'best interval',round(best,3),'best of 120 random unions',round(w,3),'c_n',round(cn(n,1/d),3))
