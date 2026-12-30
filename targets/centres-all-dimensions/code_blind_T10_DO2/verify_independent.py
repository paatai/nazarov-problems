# Curated by Paata Ivanisvili
"""Independent exact verification (own polynomial arithmetic through FLINT, no solver, no code shared with the generator).
Reads certificates.npz / certificates_index.json (integer factors) and the coverings cover_5_48.json, cover_4.json."""
import json, numpy as np, sys
from fractions import Fraction as Fr
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from multiprocessing import Pool
import hlow
ctx=fmpq_mpoly_ctx.get(('u','c','s','r'),Ordering.lex); u,c,s,r=ctx.gens(); SC=2**44
def bas(k,ce): return [(a,e,b,j) for j in range(k//2+1) for a in range(k-2*j+1) for b in range(k-2*j-a+1) for e in range(ce+1)]
def bsr(k): return [(0,0,b,j) for j in range(k//2+1) for b in range(k-2*j+1)]
def lin(col,B): return ctx.from_dict({m:fmpq(int(v),SC) for m,v in zip(B,col) if v!=0})
def check(a):
    i,(d,dl,k,ce,nb,Uf)=a
    Z=np.load('certificates.npz'); L=[Z['c%d_b%d'%(i,b)] for b in range(nb)]
    dq=fmpq(Fr(dl).numerator,Fr(dl).denominator); Y=1-r; ell=u+dq+Y/2; cq=ce+1
    P=ctx.from_dict({})
    sq=lambda M,B: sum((lin(M[:,j],B)**2 for j in range(M.shape[1])),ctx.from_dict({}))
    mults=[ctx.from_dict({(0,0,0,0):fmpq(1)}),Y,ell,Y*ell]; degs=[k,k-1,k-1,k-2]
    for b in range(4):
        B=bas(degs[b],ce); assert len(B)==L[b].shape[0]
        F=sq(L[b],B)*mults[b]
        P+=d*F+(u-1)*F.derivative(0)+(s-c)*F.derivative(2)+2*(r-u)*F.derivative(3)
    for b in range(4):
        B=bas(degs[b],cq); assert len(B)==L[4+b].shape[0]
        P+=sq(L[4+b],B)*mults[b]
    def quad(M,B1,B2,q11,q12,q22):
        assert len(B1)+len(B2)==M.shape[0]; n=len(B1); R=ctx.from_dict({})
        for j in range(M.shape[1]):
            al=lin(M[:n,j],B1); be=lin(M[n:,j],B2); R+=q11*al*al+2*q12*al*be+q22*be*be
        return R
    P+=quad(L[8],bas(k-1,cq),bas(k,cq-1),r-s*s,u-c*s,1-c*c)
    P+=Y*quad(L[9],bas(k-2,cq),bas(k-1,cq-1),r-s*s,u-c*s,1-c*c)
    P+=quad(L[10],bsr(k-1),bsr(k),dq*r-u*u,dq*s-u*c,dq-c*c)
    P+=Y*quad(L[11],bsr(k-2),bsr(k-1),dq*r-u*u,dq*s-u*c,dq-c*c)
    D={}
    for (a_,b_,i_,j_),v in P.to_dict().items():
        v=Fr(int(v.p),int(v.q))
        if (a_,b_) in ((1,0),(0,1)): continue          # mean zero: sum lambda_j p_j = 0
        if a_==1 and i_==0 and j_==0: a_,b_,i_=0,b_+1,1  # E(u - c s) = 0
        D[(a_,b_,i_,j_)]=D.get((a_,b_,i_,j_),0)+v
    U0=D.pop((0,0,0,0)); D[(0,0,1,0)]=D.get((0,0,1,0),0)+1
    U=U0+sum(abs(v) for v in D.values())
    return (d,dl,k,ce),U
if __name__=='__main__':
    meta=json.load(open('certificates_index.json'))
    with Pool(8) as p: best=dict(p.imap_unordered(check,list(enumerate(meta))))
    print('certificates verified:',len(best))
    def cov(chain,d,top,bot,f,strict):
        cur=top
        for o in chain:
            assert Fr(o[0])==cur; U=best[(d,o[0],o[2],o[3])]; nx=Fr(o[1])
            ok=U*U<2*f*f*(1+nx) if strict else U*U<=2*f*f*(1+nx)
            assert ok and nx<cur; cur=nx
        assert cur<=bot; return True
    J=json.load(open('cover_5_48.json'))
    for d in range(5,49): cov(J[str(d)]['chain'],d,Fr(1),Fr(1,d),Fr(105,100)*hlow.hstar_low(d)[0],False)
    print('statement 3 verified for d=5..48')
    J=json.load(open('cover_4.json')); c4=Fr(34482,100000); s3=[];s4=[]
    for key,v in J.items():
        a,b,w=key.split(':'); cov(v['chain'],4,Fr(a),Fr(b),c4*(Fr(105,100) if w=='D3' else 1),w=='D4'); (s3 if w=='D3' else s4).append((Fr(b),Fr(a)))
    for S,lo,hi in ((s3,Fr(2,5),Fr(1)),(s4,Fr(1,4),Fr(2,5))):
        S.sort(); assert S[0][0]==lo and S[-1][1]==hi and all(S[i][1]==S[i+1][0] for i in range(len(S)-1))
    print('statement 3 verified for d=4 (delta>=2/5: factor 1.05; delta<=2/5: factor 1), statement 4 verified')
    d=49; h=hlow.hstar_low(d)[0]; assert Fr(d*d,2*(d+1)*(d+2))<=(Fr(105,100)*h)**2; print('d=49: second-moment bound suffices')
