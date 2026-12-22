# Curated by Paata Ivanisvili
import sys,time,json
from lpfull import *
import sympy as sp
def poly_xe(H,K,L):
    """p(x,e) = sum beta(u,v) E_inf(u,v)/(|G_{-K}|^2 eta) * (H-2)!  as sympy polynomial, exact"""
    x,e=sp.symbols('x e')
    top=H+K+1
    b=[(x+j,sp.Integer(1)) for j in range(-K,top)]
    def cE(n): return sp.Rational(sp.factorial(H-2),sp.factorial(n-2)) if n>=2 else sp.Integer(0)
    pre={-K:sp.Integer(1)}
    for u in range(-K,top): pre[u+1]=sp.expand(pre[u]*((x+u)**2+e))
    tot=0
    for (u,v),c in L.items():          # u>v ; E(v,u)
        n=u+v
        if n<2: continue
        re,im=sp.Integer(1),sp.Integer(0)
        for j in range(v,u): re,im=sp.expand(re*(x+j)-e*im),sp.expand(im*(x+j)+re)
        tot+=sp.Rational(c.numerator,c.denominator)*cE(n)*sp.expand(pre[v]*im)
    return sp.Poly(sp.expand(tot),x,e)
def grid(extra=1):
    es=sorted(set([0.0]+[round(10**k,8) for k in np.arange(-2.6,7.01,0.1)]+[0.1*j for j in range(1,100)]+[10+0.5*j for j in range(60)]))
    ls=list(range(0,22))+[24,28,32,38,45,55,70,90,130,200,400,1000,5000]
    return [(l,Fr(e).limit_denominator(10**8)) for l in ls for e in es if not (e==0 and l==1)]
if __name__=="__main__":
    H,K=int(sys.argv[1]),int(sys.argv[2]); F=nullspace_forms(H,K); t0=time.time()
    m,co,act,st=solve(H,None,K,grid(),F,box=1e8)
    print("margin",m,"status",st,"%.0fs"%(time.time()-t0)); 
    piv=[]
    for L in F:
        # pivot = first key in sorted order with coefficient 1 not in others
        ks=[k for k in L if L[k]==1 and all(k not in M for M in F if M is not L)]; piv.append(min(ks))
    c=[float(v.mid()) for v in co]
    for k,v in zip(piv,c): print(k,"%.6g"%v)
    json.dump({"H":H,"K":K,"margin":m,"piv":piv,"c":c,"act":[(l,float(e)) for l,e in act]},open("sol_%d_%d.json"%(H,K),"w"))
