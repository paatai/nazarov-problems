# Curated by Paata Ivanisvili
# Double precision evaluator of S(y), of the limits and of A[sigma] for the certificates (exploration, not rigorous).
import numpy as np
EX='/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/blind_inputs/n047_H_data/'
class Cert:
    def __init__(self, name):
        L=[l.split() for l in open(EX+'cert_%s.txt'%name) if not l.startswith('#')]
        self.sm,self.hw=map(float,L[0]); self.T0,self.kap,self.wT,self.h0,self.r,self.wa=map(float,L[1])
        nH=int(L[2][0]); self.Hc=np.array([[float(v) for v in l] for l in L[3:3+nH]])
        n=int(L[3+nH][0]); P=np.array([[float(v) for v in l] for l in L[4+nH:4+nH+n]])
        assert len(P)==n and len(L)==4+nH+n
        self.c,self.dx,self.b,self.w=P.T
    def setup(self,s,K=80):
        self.s=s; self.p=(s+1)/2; self.q=(3-s)/2; self.n0=s-1; self.e=(3*s-4)/2
        z=self.c+self.dx; R2=z*z+self.b
        w=self.w.copy(); m=self.c==0
        fac=np.ones_like(w); ins=m&(R2<1); out=m&(R2>1)
        fac[ins]=R2[ins]**(-3*(s-self.sm)/4); fac[out]=R2[out]**(-(s-self.sm)/2)
        w=w*fac
        hk=self.h0*self.r**np.arange(K); wk=self.wa*hk**(3-1.5*s)
        self.z=np.concatenate([z,0*hk]); self.zx=np.concatenate([np.where(self.c==1,self.dx,z-1),0*hk-1]); self.b2=np.concatenate([self.b,hk**2]); self.W=np.concatenate([w,wk])
        self.T=self.zx**2+self.b2
        self.Hz=self.H(self.z,self.b2)
        self.n1=len(z)
    def H(self,y1,r2):
        C,a,t=self.Hc.T
        return sum(C[i]*((y1-a[i])**2+r2+t[i])**(-self.q) for i in range(len(C)))
    def S3K(self,X):   # int_0^T0 a_0(X,tau) dtau
        v=X/self.T0; q=self.q
        # 2B0 = v(1+v)^-q - v^{1-q} - v^{q-1}((1+v)^-q-1)
        L=np.log1p(v); 
        t1=np.where(v<1, v*np.exp(-q*L)-v**(1-q), v**(1-q)*np.expm1(-q*np.log1p(1/v)))
        t2=-v**(q-1)*np.expm1(-q*L)
        return -(t1+t2)/(2*q*X)
    def S(self,x1,rho):   # y = (1+x1, rho); returns S
        p,q,n0=self.p,self.q,self.n0
        x1=np.atleast_1d(x1).astype(float); rho=np.atleast_1d(rho).astype(float)
        y1=1+x1; X=x1**2+rho**2; Y2=y1**2+rho**2
        fy=X**-p; Hy=self.H(y1,rho**2)
        d1=x1[:,None]-self.zx[None]; D2=d1**2+rho[:,None]**2+self.b2[None]
        T=self.T[None]; fz=T**-p; Dq=D2**-q
        XT=(x1[:,None]-self.zx)*(x1[:,None]+self.zx)+rho[:,None]**2-self.b2
        K0=0.25*(fy[:,None]-fz)*XT*Dq/D2+p/(4*q)*(fy[:,None]+fz)*Dq-n0/(4*q)*(fy[:,None]*T**-q+fz*(X[:,None])**-q)
        A=K0+(Hy[:,None]+self.Hz[None])*Dq/(4*q)
        As=A @ self.W
        X_=X
        s3=self.S3K(X_)+ (Hy+self.H(1.0,self.T0/2))*((X_+self.T0)**(1-q)-X_**(1-q))/(1-q)/(4*q)
        As=As+self.wT*s3
        # g
        C,a,t=self.Hc.T
        sm=sum(C[i]*(1-2*a[i]*y1+(a[i]**2+t[i])*Y2)**-q for i in range(len(C)))
        g=n0*np.expm1(self.e*0.5*np.log(Y2))*fy+Y2**(-self.s/4)*sm
        return 2*As-g-self.kap*X**-q/(2*q)
    def limits(self):
        p,q,n0=self.p,self.q,self.n0
        Lx=2*(-(n0/(4*q))*np.sum(self.W*self.T**-p)+self.wT*self.T0**(q-1)/(2*q))-self.kap/(2*q)
        IH=np.sum(self.W*self.Hz)+self.wT*self.T0*self.H(1.0,self.T0/2)
        return Lx,(IH-self.kap)/(2*q)
    def energy(self):
        p,q,n0=self.p,self.q,self.n0
        z,b,T,W,H=self.zx,self.b2,self.T,self.W,self.Hz
        D2=(z[:,None]-z[None])**2+b[:,None]+b[None]; f=T**-p; Dq=D2**-q
        XT=T[:,None]-T[None]
        K0=0.25*(f[:,None]-f[None])*XT*Dq/D2+p/(4*q)*(f[:,None]+f[None])*Dq-n0/(4*q)*(f[:,None]*(T**-q)[None]+f[None]*(T**-q)[:,None])
        A=K0+(H[:,None]+H[None])*Dq/(4*q)
        E=W @ A @ W
        Hx=self.H(1.0,self.T0/2)
        c=self.S3K(T)+(H+Hx)*((T+self.T0)**(1-q)-T**(1-q))/(1-q)/(4*q)
        E+=2*self.wT*np.sum(W*c)
        I=(3-2**(2-q))/(2*q*(1-q))
        # H part S3-S3: (1/4q) 2 Hx int int (t+t')^-q
        J=self.T0**(2-q)*(2**(2-q)-2)/((1-q)*(2-q))
        E+=self.wT**2*(I+2*Hx*J/(4*q))
        return E
if __name__=="__main__":
    for n in 'abcd':
        C=Cert(n); print(n,'sm',C.sm,'hw',C.hw,'T0',C.T0,'kap',C.kap,'wT',C.wT,'H',C.Hc.tolist(),'pairs',len(C.w))
        for s in np.linspace(max(4/3,C.sm-C.hw),C.sm+C.hw,5):
            C.setup(s); Lx,Li=C.limits(); E=C.energy()
            print('  s=%.5f  kap-A=%.6f  Lx=%.6f  Linf=%.6f'%(s,C.kap-E,Lx,Li))
