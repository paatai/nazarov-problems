# Curated by Paata Ivanisvili
# Verification of the certificate cert_i1.json (Lemma 14 of constructor_B.md: m = 2, n = 1, index i = 1).
# p_0 = 1, p_n(v) = b_n + sum_j c_nj (1-exp(-lam_j v)), c_nj = r^n gamma_nj (n <= N), c_nj = kappa r^n delta_{j,jt} (n > N), r = 9/10.
# Proves, up to double precision rounding (margins are > 1e-5, rounding errors < 1e-10):
#  (C1) R_n(v) = 4v p_n''+(2-v)p_n'+n(p_{n-1}-p_n) >= 0 for 1 <= n <= N+1, v >= 0      (cells with explicit Lipschitz bounds)
#  (C2) W(y,q) >= c for all (y,q) in [-1,1]x[0,1]                                        (cells, first derivatives at centres, majorants for second ones)
#  (C3) n|b_{n-1}-b_n| <= r^n/2 for N+2 <= n <= NT; for n > NT see the text.
import numpy as np, json, sys, time
from fractions import Fraction
import mpmath as mp
from cert_check import bn
z=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'cert_i1.json'))
lam=np.array(z['lam']); N=z['N']; r=z['r1']; kap=z['kappa']; jt=z['jt']; J=len(lam); NT=200; NE=100
G=np.array([[float(t) for t in row] for row in z['gamma']]); al=Fraction(z['alpha'])
bmp=bn(mp.mpf(al.numerator)/al.denominator,NT); b=np.array([float(t) for t in bmp])
C=np.zeros((N+2,J)); C[1:N+1]=G*(r**np.arange(1,N+1))[:,None]; C[N+1,jt]=kap*r**(N+1)
ok=True
# (C3)
worst=max(n*abs(b[n-1]-b[n])/r**n for n in range(N+2,NT+1)); print('(C3) max n|b_{n-1}-b_n|/r^n, %d<=n<=%d: %.5f (must be <= 0.5)'%(N+2,NT,worst)); ok&=worst<=.5
# (C1): R_n = A0 + sum_j e^{-lam v}(A_j+B_j v)
mn=1e9
for n in range(1,N+2):
    D=n*(C[n-1]-C[n]); A0=n*(b[n-1]-b[n])+D.sum(); A=-D+2*lam*C[n]; B=-lam*(1+4*lam)*C[n]
    v=0.; low=1e9
    # geometric-type cells
    edges=np.concatenate([np.linspace(0,1.5,150001),np.linspace(1.5,12,42001)[1:],np.linspace(12,120,21601)[1:]]); v0=edges[:-1]; v1=edges[1:]; vm=(v0+v1)/2; h=(v1-v0)/2
    E=np.exp(-np.outer(vm,lam)); R=A0+(E*(A+B*vm[:,None])).sum(1); E0=np.exp(-np.outer(v0,lam)); Lip=(E0*(lam*abs(A)+lam*abs(B)*v1[:,None]+abs(B))).sum(1)
    lo=(R-Lip*h).min()/r**n; tail=(A0-(np.exp(-lam*120)*(abs(A)+abs(B)*240)).sum())/r**n      # v>=120: e^{-lam v}(|A|+|B|v) decreases there
    mn=min(mn,lo,tail); ok&=(lo>0 and tail>0)
print('(C1) lower bound of R_n/r^n for 1<=n<=%d: %.6f'%(N+1,mn))
# (C2)
L2=np.concatenate([[1.],1+4*lam]); co=np.zeros((J+1,NT+1)); co[0]=b; co[0,1:N+1]+=C[1:N+1].sum(1); co[1:,1:N+1]=-C[1:N+1].T
ks=np.arange(N+1); co[0,:N+1]-=kap*r**ks; co[jt+1,:N+1]+=kap*r**ks          # closed form of the geometric part
def poch(s,n):   # (s)_k/k!, k=0..n
    out=np.ones(n+1)
    for k in range(1,n+1): out[k]=out[k-1]*(s+k-1)/k
    return out
P32,P52,P72=poch(1.5,NT),poch(2.5,NT),poch(3.5,NT)
def coeffs(x1,x2,s):   # (1-rho x1-rho^2 x2)^(-s), generator
    g0=np.ones_like(x1); yield g0
    g1=s*x1; yield g1
    for k in range(2,NT+1):
        g=(x1*(k-1+s)*g1+x2*(k-2+2*s)*g0)/k; g0,g1=g1,g; yield g
def evalW(y,q):
    W=np.zeros_like(y);Wy=W.copy();Wq=W.copy()
    for j,l2 in enumerate(L2):
        nm=NE if j==0 else N
        P0=(1-q)+q*l2; x1=(1-q)*y/P0; x2=q*l2/P0
        g=[]; f=[]
        for s,arr,sc in ((1.5,g,P0**-1.5),(2.5,f,P0**-2.5)):
            for n,t in enumerate(coeffs(x1,x2,s)):
                if n>nm: break
                arr.append(t*sc)
        for n in range(nm+1):
            c=co[j,n]*l2
            if c==0: continue
            W+=c*(g[n]-(g[n-2] if n>=2 else 0))
            F=lambda k:f[k] if k>=0 else 0.
            Wy+=c*1.5*(1-q)*(F(n-1)-F(n-3))                                         # d/dy of D^{-3/2} = 1.5 rho(1-q) D^{-5/2}
            # d/dq: -1.5 D^{-5/2}(l2(1-rho^2)-(1-rho y)) times (1-rho^2)
            a0,a1,a2=l2-1,y,-l2; h=lambda k:a0*F(k)+a1*F(k-1)+a2*F(k-2); Wq+=c*(-1.5)*(h(n)-h(n-2))
        if j in (0,jt+1):
            sg=kap*(1 if j==0 else -1)*(1-r*r)*l2; D=(1-q)*(1-r*y)+q*l2*(1-r*r); dq=l2*(1-r*r)-(1-r*y)
            W+=sg*D**-1.5; Wy+=sg*1.5*r*(1-q)*D**-2.5; Wq+=-sg*1.5*D**-2.5*dq
    return W,Wy,Wq
nn=np.arange(NT+1)
def second(q0):   # majorants of |W_yy|,|W_yq|,|W_qq| for q>=q0, |y|<=1
    Myy=Myq=Mqq=0.
    for j,l2 in enumerate(L2):
        P0=1-q0+q0*l2; a7=P72*P0**-3.5; a5=P52*P0**-2.5; c=abs(co[j])*l2; X=l2-1+1+l2   # coefficientwise |l2(1-rho^2)-(1-rho y)| has l1 norm <= X
        S7=2*(c*a7).sum(); S5=2*(c*a5).sum(); Myy+=3.75*(1-q0)**2*S7; Myq+=3.75*(1-q0)*X*S7+1.5*S5; Mqq+=3.75*X*X*S7
        if j in (0,jt+1):
            D=(1-q0)*(1-r)+q0*l2*(1-r*r); D=min(D,l2*(1-r*r)); sg=kap*(1-r*r)*l2; Xr=max(abs(l2*(1-r*r)-(1-r)),abs(l2*(1-r*r)-(1+r)))
            Myy+=sg*3.75*r*r*D**-3.5; Myq+=sg*(3.75*r*Xr*D**-3.5+1.5*r*D**-2.5); Mqq+=sg*3.75*Xr*Xr*D**-3.5
    return Myy,Myq,Mqq
t0=time.time(); q0=0.; low=1e9; cells=0; tol=float(sys.argv[2]) if len(sys.argv)>2 else .0025; loc=None
while q0<1:
    Myy,Myq,Mqq=second(q0); hq=min(np.sqrt(tol/Mqq),(1-q0)/2,.01); hy=min(np.sqrt(tol/Myy),.02,tol/(Myq*hq)/2); m=int(np.ceil(1/hy)); hy=1./m; y=-1+hy*(2*np.arange(m)+1); q=np.full(m,q0+hq)
    W,Wy,Wq=evalW(y,q); lo=W-abs(Wy)*hy-abs(Wq)*hq-.5*(Myy*hy*hy+2*Myq*hy*hq+Mqq*hq*hq); i=lo.argmin(); cells+=m
    if lo[i]<low: low=lo[i]; loc=(y[i],q0+hq,W[i])
    q0+=2*hq; lev=globals().get('lev',0)+1
    if lev%500==0: print('   level',lev,'q',round(q0,6),'lower bound so far',round(low,5),flush=True)
    if 1-q0<1e-12: break
trunc=sum(abs(b[n])*2*P32[n] for n in range(NE+1,NT+1))+sum(110*np.sqrt(n)*1.2**-n*2*P32[NT]*(n+1.)/NT for n in range(NT+1,NT+600))
print('(C2) lower bound of W: %.6f (cell centre %s), cells %d, truncation n>%d: %.1e, time %.0f s'%(low-trunc,loc,cells,NE,trunc,time.time()-t0)); ok&=low-trunc>0
print('certificate','VERIFIED' if ok else 'NOT verified')
