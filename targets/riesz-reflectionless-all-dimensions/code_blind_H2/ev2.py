# Curated by Paata Ivanisvili
# Double precision evaluator for text H2 (exploration, not rigorous): S_j, limits, matrices (3.2).
import numpy as np
EX='/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/blind_inputs/n047_H2_data/'
class Cert:
    def __init__(self,name,K=99):
        L=[[float(v) for v in l.split()] for l in open(EX+name+'.txt') if not l.startswith('#')]
        (self.sm,self.hw),(self.g1,self.g2,self.k1,self.k2),(self.T0,self.wT,self.h0,self.r,self.wa)=L[:3]; nk=int(L[3][0]); self.kc=np.array(L[4:4+nk]); P=np.array(L[5+nk:]); assert len(P)==int(L[4+nk][0])
        self.c,self.dx,self.b,self.w=P.T; self.K=K
    def setup(self,s):
        self.s=s; self.p=(s+1)/2; self.q=(3-s)/2; self.n0=s-1; self.e=(3*s-4)/2; self.Q=2-s; self.dl=1-s
        z=self.c+self.dx; R2=z*z+self.b; w=self.w.copy(); m=self.c==0; w[m&(R2<1)]*=R2[m&(R2<1)]**(-(s-self.sm)/4); w[m&(R2>1)]*=R2[m&(R2>1)]**(-(s-self.sm)/2)
        hk=self.h0*self.r**np.arange(self.K); self.z=np.concatenate([z,0*hk]); self.zx=np.concatenate([np.where(self.c==1,self.dx,z-1),0*hk-1]); self.b2=np.concatenate([self.b,hk**2]); self.W=np.concatenate([w,self.wa*hk**(2-s/2)])
        self.T=self.zx**2+self.b2; self.R2=self.z**2+self.b2; self.kz=self.k(self.z,self.b2)
    def k(self,y1,r2): return sum(C*((y1-a)**2+r2+t)**(-self.Q) for C,a,t in self.kc)
    def S3K(self,X):
        v=X/self.T0;q=self.q;L=np.log1p(v); t1=np.where(v<1,v*np.exp(-q*L)-v**(1-q),v**(1-q)*np.expm1(-q*np.log1p(1/v))); return -(t1-v**(q-1)*np.expm1(-q*L))/(2*q*X)
    def S3B(self,X,ky,Y2): J=((X+self.T0)**(1-self.Q)-X**(1-self.Q))/(1-self.Q); return 0.5*(ky+self.k(1.0,self.T0/2))*Y2**(self.dl/2)*J
    def S(self,x1,rho):
        p,q,n0,Q,dl=self.p,self.q,self.n0,self.Q,self.dl; x1=np.atleast_1d(x1).astype(float); rho=np.atleast_1d(rho).astype(float); y1=1+x1; X=x1**2+rho**2; Y2=y1**2+rho**2; fy=X**-p; ky=self.k(y1,rho**2)
        D2=(x1[:,None]-self.zx)**2+rho[:,None]**2+self.b2; T=self.T[None]; fz=T**-p; Dq=D2**-q; XT=(x1[:,None]-self.zx)*(x1[:,None]+self.zx)+rho[:,None]**2-self.b2
        A=0.25*(fy[:,None]-fz)*XT*Dq/D2+p/(4*q)*(fy[:,None]+fz)*Dq-n0/(4*q)*(fy[:,None]*T**-q+fz*X[:,None]**-q)+0.5*(ky[:,None]+self.kz)*(Y2[:,None]*self.R2)**(dl/2)*D2**-Q
        As=A @ self.W+self.wT*(self.S3K(X)+self.S3B(X,ky,Y2)); G0=n0*np.expm1(self.e*0.5*np.log(Y2))*fy
        ks=Y2**(-self.s/4)*sum(C*(1-2*a*y1+(a*a+t)*Y2)**-Q for C,a,t in self.kc)
        return 2*As-self.g1*G0-self.g2*ks-self.k1*X**-q/(2*q)-self.k2*Y2**(dl/2)*X**-Q
    def limits(self):
        q=self.q; Lx=-(self.n0/(2*q))*np.sum(self.W*self.T**-self.p)+self.wT*self.T0**(q-1)/q-self.k1/(2*q); k1=self.k(1.0,self.T0/2)
        Li=np.sum(self.W*self.kz*self.R2**(self.dl/2))+self.wT*self.T0*k1-self.k1/(2*q)-self.k2
        L0=np.sum(self.W*(self.k(0,0)+self.kz)*self.R2**(self.dl/2-self.Q))+self.wT*self.T0*(k1+self.k(0,0))-self.k2; return Lx,L0,Li
def cross(A,B):
    p,q,n0,Q,dl=A.p,A.q,A.n0,A.Q,A.dl; z,b,T,R2,kz=A.zx,A.b2,A.T,A.R2,A.kz; d=z[:,None]-z[None]; D2=d**2+b[:,None]+b[None]; f=T**-p; Dq=D2**-q; XT=d*(z[:,None]+z[None])+b[:,None]-b[None]
    K=0.25*(f[:,None]-f[None])*XT*Dq/D2+p/(4*q)*(f[:,None]+f[None])*Dq-n0/(4*q)*(f[:,None]*(T**-q)[None]+f[None]*(T**-q)[:,None])+0.5*(kz[:,None]+kz[None])*(R2[:,None]*R2[None])**(dl/2)*D2**-Q
    E=A.W @ K @ B.W; c=A.S3K(T)+A.S3B(T,kz,R2); E+=B.wT*np.sum(A.W*c)+A.wT*np.sum(B.W*c); return E+A.wT*B.wT*(3-2**(2-q))/(2*q*(1-q))
if __name__=="__main__":
    for g in ('B2','B3'):
        F=[Cert(g+x) for x in ('_0','_a','_b','_i')]
        for s in np.linspace(F[0].sm-F[0].hw,F[0].sm+F[0].hw,3):
            [C.setup(s) for C in F]; print(g,'s=%.4f'%s,'limits (x,0,oo):',['%.4f %.4f %.4f'%C.limits() for C in F]); dot=lambda A,B:0.5*(A.k1*B.g1+A.k2*B.g2+B.k1*A.g1+B.k2*A.g2)
            E={(i,j):cross(F[i],F[j]) for i,j in [(0,0),(1,1),(2,2),(3,3),(0,1),(1,2),(2,3)]}; M={k:dot(F[k[0]],F[k[1]])-E[k] for k in E}
            for i in range(3): a,c,b=M[(i,i)],M[(i+1,i+1)],M[(i,i+1)]; print('    (%d,%d): M11 %.6f M22 %.6f M12 %.6f  -sqrt %.6f  %s'%(i,i+1,a,c,b,-np.sqrt(max(a*c,0)),'OK' if a>0 and c>0 and b>-np.sqrt(a*c) else 'FAIL'))
