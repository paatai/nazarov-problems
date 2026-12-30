# Curated by Paata Ivanisvili
# scaling test of (SS): the violating cases of ss.py, Sigma -> lam*Sigma, lam=1,2,3,4 (S fixed)
import numpy as np, sys, time
from flint import acb_mat, acb, arb, ctx
from numpy.polynomial.legendre import leggauss
ctx.prec=700
import flint
_g={}
def gl(n):
    if n not in _g:
        X=[];Y=[]
        for k in range(n):
            x,w=arb.legendre_p_root(n,k,weight=True); X.append(x);Y.append(w)
        _g[n]=(X,Y)
    return _g[n]
def E(S,Sg,extra=45):
    R=(Sg[-1][1]-Sg[0][0])/2; x=[];w=[]
    for a,b in S:
        n=int(5*(b-a)*R+extra); X,Y=gl(n); a=arb(a);b=arb(b); x+=[a+(b-a)*(t+1)/2 for t in X]; w+=[(b-a)*t/2 for t in Y]
    n=len(x); s=[t.sqrt() for t in w]; W=sum((arb(b)-arb(a) for a,b in Sg),arb(0)); tp=2*arb.pi()
    M=[[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            if i==j: v=acb(W)
            else:
                d=x[i]-x[j]; v=acb(0)
                for a,b in Sg:
                    u=tp*d*arb(b); z=tp*d*arb(a); v+=acb(u.cos()-z.cos(),u.sin()-z.sin())
                v=v/acb(0,tp*d)
            v=-v*s[i]*s[j]
            if i==j: M[i][i]=v+1
            else: M[i][j]=v; M[j][i]=v.conjugate()
    Mi=acb_mat(M).inv(); 
    v=acb_mat([[acb(1+.07*i,.03*i)] for i in range(n)]); nn=None
    for _ in range(25):
        v=Mi*v; q=arb(0)
        for i in range(n): q+=abs(v[i,0])**2
        nn=q.sqrt().mid(); v=acb_mat([[acb((v[i,0]/nn).real.mid(),(v[i,0]/nn).imag.mid())] for i in range(n)])
    return float(arb(nn).log())
def cases(seed,num):
    rng=np.random.default_rng(seed); out=[]
    for t in range(num):
        h=float(np.exp(rng.uniform(np.log(.02),np.log(.3)))); W=float(rng.uniform(6,9)); N=int(rng.integers(1,4)); w=rng.dirichlet(np.ones(N)*1.5)*W; g=np.exp(rng.uniform(np.log(.05),np.log(3.),N)); x=-W/2;Sg=[]
        for i in range(N): Sg.append((x,x+w[i])); x+=w[i]+g[i]
        out.append((h,W,N,Sg))
    return out
if __name__=="__main__":
    for seed in range(0,12):
        print(seed,[(round(c[0],3),round(c[1],2),c[2]) for c in cases(seed,4)])
