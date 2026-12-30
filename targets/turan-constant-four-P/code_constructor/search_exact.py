# Curated by Paata Ivanisvili
# Line N: search for violations of the exact L^2 statement (X)
#   K_{Lambda,E}(0,0) <= delta^{-1} sum_{k<n} (2k+1) P_k(2/delta-1)^2,  E in [0,1], |E| = delta,
# for lists with resonances (clusters + progressions), hill climbing in Lambda and E.
import sys,math,random
from flint import arb,acb,acb_mat,ctx
ctx.prec=320
def Kval(L,E):
    n=len(L); A=acb_mat(n,n)
    for i in range(n):
        for j in range(i,n):
            D=arb(L[i])-arb(L[j])
            if L[i]==L[j]: v=acb(sum((arb(b)-arb(a) for a,b in E),arb(0)))
            else:
                v=acb(0)
                for a,b in E: v+=((acb(0,1)*D*arb(b)).exp()-(acb(0,1)*D*arb(a)).exp())
                v=v/acb(0,D)
            A[i,j]=v; A[j,i]=v.conjugate()
    one=acb_mat(n,1,[acb(1)]*n)
    try: X=A.solve(one)
    except Exception: return None
    s=sum((X[i,0] for i in range(n)),acb(0)).real
    if not (s>0): return None
    return float(s.log().mid())
def Kpol(n,d):
    x=2/d-1; p0,p1=1.0,x; s=1.0
    for k in range(1,n):
        s+=(2*k+1)*p1*p1; p0,p1=p1,((2*k+1)*x*p1-k*p0)/(k+1)
    return math.log(s/d)
def mkE(par,delta):
    # par: r widths weights (positive), r gaps weights
    r=len(par)//2; w=[abs(x)+1e-3 for x in par[:r]]; g=[abs(x) for x in par[r:]]
    sw=sum(w); w=[x*delta/sw for x in w]; sg=sum(g)+1e-9; g=[x*(1-delta)/sg for x in g]
    E=[];t=0
    for i in range(r): t+=g[i]; E.append((t,t+w[i])); t+=w[i]
    return E   # last interval ends at 1
def start(n):
    ty=random.choice(["clu+prog","prog","2clu","rand","kprog"])
    g=random.choice([.3,.4,.5,.6,.7,.8,1.0]); st=2*math.pi/g
    if ty=="clu+prog":
        a=random.randint(1,n-1); L=[0.3*random.gauss(0,1) for _ in range(a)]+[st*(j-(n-a)//2+random.choice([0,.5])) for j in range(n-a)]
    elif ty=="prog": L=[st*j for j in range(n)]
    elif ty=="2clu": L=[.3*random.gauss(0,1)+random.choice([0,1])*st*random.choice([1,2]) for _ in range(n)]
    elif ty=="kprog": k=random.choice([2,3]); L=[st*(j//k)+.2*random.gauss(0,1) for j in range(n)]
    else: L=[random.uniform(-1,1)*random.choice([3,10,20]) for _ in range(n)]
    return ty,L
if __name__=="__main__":
    random.seed(int(sys.argv[1])); n=int(sys.argv[2]); delta=float(sys.argv[3]); nit=int(sys.argv[4]); fixclose=len(sys.argv)>5
    kp=Kpol(n,delta); best=-9
    for run in range(10**6):
        ty,L=start(n); r=random.choice([2,2,3]); par=[random.random() for _ in range(2*r)]
        if random.random()<.5:
            par=[1]*r+[random.random()*.5]+[1]*(r-1)
        f=Kval(L,mkE(par,delta)); 
        if f is None: continue
        f0=f; sL=1.0; sP=.2
        for it in range(nit):
            L2=[x+sL*random.gauss(0,1)*(random.random()<.4) for x in L]; P2=[x+sP*random.gauss(0,1)*(random.random()<.5) for x in par]
            f2=Kval(L2,mkE(P2,delta))
            if f2 is not None and f2>f: L,par,f=L2,P2,f2; sL*=1.15; sP*=1.1
            else: sL*=.97; sP*=.98
            if sL<1e-3: sL=.5
            if sP<1e-3: sP=.1
        ex=(f-kp)/(2*(n-1))
        spread=max(L)-min(L)
        if ex>-0.02 and spread>.5*n or ex>1e-9: print("n=%d d=%.2f %s start %.4f end %.5f spread/n %.2f E=%s L=%s"%(n,delta,ty,(f0-kp)/(2*(n-1)),ex,spread/n,[(round(a,3),round(b,3)) for a,b in mkE(par,delta)],[round(x,2) for x in sorted(L)]),flush=True)
        best=max(best,ex)
        if run%5==0: print("run",run,"best",round(best,6),flush=True)
