# Curated by Paata Ivanisvili
# as hyp.py, with the low eigenspace in multiprecision (python-flint): eigenvalues of the tridiagonal matrix refined by Newton/inverse iteration, Gram matrix + Cholesky at `bits` bits
import numpy as np, math, sys, time, flint
from flint import arb, arb_mat, ctx
from scipy.linalg import eigh_tridiagonal
import hyp
def solveL(G,A,r):
    L=[[None]*r for _ in range(r)]
    for i in range(r):
        for j in range(i+1):
            v=G[i,j]
            for k in range(j):v=v-L[i][k]*L[j][k]
            L[i][j]=(v.sqrt() if i==j else v/L[j][j]).mid()
    I=[[arb(0)]*r for _ in range(r)]          # inverse of L
    for c in range(r):
        I[c][c]=(1/L[c][c]).mid()
        for i in range(c+1,r):
            v=arb(0)
            for k in range(c,i):v=v-L[i][k]*I[k][c]
            I[i][c]=(v/L[i][i]).mid()
    return arb_mat(I)*A
def setup(M,q,D,p,bits=0):
    n=M+1;lq=math.log(q);need=int((.5-1/p)*M*lq/math.log(2)*2+160);ctx.prec=max(bits,need)
    up=np.full(n,q);up[-1]=0;dn=np.ones(n);dn[0]=0;ev,psi=eigh_tridiagonal(up+dn,-np.sqrt(up[:-1]*dn[1:]));low=np.nonzero(ev<D)[0]
    Q=arb(repr(q)) if not float(q).is_integer() else arb(int(q));off2=Q      # product up*down
    dia=[Q]+[Q+1]*(n-2)+[arb(1)];rows=[];sq=Q.sqrt();wt=(Q.log()*(arb(1)/2-1/arb(repr(p)))).exp();pw=[arb(1)]
    for i in range(n-1):pw.append((pw[-1]*wt).mid())
    for k in low:
        x=arb(float(ev[k]))
        def rec(x):      # solution of the recurrence from the left in the variable h (symmetric gauge): dia_i h_i - sq h_{i-1} - sq h_{i+1} = x h_i ; with derivative
            h=[arb(1)];g=[arb(0)];h1=(dia[0]-x)/sq;g1=arb(-1)/sq;h.append(h1.mid());g.append(g1.mid())
            for i in range(1,n-1):
                a=(dia[i]-x)/sq;h.append((a*h[i]-h[i-1]).mid());g.append((a*g[i]-h[i]/sq-g[i-1]).mid())
            F=(dia[n-1]-x)*h[n-1]-sq*h[n-2];G=(dia[n-1]-x)*g[n-1]-h[n-1]-sq*g[n-2];return h,F,G
        for it in range(12):
            h,F,G=rec(x);dx=(F/G).mid();x=(x-dx).mid()
            if abs(float(dx))<2.**(-ctx.prec+30):break
        h,F,G=rec(x);rows.append([(h[i]*pw[i]).mid() for i in range(n)])
    if rows:
        A=arb_mat(rows);Gm=A*A.transpose();r=len(rows);s=[(1/Gm[i,i].sqrt()).mid() for i in range(r)];A=arb_mat([[A[i,j]*s[i] for j in range(n)] for i in range(r)]);Gm=A*A.transpose();X=solveL(Gm,A,r);V=np.array([[float(X[i,j].mid()) for j in range(n)] for i in range(r)])
        err=np.abs(V @ V.T-np.eye(r)).max()
    else:V=np.zeros((0,n));err=0
    return dict(M=M,q=q,D=D,p=p,V=V,ev=ev,L=n-len(low),low=len(low),r=math.exp(-lq/p),W=np.full(M,q),err=err)
if __name__=="__main__":
    p=float(sys.argv[1]);q=float(sys.argv[2]);bot=(math.sqrt(q)-1)**2;kp=q+1-q**(1/p)-q**(1-1/p)
    for M in [int(a) for a in sys.argv[4].split(',')]:
        out=[]
        for Lm in [float(a) for a in sys.argv[3].split(',')]:
            t0=time.time();S=setup(M,q,Lm*bot,p);v,u=hyp.best(S,0.,16);v2,_=hyp.best(S,.75,16);v5,_=hyp.best(S,5.,10);out.append('D/bottom=%g: %.3f / %.3f / %.3f (L=%d, orth err %.0e, %.0fs)'%(Lm,v,v2,v5,S['L'],S['err'],time.time()-t0))
        print('p %g q %g M %d: U for C=0/.75/5:  %s'%(p,q,M,'   '.join(out)),flush=True)
