# Curated by Paata Ivanisvili
# Question (Q): p in H_Lambda (m+1 frequencies, spread S = c m) with m zeros T in [0,1]: number of zeros in |z-1/2| < R by winding number. Expected m if c R is small.
import sys,random,math,cmath
from flint import acb,arb,acb_mat,ctx
random.seed(int(sys.argv[1])); c=float(sys.argv[2]); R=float(sys.argv[3]); tmax=float(sys.argv[4])
import time; t0=time.time(); bad=0; tot=0; mx=0
while time.time()-t0<tmax:
    m=random.choice([1,2,3,5,8,12,20,30]); ctx.prec=200+40*m; S=c*m
    ty=random.choice(["unif","rand","clus+sparse","2clus","clus+1","prog+clus"])
    n=m+1
    if ty=="unif": lam=[S*j/m for j in range(n)]
    elif ty=="rand": lam=sorted([0,S]+[S*random.random() for _ in range(n-2)])
    elif ty=="2clus": k=random.randint(1,n-1); lam=[1e-3*j for j in range(k)]+[S-1e-3*j for j in range(n-k)]
    elif ty=="clus+1": lam=[1e-3*j for j in range(n-1)]+[S]
    elif ty=="prog+clus":
        k=max(2,int(S/(2*math.pi))+1); k=min(k,n); lam=[S*j/max(k-1,1) for j in range(k)]+[S/2+1e-3*(j+1) for j in range(n-k)]
    else: k=random.randint(1,max(1,n//4)); lam=[1e-3*j for j in range(n-k)]+[S*random.random() for _ in range(k-1)]+[S]
    c0=sum(lam)/n; lam=[l-c0 for l in lam]
    tt=random.choice(["unif","ends","two","one","rand"])
    if tt=="unif": T=[(j+.5)/m for j in range(m)]
    elif tt=="rand": T=[random.random() for _ in range(m)]
    elif tt=="ends": T=[random.choice([0,1])+0.0 for _ in range(m)]
    elif tt=="one": a=random.random(); T=[a]*m
    else: a,b=random.random(),random.random(); q=random.random(); T=[a if random.random()<q else b for _ in range(m)]
    T=[t*(1-1e-3)+1e-3*j/m*1.0 for j,t in enumerate(T)]
    row=lambda z:[(acb(0,1)*arb(l)*z).exp() for l in lam]
    A=acb_mat(n,n,[v for t in T for v in row(acb(t))]+row(acb(.37,2.9)))
    try: co=A.solve(acb_mat(n,1,[acb(0)]*m+[acb(1)]))
    except Exception: continue
    M=max(64,16*n); pts=[acb(.5)+acb(R)*acb(0,2*math.pi*k/M).exp() for k in range(M)]
    v=[sum((co[i,0]*e for i,e in enumerate(row(z))),acb(0)) for z in pts]
    w=0.0
    for k in range(M):
        q=v[(k+1)%M]/v[k]; w+=cmath.phase(complex(float(q.real.mid()),float(q.imag.mid())))
    w=round(w/(2*math.pi)); tot+=1
    if w!=m:
        bad+=1
        if bad<6: print("zeros %d m=%d c=%.2f R=%.2f"%(w,m,c,R),ty,tt,flush=True)
        mx=max(mx,(w-m)/m)
print("c=%.2f R=%.2f: %d of %d with a different number; max excess/m %.3f"%(c,R,bad,tot,mx))
