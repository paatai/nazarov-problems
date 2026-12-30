# Curated by Paata Ivanisvili
# Canonical functions theta_1, theta_2 (N = 2) and the harmonic extension h(x) = E_x theta(X_tau) of their common values on S^c.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
from conv_test import build
def canon(S, Sig, xs):
    hs = S[-1][1]-S[0][0]
    y=[];v=[];lab=[]
    for j,(a,b) in enumerate(Sig):
        n=int(16+8*(b-a)*hs); t,w=leggauss(n)
        y+=list((a+b)/2+(b-a)/2*t); v+=list((b-a)/2*w); lab+=[j]*n
    y=np.array(y);v=np.array(v);lab=np.array(lab); sv=np.sqrt(v)
    d=y[:,None]-y[None,:]
    K=np.zeros_like(d,dtype=complex)
    for a,b in S:
        K+=np.exp(-2j*np.pi*d*(a+b)/2)*(b-a)*np.sinc((b-a)*d)
    A=np.eye(len(y))-sv[:,None]*K*sv[None,:]
    w,U=np.linalg.eigh((A+A.conj().T)/2)
    E=np.exp(-2j*np.pi*np.outer(xs,y))*sv[None,:]
    out=[]
    for j in range(len(Sig)):
        c=(E*(lab==j)[None,:]) @ U.conj()
        out.append(0.5*np.log(np.sum(np.abs(c)**2/w[None,:],axis=1)))
    c=E @ U.conj(); out.append(0.5*np.log(np.sum(np.abs(c)**2/w[None,:],axis=1)))
    return out, -0.5*np.log(w[0])
def harm(S, theta_out, X, n=160):
    # solve Lambda h = 0 on S with data theta_out outside (|x|<X), 0 beyond; simple collocation on a uniform grid
    dx=0.02*sum(b-a for a,b in S)/2
    lo=S[0][0]-X; hi=S[-1][1]+X
    g=np.arange(lo,hi,dx)+dx/2
    inS=np.zeros(len(g),bool)
    for a,b in S: inS|=(g>a)&(g<b)
    data=np.where(inS,0,theta_out(g))
    ii=np.where(inS)[0]
    D=g[ii][:,None]-g[None,:]
    W=np.where(np.abs(D)<dx/2,0,dx/np.where(D==0,1,D)**2)
    # singular part: use exact cell integrals
    k=np.rint(np.abs(D)/dx)
    W=np.where(k>0,(1/(np.maximum(k,1)-.5)-1/(k+.5))/dx,0)
    diag=2/(dx*.5)
    M=np.diag(np.full(len(ii),diag))-W[:,ii]
    rhs=W[:,~inS] @ data[~inS]
    h=np.linalg.solve(M,rhs)
    one=np.linalg.solve(M,np.full(len(ii),np.pi))
    return g[ii],h,one
if __name__=="__main__":
    cases=[([1.4,.6],[.2],[.7,.3],[.1]),([1.2,.8],[.4],[.7,.3],[.2]),([1.4,.6],[.1],[.7,.3],[.05]),([1.0,1.0],[.3],[.7,.3],[.1]),([1.5,.5],[.5],[.6,.4],[.3]),([.6,1.4],[.2],[.7,.3],[.1])]
    for sl,sg,c,gg in cases:
        for r in [1.8]:
            S=build(np.array(sl)*r,np.array(sg)*r); Sig=build(np.array(c)*r,np.array(gg)*r)
            f=lambda g: np.maximum(np.maximum(canon(S,Sig,g)[0][0],canon(S,Sig,g)[0][1]),0)
            x,h,u=harm(S,f,6*r)
            (t1,t2,t0),L=canon(S,Sig,x)
            i1=np.argmax(t1); i2=np.argmax(t2)
            psi=t1+t2-h
            print("S",sl,sg,"Sig",c,gg,"r",r,"A",round(L,2),"max t1",round(t1[i1],2),"at",round(x[i1]/r,2),"max t2",round(t2[i2],2),"at",round(x[i2]/r,2))
            print("   at x1: t2",round(t2[i1],2),"h",round(h[i1],2),"psi",round(psi[i1],2)," max psi",round(psi.max(),2),"at",round(x[np.argmax(psi)]/r,2)," bound pi|Sig|u at x1",round(np.pi*sum(c)*r*u[i1]/1,2),flush=True)
