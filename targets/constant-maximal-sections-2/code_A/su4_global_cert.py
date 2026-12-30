# Curated by Paata Ivanisvili
# SU(4) on R^15 (constructor_A16.md, Lemma 60): exact certificate for two polynomial inequalities on the orthant a,b,c,alpha,beta,gamma >= 0:
#   Y4 >= 0   and   T = 95 E0 Y4 - 221184 abc D(N) D_N K^2 >= 0.
# usage:  python3 su4_global_cert.py find    (needs numpy, scipy; writes su4_global_cert.json)
#         python3 su4_global_cert.py check   (pure integer / rational arithmetic; reads su4_global_cert.json)
# Method: for each order of the ratios alpha/a, beta/b, gamma/c substitute (smallest) l, l+m, l+m+n (times a, b or c), expand; every monomial with a negative
# coefficient is dominated by pairs of monomials with positive coefficients: lam*u + v/lam >= 2 sqrt(uv).
import sys, json, itertools
from fractions import Fraction as Fr
ETA=1; K4=2
VAR=("a","b","c","l","m","n")
def const(c): return {(0,)*6:c} if c else {}
def var(i): return {tuple(1 if j==i else 0 for j in range(6)):1}
def add(*Ps):
    R={}
    for P in Ps:
        for k,v in P.items():
            s=R.get(k,0)+v
            if s: R[k]=s
            else: R.pop(k,None)
    return R
def sc(P,c): return {k:v*c for k,v in P.items()} if c else {}
def mul(*Ps):
    R=Ps[0]
    for Q in Ps[1:]:
        S={}
        for k,v in R.items():
            for h,w in Q.items():
                t=(k[0]+h[0],k[1]+h[1],k[2]+h[2],k[3]+h[3],k[4]+h[4],k[5]+h[5]); S[t]=S.get(t,0)+v*w
        R={k:v for k,v in S.items() if v}
    return R
def pw(P,n): return mul(*([P]*n)) if n else const(1)
def d(P,i):
    R={}
    for k,v in P.items():
        if k[i]: t=list(k); t[i]-=1; R[tuple(t)]=v*k[i]
    return R
a,b,c,l,m,n=[var(i) for i in range(6)]
def Dp(a,b,c): return mul(add(a,b),add(b,c),add(a,b,c))
def Pp(a,b,c): return add(mul(add(sc(mul(a,a),15),sc(mul(a,b),25),sc(mul(a,c),20),sc(mul(b,b),20),sc(mul(b,c),25),sc(mul(c,c),15)),add(a,b),add(b,c)),sc(pw(b,4),-2))
def polys(al,be,ga):
    D=Dp(a,b,c); P=Pp(a,b,c); s=add(a,b,c); sg=add(al,be,ga); abc=mul(a,b,c)
    dN=lambda Q: add(mul(d(Q,0),al),mul(d(Q,1),be),mul(d(Q,2),ga))
    DN=dN(D); PN=dN(P); DD=Dp(al,be,ga)
    E0=add(mul(Pp(al,be,ga),D,D),sc(mul(DD,add(mul(PN,D),sc(mul(P,DN),-1))),-1))
    K=add(mul(add(mul(al,b),sc(mul(a,be),-1)),pw(add(b,c),2),pw(s,2)), sc(mul(add(mul(ga,b),sc(mul(c,be),-1)),pw(add(a,b),2),pw(s,2)),-1),
          mul(add(mul(add(al,sc(ga,-1)),s),sc(mul(add(a,sc(c,-1)),sg),-1)),pw(add(a,b),2),pw(add(b,c),2)))
    ip4=add(sc(mul(a,al),3),sc(mul(b,be),4),sc(mul(c,ga),3),sc(add(mul(a,be),mul(b,al)),2),mul(a,ga),mul(c,al),sc(add(mul(b,ga),mul(c,be)),2))      # 4<x,N>
    M=add(sc(add(mul(a,a),mul(c,c)),12-K4),sc(mul(a,c),-36),sc(mul(b,b),24)); MN=dN(M)                                                                  # num2-m2
    br=add(sc(abc,24*(48-2*K4)-24*ETA),sc(mul(a,c,add(a,c)),12*K4),sc(add(pw(a,3),pw(c,3)),4*K4))                                                         # -2 Lap_t(abc m2) - 24 eta abc
    Q=add(mul(add(al,sc(ga,-1)),D),sc(mul(add(a,sc(c,-1)),DN),-1))
    Y4=add(sc(mul(abc,DN,add(mul(M,DN),sc(mul(MN,D),-1))),96),mul(br,DN,D,ip4),sc(mul(abc,Q,Q),-1152))
    T=add(sc(mul(E0,Y4),95),sc(mul(abc,DD,DN,K,K),-221184))
    return T,Y4,E0,K
ORD={"alpha/a<=beta/b<=gamma/c":(mul(a,l),mul(b,add(l,m)),mul(c,add(l,m,n))),
     "beta/b<=alpha/a<=gamma/c":(mul(a,add(l,m)),mul(b,l),mul(c,add(l,m,n))),
     "alpha/a<=gamma/c<=beta/b":(mul(a,l),mul(b,add(l,m,n)),mul(c,add(l,m)))}
LAM=(Fr(1,16),Fr(1,4),Fr(1),Fr(4),Fr(16))
def find(T,maxpairs=90,lams=(1,2,3)):
    import numpy as np, scipy.sparse as sps
    from scipy.optimize import linprog
    pos={k:v for k,v in T.items() if v>0}; neg={k:-v for k,v in T.items() if v<0}
    if not neg: return []
    P=list(pos); ip={k:i for i,k in enumerate(P)}; PA=np.array(P); N=list(neg); info=[]
    for j,g in enumerate(N):
        DD=PA-np.array(g); cnt=0
        for e in DD[np.argsort(np.abs(DD).sum(1),kind="stable")]:
            nz=np.nonzero(e)[0]
            if len(nz)==0 or e[nz[0]]<0: continue
            u=tuple(int(t) for t in np.array(g)+e); v=tuple(int(t) for t in np.array(g)-e)
            if v in ip: info+=[(j,u,v,x) for x in lams]; cnt+=1
            if cnt>=maxpairs: break
    r=[];cc=[];vv=[]
    for k,(j,u,v,x) in enumerate(info): r+=[ip[u],ip[v]]; cc+=[k,k]; vv+=[float(LAM[x])/2*neg[N[j]]/pos[u],float(1/LAM[x])/2*neg[N[j]]/pos[v]]
    nn=len(info); A=sps.csr_matrix((vv,(r,cc)),shape=(len(P),nn)); Aeq=sps.csr_matrix((np.ones(nn),([i[0] for i in info],range(nn))),shape=(len(N),nn))
    res=linprog(np.append(np.zeros(nn),1),A_ub=sps.hstack([A,-np.ones((len(P),1))]).tocsr(),b_ub=np.zeros(len(P)),A_eq=sps.hstack([Aeq,np.zeros((len(N),1))]).tocsr(),b_eq=np.ones(len(N)),bounds=[(0,None)]*(nn+1),method="highs")
    w=res.x[:-1]; out=[]
    for k in np.nonzero(w>1e-7)[0]:
        j,u,v,x=info[k]; q=int(np.ceil(w[k]*10**6)); out.append([list(N[j]),list(u),list(v),x,q])      # weight q/10^6 of |coefficient|
    return out
def check(T,cert):
    use={}; tot={}
    for g,u,v,x,q in cert:
        g,u,v=tuple(g),tuple(u),tuple(v); assert q>=0 and all(2*g[i]==u[i]+v[i] for i in range(6)); assert T.get(g,0)<0 and T.get(u,0)>0 and T.get(v,0)>0
        w=Fr(q,10**6)*(-T[g]); tot[g]=tot.get(g,0)+w; use[u]=use.get(u,0)+w*LAM[x]/2; use[v]=use.get(v,0)+w/LAM[x]/2
    ok=all(tot.get(g,0)>=-v for g,v in T.items() if v<0) and all(w<=T[k] for k,w in use.items())
    return ok, float(max([w/T[k] for k,w in use.items()],default=0)), sum(1 for v in T.values() if v<0)
if __name__=="__main__":
    fn=sys.argv[0].replace(".py",".json"); mode=sys.argv[1]; C=json.load(open(fn)) if mode=="check" else {}; allok=True
    for nm,(al,be,ga) in ORD.items():
        T,Y4,E0,K=polys(al,be,ga)
        if mode=="find": C[nm]={"T":find(T),"Y4":find(Y4)}; json.dump(C,open(fn,"w"),separators=(",",":"))
        for q,Pq in (("T",T),("Y4",Y4)):
            r=check(Pq,C[nm][q]); allok&=r[0]; print(nm,q,"terms",len(Pq),"negative",r[2],"pairs used",len(C[nm][q]),"verified",r[0],"largest used share %.3f"%r[1],flush=True)
    print("ALL VERIFIED" if allok else "FAILED")
