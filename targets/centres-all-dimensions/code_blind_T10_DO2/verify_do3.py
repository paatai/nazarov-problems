# Curated by Paata Ivanisvili
"""Independent exact verification (FLINT polynomials) of the two certificates (a), (b) of DO3."""
import numpy as np, json
from fractions import Fraction as Fr
from flint import fmpq
from verify_independent import ctx,u,c,s,r,SC,bas,bsr,lin
def run(which):
    Z=np.load('do3_cert_%s.npz'%which); L=[Z['b%d'%i] for i in range(len(Z.files))]; k,ce,d=3,2,4; cq=ce+1
    one=ctx.from_dict({(0,0,0,0):fmpq(1)}); Y=1-r; ell=u+1+Y/2; mu=fmpq(98,100) if which=='a' else fmpq(1); P=ctx.from_dict({})
    sq=lambda M,B: sum((lin(M[:,j],B)**2 for j in range(M.shape[1])),ctx.from_dict({}))
    mult=[one,Y,ell,Y*ell]; deg=[k,k-1,k-1,k-2]
    for b in range(4):
        B=bas(deg[b],ce); assert len(B)==L[b].shape[0]; F=sq(L[b],B)*mult[b]
        P+=d*F+(u-1)*F.derivative(0)+(s-c)*F.derivative(2)+2*(r-u)*F.derivative(3)
    for b in range(4):
        B=bas(deg[b],cq); assert len(B)==L[4+b].shape[0]; P+=sq(L[4+b],B)*mult[b]
    def quad(M,B1,B2,q11,q12,q22):
        n=len(B1); assert n+len(B2)==M.shape[0]; R=ctx.from_dict({})
        for j in range(M.shape[1]): al=lin(M[:n,j],B1); be=lin(M[n:,j],B2); R+=q11*al*al+2*q12*al*be+q22*be*be
        return R
    P+=quad(L[8],bas(k-1,cq),bas(k,cq-1),r-s*s,u-c*s,1-c*c)+Y*quad(L[9],bas(k-2,cq),bas(k-1,cq-1),r-s*s,u-c*s,1-c*c)
    P+=quad(L[10],bsr(k-1),bsr(k),mu*r-u*u,mu*s-u*c,mu-c*c)+Y*quad(L[11],bsr(k-2),bsr(k-1),mu*r-u*u,mu*s-u*c,mu-c*c)
    if which=='b': P+=(c*c-fmpq(1,100))*(sq(L[12],bsr(k))+Y*sq(L[13],bsr(k-1)))
    else: assert len(L)==12
    D={}
    for (a_,b_,i_,j_),v in P.to_dict().items():
        v=Fr(int(v.p),int(v.q))
        if (a_,b_) in ((1,0),(0,1)): continue
        if a_==1 and i_==0 and j_==0: a_,b_,i_=0,b_+1,1
        D[(a_,b_,i_,j_)]=D.get((a_,b_,i_,j_),0)+v
    U0=D.pop((0,0,0,0)); D[(0,0,1,0)]=D.get((0,0,1,0),0)+1
    return U0+sum(abs(v) for v in D.values())
for w in 'ab':
    U=run(w); print('certificate',w,'verified: |g| <= %.8f'%float(U),'< 0.68964163 :',U<Fr(68964163,10**8))
