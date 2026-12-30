# Curated by Paata Ivanisvili
"""S5: M_f'(0), M_f''(0) on random chains, and M_f'''(0) when the local energy is constant (weights fitted by nonnegative least squares).
M_f is computed by maximization in 40-digit arithmetic (Newton iteration from the maximizer at sigma=0)."""
import numpy as np, mpmath as mp
from scipy.optimize import nnls
mp.mp.dps=60
rng=np.random.default_rng(1)
def gen(W,pi):
    K=len(pi); N=mp.zeros(K)
    for i in range(K):
        for j in range(K):
            if i!=j: N[i,j]=-W[i][j]/pi[i]; N[i,i]+=W[i][j]/pi[i]
    return N
def expm(N,s):
    K=N.rows; T=mp.eye(K); S=mp.eye(K)
    for k in range(1,60): T=T*N*(-s)/k; S+=T
    return S
def Mval(N,pi,f,a,s,u0):
    K=len(pi); P=expm(N,s)
    # alternate: v = P(f U^a), u solves lam*u = P(f U^(a-1) V) ; Newton on F(u)=grad of log functional with |u|=1
    dot=lambda x,y: mp.fsum(pi[i]*x[i]*y[i] for i in range(K))
    def G(x):
        u=[x[i] for i in range(K)]; U=[mp.fsum(P[i,j]*u[j] for j in range(K)) for i in range(K)]
        g=[f[i]*U[i]**a for i in range(K)]; H=[mp.fsum(P[i,j]*g[j] for j in range(K)) for i in range(K)]; q=dot(H,H)
        PH=[mp.fsum(P[i,j]*H[j] for j in range(K)) for i in range(K)]
        c=[PH[i]*f[i]*U[i]**(a-1) for i in range(K)]; g1=[mp.fsum(P[i,j]*c[j] for j in range(K))/q for i in range(K)]
        nn=dot(u,u); return [g1[i]-u[i]/nn+(nn-1)*u[i] for i in range(K)], mp.log(q)/2-a*mp.log(nn)/2
    x=list(u0)
    for it in range(12):
        F,_=G(x); 
        if max(abs(t) for t in F)<mp.mpf(10)**(-52): break
        J=mp.zeros(K); e=mp.mpf(10)**(-30)
        for j in range(K):
            y=list(x); y[j]+=e; Fy,_=G(y)
            for i in range(K): J[i,j]=(Fy[i]-F[i])/e
        d=mp.lu_solve(J,mp.matrix([-t for t in F])); x=[x[i]+d[i] for i in range(K)]
    return G(x)[1]
def test(W,pi,f,a):
    K=len(pi); p=2/(1-a); r=[abs(t)**(p/2) for t in f]; nn=mp.sqrt(mp.fsum(pi[i]*r[i]**2 for i in range(K))); f=[f[i]/nn**(2/p) for i in range(K)]; r=[t/nn for t in r]; s=[mp.sign(t) for t in f]
    N=gen(W,pi); Nr=[mp.fsum(N[i,j]*r[j] for j in range(K)) for i in range(K)]; Ns=[s[i]*mp.fsum(N[i,j]*s[j]*r[j] for j in range(K)) for i in range(K)]
    E=[(a*Nr[i]+Ns[i])/r[i] for i in range(K)]; m1=mp.fsum(pi[i]*r[i]**2*E[i] for i in range(K)); m2=mp.fsum(pi[i]*r[i]**2*E[i]**2 for i in range(K))
    A=[Nr[i]/r[i] for i in range(K)]
    third=a*mp.fsum(W[i][j]*r[i]*r[j]*(1+a*s[i]*s[j])*(A[i]-A[j])**2 for i in range(K) for j in range(K) if i!=j)
    h=min([mp.mpf(1)/2000]+[mp.mpf(1)/1000*min(1/(abs(A[i])+1),1/(abs(Ns[i]/r[i])+1)) for i in range(K)]); M=[Mval(N,pi,f,a,k*h,r) if k else mp.mpf(0) for k in range(-3,4)]
    d1=(M[4]-M[2])/(2*h)-(M[5]-2*M[4]+2*M[2]-M[1])/(12*h); d2=(-M[5]+16*M[4]-30*M[3]+16*M[2]-M[1])/(12*h*h); d3=(M[0]-8*M[1]+13*M[2]-13*M[4]+8*M[5]-M[6])/(8*h**3)
    return (d1,-m1),(d2,2/(1-a)*(m2-m1**2)),(d3,third),max(E)-min(E)
for it in range(4):
    K=3+it%2; pi=rng.random(K)+.2; pi/=pi.sum(); W=np.zeros((K,K))
    for i in range(K):
        for j in range(i): W[i,j]=W[j,i]=rng.random()
    f=[mp.mpf(float(t)) for t in rng.normal(size=K)]; a=mp.mpf(float(rng.uniform(.1,.9)))
    (x1,y1),(x2,y2),_,_=test([[mp.mpf(float(t)) for t in row] for row in W],[mp.mpf(float(t)) for t in pi],f,a)
    print("random K=%d alpha=%.3f: M' %s vs %s ; M'' %s vs %s"%(K,a,mp.nstr(x1,10),mp.nstr(y1,10),mp.nstr(x2,8),mp.nstr(y2,8)))
cnt=0
while cnt<4:
    K=4; pi=rng.random(K)+.3; pi/=pi.sum(); r=np.exp(0.5*rng.normal(size=K)); r/=np.sqrt((pi*r*r).sum()); s=np.array([1,1,-1,-1.]) if cnt%2 else np.array([1,-1,1,-1.]); a=float(rng.uniform(.1,.9))
    # unknown w_ij>=0: sum_j w_ij[(1+a) r_i-(a+s_i s_j) r_j] = e pi_i r_i^... with e=1 : (alpha N r+N_s r)_i = r_i
    idx=[(i,j) for i in range(K) for j in range(i)]; B=np.zeros((K,len(idx)))
    for c,(i,j) in enumerate(idx):
        B[i,c]=((1+a)*r[i]-(a+s[i]*s[j])*r[j])/pi[i]; B[j,c]=((1+a)*r[j]-(a+s[i]*s[j])*r[i])/pi[j]
    w,res=nnls(B,r)
    if res>1e-12: continue
    cnt+=1; act=[c for c in range(len(idx)) if w[c]>1e-12]
    # refine in high precision on the active set (square or least squares)
    Bm=mp.matrix(K,len(act)); 
    for q,c in enumerate(act):
        i,j=idx[c]; Bm[i,q]=((1+mp.mpf(a))*mp.mpf(float(r[i]))-(mp.mpf(a)+s[i]*s[j])*mp.mpf(float(r[j])))/mp.mpf(float(pi[i])); Bm[j,q]=((1+mp.mpf(a))*mp.mpf(float(r[j]))-(mp.mpf(a)+s[i]*s[j])*mp.mpf(float(r[i])))/mp.mpf(float(pi[j]))
    if len(act)!=K: cnt-=1; continue
    ww=mp.lu_solve(Bm,mp.matrix([mp.mpf(float(t)) for t in r])); W=[[mp.mpf(0)]*K for _ in range(K)]
    for q,c in enumerate(act): i,j=idx[c]; W[i][j]=W[j][i]=ww[q]
    f=[mp.mpf(float(s[i]))*mp.mpf(float(r[i]))**(1-mp.mpf(a)) for i in range(K)]
    (x1,y1),(x2,y2),(x3,y3),sp=test(W,[mp.mpf(float(t)) for t in pi],f,mp.mpf(a))
    print("constant energy alpha=%.3f (spread %s): M' %s vs %s ; M'' %s ; M''' %s vs %s"%(a,mp.nstr(sp,2),mp.nstr(x1,8),mp.nstr(y1,8),mp.nstr(x2,3),mp.nstr(x3,8),mp.nstr(y3,8)))
