# Curated by Paata Ivanisvili
# Exponents of complete pairs: delta(S,tT) = smallest eigenvalue of 1-P_{tT}P_S P_{tT}, high precision (ball arithmetic).
# S is symmetric with respect to 0, so the kernel is real. Slope between two values of t, with the factor t^{1/2}.
import time, math
from flint import arb, arb_mat, ctx, arb_poly
from martin import Martin
ctx.prec=500
pi=arb.pi()
cache={}
def gl(n):
    if n in cache: return cache[n]
    r=[arb.legendre_p_root(n,k,weight=True) for k in range(n)]
    cache[n]=([a for a,_ in r],[b for _,b in r]); return cache[n]
def logdelta(S,T,t):
    X=[];W=[]; HS=float(max(b for a,b in S)-min(a for a,b in S))
    for a,b in T:
        n=int(math.pi*t*float(b-a)*HS/2)+(60 if b-a>0.5 else 28)
        x,w=gl(n); a=arb(str(a)); b=arb(str(b))
        X+=[(a+b)/2+(b-a)/2*xi for xi in x]; W+=[((b-a)/2*wi).sqrt() for wi in w]
    N=len(X); tp=2*pi*t
    pos=[(arb(str(max(a,0))),arb(str(b))) for a,b in S if b>0]
    rows=[[None]*N for _ in range(N)]
    for i in range(N):
        for j in range(i+1):
            v=arb(0)
            if i==j:
                for a,b in pos: v+=2*(b-a)
            else:
                d=tp*(X[i]-X[j])
                for a,b in pos: v+=2*((d*b).sin()-(d*a).sin())/d
            v=-t*v*W[i]*W[j]
            if i==j: v+=1
            v=arb(v.mid()); rows[i][j]=v; rows[j][i]=v
    A=arb_mat(rows); Ai=A.inv()
    v=arb_mat([[W[i]*(-4*X[i]**2).exp()] for i in range(N)]); lam=None
    for _ in range(4):
        b=Ai*v; nb=sum((b[i,0]**2 for i in range(N)),arb(0)).sqrt(); nv=sum((v[i,0]**2 for i in range(N)),arb(0)).sqrt()
        lam=nv/nb; v=arb_mat([[arb((b[i,0]/nb).mid())] for i in range(N)])
    return lam.log()
def run(name,S,T,t1,t2):
    t0=time.time(); l1=logdelta(S,T,t1); l2=logdelta(S,T,t2)
    A=float((l1-l2+(arb(t2)/t1).log()/2)/(2*pi*(t2-t1)))
    MS=Martin([(float(a),float(b)) for a,b in S]); MT=Martin([(float(a),float(b)) for a,b in T])
    mS=MS.m(); mT=MT.m(); s=sum(b-a for a,b in S); q=sum(b-a for a,b in T)
    print("%-26s 2A=%.5f  4m(S)m(T)=%.5f  |S||T|=%.5f  d(S)=%.4f d(T)=%.4f  (%.0fs)"%(name,2*A,4*mS*mT,s*q,s-2*mS,q-2*mT,time.time()-t0),flush=True)
if __name__=="__main__":
    K=(-.5,.5)
    P=[("two intervals",[K],[K]),
     ("S=K, T=K+far",[K],[K,(1.2,1.25)]),
     ("near+near",[(-.53,-.51),K,(.51,.53)],[K,(.51,.53)]),
     ("near+far",[(-.53,-.51),K,(.51,.53)],[K,(1.0,1.04)]),
     ("far+far",[(-1.05,-1.0),K,(1.0,1.05)],[K,(1.0,1.05)]),
     ("far+far, other places",[(-1.05,-1.0),K,(1.0,1.05)],[(-2.05,-2.0),K,(.8,.85)]),
     ("dust+dust",[(-.6,-.58),(-.55,-.53),K,(.53,.55),(.58,.6)],[(-.57,-.55),(-.53,-.51),K,(.51,.53),(.55,.57)])]
    for t1,t2 in ((8,12),(16,24)):
        print("t =",t1,t2)
        for n,S,T in P: run(n,S,T,t1,t2)
