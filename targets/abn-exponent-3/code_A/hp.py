# Curated by Paata Ivanisvili
# high precision: delta(S,Sigma) = 1-||P_S P_Sigma||^2 and all end point rates; S, Sigma lists of (l,r)
from flint import arb, acb, acb_mat, ctx
import math
from functools import lru_cache
ctx.prec=240
@lru_cache(None)
def gl(n):
    xs=[];ws=[]
    for k in range(n):
        x,w=arb.legendre_p_root(n,k,weight=True); xs.append(x.mid()); ws.append(w.mid())
    return xs,ws
def I2pi(): return acb(0,2*arb.pi())
def solve(S,G,it=3,extra=26,v0=None):
    hull=S[-1][1]-S[0][0]; X=[];W=[]
    for l,r in G:
        n=int(extra+1.7*hull*(r-l)+0.5); xs,ws=gl(n); c=(arb(l)+arb(r))/2; h=(arb(r)-arb(l))/2
        X+=[(c+h*x).mid() for x in xs]; W+=[(h*w).mid() for w in ws]
    N=len(X); sq=[w.sqrt().mid() for w in W]; ip=I2pi()
    E=[[ (ip*arb(e)*x).exp() for x in X] for lr in S for e in lr]      # e(+e xi)
    tot=arb(0)
    for l,r in S: tot+=arb(r)-arb(l)
    M=acb_mat(N,N)
    for a in range(N):
        for b in range(a+1):
            if a==b: v=acb(1)-tot*W[a]
            else:
                d=X[a]-X[b]; s=acb(0)
                for i in range(len(S)): s+= E[2*i+1][b]*E[2*i+1][a].conjugate()-E[2*i][b]*E[2*i][a].conjugate()
                v=-(s/(-ip*d))*sq[a]*sq[b]
            v=v.mid(); M[a,b]=v; M[b,a]=v.conjugate()
    v=acb_mat(N,1,[acb(1+0.1*((7*k)%5),0.05*((3*k)%7)) for k in range(N)])
    for _ in range(it+3):
        v=M.solve(v,algorithm='approx').mid() if hasattr(M,'solve') else None
        nr=arb(0)
        for a in range(N): nr+=v[a,0].real**2+v[a,0].imag**2
        nr=nr.sqrt().mid(); v=acb_mat(N,1,[(v[a,0]/nr).mid() for a in range(N)])
    mv=M*v; dl=acb(0)
    for a in range(N): dl+=v[a,0].conjugate()*mv[a,0]
    dl=dl.real.mid(); lam=arb(1)-dl
    # rates at ends of S: |g^(s)|^2/delta, at ends of Sigma: lam |g(e)|^2/delta
    rS=[]
    for i in range(2*len(S)):
        t=acb(0)
        for a in range(N): t+=E[i][a]*v[a,0]*sq[a]
        rS.append(float(((t.real**2+t.imag**2)/dl).mid()))
    fS=[]; rG=[]
    for l,r in G:
        for e in (l,r):
            t=acb(0)
            for a in range(N):
                d=arb(e)-X[a]; s=acb(0)
                for i in range(len(S)):
                    s+=(-ip*arb(S[i][1])*d).exp()-(-ip*arb(S[i][0])*d).exp()
                t+=s/(-ip*d)*v[a,0]*sq[a]
            rG.append(float(((t.real**2+t.imag**2)/(lam*dl)).mid()))
    return float(-(dl.log()).mid()),rS,rG
if __name__=='__main__':
    import time
    for T in (4,12):
        a=math.sqrt(T)/2; t=time.time(); L,rS,rG=solve([(-a,a)],[(-a,a)]); print(T,L,L/(math.pi*T),rS,rG,2*a*rS[0]/(math.pi*T),time.time()-t)
    t=time.time(); print(solve([(-2.,-.5),(-.3,1.5)],[(-1.9,0.),(.4,1.6)]),time.time()-t)
