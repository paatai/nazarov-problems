# Curated by Paata Ivanisvili
# exact heights th_j(x) = (1/2)log sup{|F_j(x)|^2 : F in PW_Sigma, int_{S^c}|F|^2 <= 1}, th_0 for F itself; units of pi
import math, numpy as np
from flint import arb, acb, acb_mat, ctx
from hp import gl, I2pi
FAC=2.9
def prep(S,G,extra=34):
    hull=S[-1][1]-S[0][0]; X=[];W=[];lab=[]
    for j,(l,r) in enumerate(G):
        n=int(extra+FAC*hull*(r-l)+0.5); xs,ws=gl(n); c=(arb(l)+arb(r))/2; h=(arb(r)-arb(l))/2
        X+=[(c+h*x).mid() for x in xs]; W+=[(h*w).mid() for w in ws]; lab+=[j]*n
    N=len(X); sq=[w.sqrt().mid() for w in W]; ip=I2pi(); E=[[(ip*arb(e)*x).exp().mid() for x in X] for lr in S for e in lr]
    tot=sum((arb(r)-arb(l) for l,r in S),arb(0)); M=acb_mat(N,N)
    for a in range(N):
        for b in range(a+1):
            if a==b: v=acb(1)-tot*W[a]
            else:
                d=X[a]-X[b]; s=acb(0)
                for i in range(len(S)): s+=E[2*i+1][b]*E[2*i+1][a].conjugate()-E[2*i][b]*E[2*i][a].conjugate()
                v=-(s/(-ip*d))*sq[a]*sq[b]
            v=v.mid(); M[a,b]=v; M[b,a]=v.conjugate()
    return X,sq,lab,M
def heights(S,G,xs):
    """array [th_0, th_1, ..., th_N](x) in units of pi, and kappa(x) = log-volume of (F_j(x))_j"""
    X,sq,lab,M=prep(S,G); N=len(X); ip=I2pi(); J=len(G); R=acb_mat(N,J*len(xs))
    for q,x in enumerate(xs):
        for a in range(N): R[a,J*q+lab[a]]=((ip*arb(x)*X[a]).exp()*sq[a]).conjugate().mid()
    Y=M.solve(R,algorithm='approx'); out=[]
    for q,x in enumerate(xs):
        Gm=acb_mat(J,J)
        for i in range(J):
            for j in range(J):
                t=acb(0)
                for a in range(N):
                    if lab[a]==i: t+=R[a,J*q+i].conjugate()*Y[a,J*q+j]
                Gm[i,j]=t.mid()
        h=[Gm[i,i].real for i in range(J)]; t=acb(0)
        for i in range(J):
            for j in range(J): t+=Gm[i,j]
        d=Gm.det().real; out.append([float(v.log().mid())/(2*math.pi) for v in [t.real]+h+[d]])
    return np.array(out)
if __name__=='__main__':
    import time; ctx.prec=260; t=time.time()
    S=[(-1.6,0.6),(0.9,2.0)]; G=[(-1.7,.5),(0.8,1.9)]; xs=np.linspace(-2.2,2.6,49); H=heights(S,G,xs); print('T',3.3*3.3,'|S||G|/2',3.3*3.3/2,time.time()-t)
    for x,h in zip(xs,H): print(round(x,2),np.round(h,3))
