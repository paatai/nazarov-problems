# Curated by Paata Ivanisvili
# Fine-grid check of a certificate (m=2, n=1, i=1). Usage: cert_check.py file.npz
import numpy as np, sys
import mpmath as mp
mp.mp.dps=60
def bn(alpha,NT):
    """b_n(alpha), n<=NT, by power series arithmetic (60 digits): Theta_A=Sig/(2 q), Theta_C=(2-3y+2q)/(4 q Sig), q=sqrt((5y^2-12y+8)/4), Sig=sqrt(3-2y+2q)"""
    n=NT+1
    def sqrt_series(c):
        s=[mp.sqrt(c[0])]
        for k in range(1,n): s.append((c[k]-mp.fsum(s[i]*s[k-i] for i in range(1,k)))/(2*s[0]))
        return s
    def mul(a,b): return [mp.fsum(a[i]*b[k-i] for i in range(k+1)) for k in range(n)]
    def div(a,b):
        r=[]
        for k in range(n): r.append((a[k]-mp.fsum(r[i]*b[k-i] for i in range(k)))/b[0])
        return r
    P=[mp.mpf(0)]*n; P[0],P[1],P[2]=mp.mpf(2),mp.mpf(-3),mp.mpf(5)/4
    q=sqrt_series(P); T=[2*z for z in q]; T[0]+=3; T[1]-=2; S=sqrt_series(T)
    A=div(S,[2*z for z in q]); U=[2*z for z in q]; U[0]+=2; U[1]-=3; C=div(U,[4*z for z in mul(q,S)])
    al=mp.mpf(alpha); be=2*mp.sqrt(2)-(1+mp.sqrt(2))*al; th=mp.mpf(1); out=[]
    for k in range(n):
        if k: th*=(mp.mpf(k)-mp.mpf(1)/2)/k
        out.append((al*A[k]+be*C[k])/th)
    return out
def W_terms(xi1,xi2,NT):
    """yields g_n for (1-rho xi1-rho^2 xi2)^(-3/2)"""
    g0=np.ones_like(xi1); yield g0
    g1=1.5*xi1; yield g1
    for k in range(2,NT+1):
        g=(xi1*(k+.5)*g1+xi2*(k+1)*g0)/k; g0,g1=g1,g; yield g
def Wfun(y,q,b,C,lam,kappa,r1,jt,N):
    NT=len(b)-1; out=np.zeros_like(y); L2=np.concatenate([[1.],1+4*lam])
    coef=np.zeros((len(L2),NT+1)); coef[0]=b; coef[0,1:N+1]+=C.sum(1); coef[1:,1:N+1]=-C.T
    k=np.arange(N+1,NT+1); 
    for j,l2 in enumerate(L2):
        P0=(1-q)+q*l2; x1=(1-q)*y/P0; x2=q*l2/P0; f=l2*P0**-1.5; gm2=gm1=None; hist=[]
        for n,g in enumerate(W_terms(x1,x2,NT)):
            t=g-(hist[-2] if n>=2 else 0); hist.append(g); hist=hist[-2:]
            c=coef[j,n]
            if c!=0: out+=c*f*t
            if n<=N and j in (0,jt+1): out+=(-1 if j==0 else 1)*kappa*r1**n*f*t     # subtract the first N terms of the closed form
        if j in (0,jt+1):
            F=(1-r1**2)*l2*((1-q)*(1-r1*y)+q*l2*(1-r1**2))**-1.5; out+=(1 if j==0 else -1)*kappa*F
    return out
def Rfun(n,v,b,C,lam,kappa,r1,jt,N):
    def c(k): 
        if k<=0: return np.zeros(len(lam))
        if k<=N: return C[k-1]
        z=np.zeros(len(lam)); z[jt]=kappa*r1**k; return z
    e=np.exp(-lam[None,:]*v[:,None]); return n*(b[n-1]-b[n])+(n*(c(n-1)-c(n))[None,:]*(1-e)+c(n)[None,:]*lam*e*(2-v[:,None]*(1+4*lam))).sum(1)
if __name__=='__main__':
    z=np.load(sys.argv[1]); C=z['C'];lam=z['lam'];al=float(z['al']);kappa=float(z['kappa']);r1=float(z['r1']);jt=int(z['jt']);N=int(z['N'])
    if len(sys.argv)>2: C=np.round(C,int(sys.argv[2]))
    b=np.array([float(t) for t in bn(al,100)]); print('b',np.round(b[:12],5))
    v=np.concatenate([np.linspace(0,60,60001),np.geomspace(60,5000,500)])
    m=[]
    for n in range(1,60):
        R=Rfun(n,v,b,C,lam,kappa,r1,jt,N); i=R.argmin(); m.append((R[i]/r1**n,n,v[i]))
    m.sort(); print('smallest R_n/r1^n:',[(float(np.round(a,5)),n,float(np.round(x,3))) for a,n,x in m[:8]])
    Y,Q=np.meshgrid(np.linspace(-1,1,401),np.linspace(0,1,401)); W=Wfun(Y,Q,b,C,lam,kappa,r1,jt,N); i=np.unravel_index(W.argmin(),W.shape); print('min W',W.min(),'at y,q',Y[i],Q[i],'max',W.max())
