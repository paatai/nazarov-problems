# Curated by Paata Ivanisvili
# Prop. 4.3: content of a far component Q of S with respect to T (high precision).
# max of int_Q |F|^2 / int_{R\S} |F|^2 over PW_{tT}: largest eigenvalue of (1-A_S)^{-1} A_Q.
import math, time
from flint import arb, arb_mat, acb, acb_mat, ctx
from full_pairs import gl, pi
from martin import Martin
ctx.prec=300
def nodes(T,HS,t):
    X=[];W=[]
    for a,b in T:
        n=int(math.pi*t*(b-a)*HS/2)+(50 if b-a>.5 else 24)
        x,w=gl(n); a=arb(str(a)); b=arb(str(b))
        X+=[(a+b)/2+(b-a)/2*xi for xi in x]; W+=[((b-a)/2*wi).sqrt() for wi in w]
    return X,W
def kern(S,X,W,t):
    """real symmetric kernels; S symmetric, Q = pair of mirror components"""
    N=len(X); tp=2*pi*t; pos=[(arb(str(max(a,0))),arb(str(b))) for a,b in S if b>0]
    M=[[None]*N for _ in range(N)]
    for i in range(N):
        for j in range(i+1):
            v=arb(0)
            if i==j:
                for a,b in pos: v+=2*(b-a)
            else:
                d=tp*(X[i]-X[j])
                for a,b in pos: v+=2*((d*b).sin()-(d*a).sin())/d
            v=arb((t*v*W[i]*W[j]).mid()); M[i][j]=v; M[j][i]=v
    return M
def logmax(S,Q,T,t):
    HS=max(b for a,b in S)-min(a for a,b in S); X,W=nodes(T,HS,t); N=len(X)
    MS=kern(S,X,W,t); MQ=arb_mat(kern(Q,X,W,t))
    A=arb_mat([[ (1 if i==j else 0)-MS[i][j] for j in range(N)] for i in range(N)]).inv()
    v=arb_mat([[W[i]*(1+X[i])] for i in range(N)]); lam=None
    for _ in range(40):
        b=A*(MQ*v); nb=sum((b[i,0]**2 for i in range(N)),arb(0)).sqrt(); lam=nb; v=arb_mat([[arb((b[i,0]/nb).mid())] for i in range(N)])
    return lam.log()
K=(-.5,.5)
for S,Q in (([(-1.05,-1.0),K,(1.0,1.05)],[(-1.05,-1.0),(1.0,1.05)]),([(-.7,-.6),K,(.6,.7)],[(-.7,-.6),(.6,.7)])):
    xQ=.5*(Q[1][0]+Q[1][1]); q=Q[1][1]-Q[1][0]; lamQ=xQ/math.sqrt(xQ*xQ-.25)
    U=Martin(S)
    for T in ([K],[K,(1.0,1.05)],[(-2.05,-2.0),K,(.8,.85)],[(-.7,-.6),K,(.6,.7)]):
        t1,t2=16,24; t0=time.time()
        sl=float((logmax(S,Q,T,t2)-logmax(S,Q,T,t1))/(2*pi*(t2-t1)))
        print("Q at %.3f |Q|=%.2f  T=%-42s slope=%.5f  max_Q u_S=%.5f  lambda|Q|/2=%.5f (%.0fs)"%(xQ,q,T,sl,U.comp_max(2)[0],lamQ*q/2,time.time()-t0),flush=True)
