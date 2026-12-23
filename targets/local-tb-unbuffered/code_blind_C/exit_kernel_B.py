# Discretized check of the exit kernel (K3') for Claim B (different coefficients (g,a) and (h,a') on the two sides, extra ball C),
# of the horizontal transport (K5) and of the total cancellation on the balls C_1,...,C_m.  1-D grid: each ball is an interval of length 1.
import numpy as np
rng=np.random.default_rng(2); n=200; h_=1/n
class Grid:
    def __init__(s,k): s.k=k; s.x=(np.arange(k*n)+.5)*h_
    def ind(s,b,j): a=b+(j-.5)/4*.9+.02; return ((s.x>a)&(s.x<a+.15)).astype(float)
    def bump(s,b,j): a=b+(j-.5)/4*.9+.02; t=(s.x-(a+.075))/.075; return np.where(abs(t)<1,(1-t*t)**2,0.)
    def u(s,b): return s.ind(b,1)-s.ind(b,2)
I=lambda f:f.sum()*h_
Phi=1.; worst=0
def lemma2(f,F,beta,BETA,psi,PSI):
    m=len(f); G=np.array([[I(beta[i]*F[j]) for j in range(m)] for i in range(m)]); G2=np.array([[I(f[i]*BETA[j]) for j in range(m)] for i in range(m)])
    K=sum(np.outer(beta[i],psi[i]) for i in range(m))+sum(np.outer(PSI[j],BETA[j]) for j in range(m))-sum(G[i,j]*np.outer(PSI[j],psi[i]) for i in range(m) for j in range(m))
    return K,abs(G-G2).max()/(1+abs(G).max())
for trial in range(100):
    m=int(rng.integers(2,5)); X=Grid(3*m)          # balls 3i: B, 3i+1: B', 3i+2: C_i  (event i = exit of Q for P_i)
    E,Ep=np.exp(rng.uniform(0,3,2)); Eh,Ehp=100*E,100*Ep
    g,a,hh,ap=rng.normal(size=(4,m))*np.exp(rng.uniform(-3,3,(4,m)))
    # mean of the flux defects must vanish: adjust the last alpha'
    D=hh*a-g*ap; ap[-1]+=D.sum()/g[-1]; D=hh*a-g*ap; assert abs(D.sum())<1e-9
    e1=lambda b,A:A*(X.ind(b,1)-X.ind(b,2)); e2=lambda b,A:A*(X.ind(b,3)-X.ind(b,4)); v=lambda b,A:Phi*X.bump(b,1)/(A*I(X.bump(b,1)))
    b1=np.zeros_like(X.x); b2=np.zeros_like(X.x); T=np.zeros((len(X.x),len(X.x))); lam=lambda b,F:F*X.bump(b,1)/(Eh*I(X.bump(b,1)))
    errs=[]
    for i in range(m):
        B,B1,C=3*i,3*i+1,3*i+2
        f1=e1(B,E)+e1(B1,E); f2=e2(B,E)+e2(B1,E); f3=g[i]*e1(B,E)+a[i]*e2(B,E)+Eh*X.u(C)
        F1=e1(B,Ep)+e1(B1,Ep); F2=e2(B,Ep)+e2(B1,Ep); F3=hh[i]*e1(B,Ep)+ap[i]*e2(B,Ep)+Ehp*X.u(C)
        q3=lambda b,A:Phi*X.bump(b,3)/(A*I(X.bump(b,3)))
        beta=[0*X.x,-v(B,Ep)+v(B1,Ep),-a[i]*v(B,Ep)+a[i]*v(B1,Ep)-g[i]*q3(B1,Ep)]
        BETA=[0*X.x,-v(B,E)+v(B1,E),-ap[i]*v(B,E)+ap[i]*v(B1,E)-hh[i]*q3(B1,E)+lam(C,-D[i]*Phi)]
        p1=lambda b,A:X.bump(b,1)/(A*I(X.bump(b,1))); p2=lambda b,A:X.bump(b,3)/(A*I(X.bump(b,3)))
        psi=[p1(B1,E),p2(B1,E),p1(C,Eh)]; PSI=[p1(B1,Ep),p2(B1,Ep),p1(C,Ehp)]
        K,err=lemma2([f1,f2,f3],[F1,F2,F3],beta,BETA,psi,PSI); errs.append(err); T+=K
        b1+=f3; b2+=F3            # b_Q is cut: nothing on B'
        c=rng.normal(size=2); full=c[0]*f1+c[1]*f2; errs.append(abs(K@full*h_-c[1]*beta[1]).max()/(1+abs(c[1]*beta[1]).max()))
    F=0
    for i in range(m-1):          # horizontal kernels between C_i and C_{i+1}; flux F_i=-sum_{j<=i} D_j Phi
        F-=D[i]*Phi; C,C1=3*i+2,3*i+5
        T+=np.outer(X.bump(C,1)/(Ehp*I(X.bump(C,1))),-lam(C,F)+lam(C1,F))
    out=T@b1*h_; out2=T.T@b2*h_
    for i in range(m):
        B,C=3*i,3*i+2; sB=(X.x>B)&(X.x<B+1); sC=(X.x>C)&(X.x<C+1)
        errs+= [abs(out[sB]+a[i]*v(B,Ep)[sB]).max()/(1+abs(a[i]*v(B,Ep)).max()), abs(out2[sB]+ap[i]*v(B,E)[sB]).max()/(1+abs(ap[i]*v(B,E)).max()), abs(out[sC]).max(), abs(out2[sC]).max()]
    worst=max(worst,max(errs))
print('claim B exit + horizontal transport, 100 random configurations (2-4 exits): largest error %.1e'%worst)
