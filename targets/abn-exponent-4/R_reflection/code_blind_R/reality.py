# Curated by Paata Ivanisvili
# Test of reality (R3) and reflection (R4): K(x,x) = matrix of the norm p_x on C^N for the norm int_{R\S}|F|^2 on PW_{t Sigma}.
# K_jk(x,x) = Q_j(x,x) delta_jk + < R Q_k(.,x), Q_j(.,x) >_{L2(S)},  R = (1 - 1_S Q 1_S)^{-1}.
import flint, math, sys
from flint import arb, acb, acb_mat, ctx
from delta import nodes
def ker(p,q,d):                                  # kernel of the projection to frequencies [p,q]/(2 pi)
    if d==0: return acb((q-p)/(2*arb.pi()))
    return (acb(0,q*d).exp()-acb(0,p*d).exp())/(2*arb.pi()*acb(0,1)*d)
def Kmat(S,Sig,t,xs,prec=300):
    ctx.prec=prec; pi=arb.pi(); band=max(b for a,b in Sig)-min(a for a,b in Sig); sh=(Sig[0][0]+Sig[-1][1])/2
    X,W=nodes(S,int(2.6*t*band+50)); n=len(X); E=[(2*pi*t*(arb(a)-arb(sh)),2*pi*t*(arb(b)-arb(sh))) for a,b in Sig]; N=len(E)
    M=acb_mat(n,n)
    for i in range(n):
        for j in range(i+1):
            k=sum((ker(p,q,X[i]-X[j] if i!=j else 0) for p,q in E),acb(0)); v=-k*W[i]*W[j]
            if i==j: v+=1
            M[i,j]=v.mid(); M[j,i]=v.conjugate().mid()
    B=acb_mat(n,N*len(xs))
    for a,x in enumerate(xs):
        for k,(p,q) in enumerate(E):
            for i in range(n): B[i,a*N+k]=(ker(p,q,X[i]-arb(x))*W[i]).mid()
    Z=M.solve(B,algorithm='approx'); out=[]
    for a,x in enumerate(xs):
        K=acb_mat(N,N)
        for j in range(N):
            for k in range(N):
                s=sum((B[i,a*N+j].conjugate()*Z[i,a*N+k] for i in range(n)),acb(0))
                if j==k: s+=(E[j][1]-E[j][0])/(2*pi)
                K[j,k]=s.mid()
        out.append(K)
    return out
def ratio(K1,K2):                                # largest eigenvalue of K2^{-1}K1 (power iteration)
    A=K2.solve(K1,algorithm='approx'); N=A.nrows(); b=acb_mat(N,1,[acb(1,.3*i+.1) for i in range(N)]); r=None
    for _ in range(60):
        z=A*b; nz=sum((abs(z[i,0])**2 for i in range(N)),arb(0)).sqrt(); r=nz.mid(); b=acb_mat(N,1,[(z[i,0]/nz).mid() for i in range(N)])
    return float(r.log().mid())/2
def conj(K): return acb_mat(K.nrows(),K.ncols(),[K[i,j].conjugate() for i in range(K.nrows()) for j in range(K.ncols())])
S=[(0.0,1.0),(1.12,1.25)]; Sig=[(0.0,.5),(.62,.95),(1.15,1.7)]
c=.75; xs=[.1,.3,.5,.62,.8,.97,1.06,1.2,1.32,2*c-1.06,2*c-1.2,2*c-1.32,-.1]
for t in (2.,4.,6.,8.):
    K=Kmat(S,Sig,t,xs); f=1/(2*math.pi*t)
    print('t=%g'%t,'reality D_t(x):',' '.join('%.3f'%(f*ratio(conj(k),k)) for k in K),flush=True)
    print('      reflection c=.75, sup log p_{2c-x}/p_x /(2 pi t), 2c-x=1.06,1.2,1.32:',' '.join('%.3f'%(f*ratio(K[6+i],K[9+i])) for i in range(3)),
          '  other direction:',' '.join('%.3f'%(f*ratio(K[9+i],K[6+i])) for i in range(3)),
          '  exponents at x=.5:',' '.join('%.3f'%v for v in sorted([f*.5*float(abs(e).log().mid()) for e in K[2].eig(algorithm='approx')],reverse=True)),flush=True)
