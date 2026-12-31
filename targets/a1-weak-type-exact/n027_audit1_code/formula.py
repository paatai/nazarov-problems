# Curated by Paata Ivanisvili
# Hostile audit 1 of N027 (constructor A), own implementation of the formulas of Theorem 3.
# r is computed interval by interval (Chebyshev nodes on J_k=[m_k,m_{k+1}], m_k=Q(1-kappa^k)),
# h by one-dimensional integrals (Fubini), U* by a minimum over t (dense search + refinement, no convexity used).
import numpy as np
GL_x, GL_w = np.polynomial.legendre.leggauss(40)
class Sol:
    def __init__(self, Q, n=24, tol=1e-13):
        self.Q=Q; self.k=1-1/Q; kap=self.k
        K=int(np.ceil(np.log(tol)/np.log(kap)))+2
        self.K=K
        self.m=[Q*(1-kap**j) for j in range(K+2)]
        th=(2*np.arange(n)+1)*np.pi/(2*n); self.cx=np.cos(th)[::-1]        # Chebyshev nodes in (-1,1)
        self.bw=((-1.0)**np.arange(n))*np.sin(th)                          # barycentric weights (order reversed is the same up to sign)
        self.bw=self.bw[::-1]
        self.vals=[np.zeros(n)]
        self.glm=[]; self.glr=[]; self.glW=[]
        self._addgl(0)
        for k in range(K):                                                # r on J_{k+1} from r on J_0..J_k
            lo,hi=self.m[k],self.m[k+1]
            mm=lo+(hi-lo)*(self.cx+1)/2
            out=np.empty(n)
            for i,x in enumerate(mm): out[i]=self.solve_b(x,k)
            self.vals.append(out); self._addgl(k+1)
        self.nint=K+1
        self.cstar=self.r(np.array([self.m[K+1]*(1-1e-16)]))[0]
    def _addgl(self,k):
        lo,hi=self.m[k],self.m[k+1]
        x=lo+(hi-lo)*(GL_x+1)/2
        self.glm.append(x); self.glW.append(GL_w*(hi-lo)/2); self.glr.append(self.rk(x,k))
    def rk(self,x,k):
        if k==0: return np.zeros_like(x)
        lo,hi=self.m[k],self.m[k+1]
        t=2*(x-lo)/(hi-lo)-1
        d=t[:,None]-self.cx[None,:]
        ex=np.abs(d)<1e-15; d[ex]=1.0
        w=self.bw[None,:]/d
        v=(w*self.vals[k][None,:]).sum(1)/w.sum(1)
        for i,j in zip(*np.where(ex)): v[i]=self.vals[k][j]
        return v
    def idx(self,x):
        # interval number of m=x
        u=1-np.asarray(x)/self.Q
        j=np.floor(np.log(np.maximum(u,1e-300))/np.log(self.k)+1e-13).astype(int)
        return np.clip(j,0,len(self.vals)-1)
    def r(self,x):
        x=np.atleast_1d(np.asarray(x,float)); out=np.zeros_like(x); j=self.idx(x)
        for k in np.unique(j):
            s=j==k; out[s]=self.rk(x[s],k)
        return out
    def partial(self,m,k):
        lo=self.m[k]; x=lo+(m-lo)*(GL_x+1)/2
        return x,GL_w*(m-lo)/2,self.rk(x,k)
    def solve_b(self,m,k):
        R=np.concatenate(self.glr[:k]+[self.partial(m,k)[2]]); W=np.concatenate(self.glW[:k]+[self.partial(m,k)[1]])
        rm=self.rk(np.array([m]),k)[0]
        # increasing concave-free Newton on phi(b)=1/F(b)-2, F=sum W/(b-R): 1/F is increasing
        lo=rm; hi=rm+2*m+1e-300
        b=hi
        for _ in range(200):
            F=(W/(b-R)).sum(); 
            if F>0.5: lo=b
            else: hi=b
            dF=-(W/(b-R)**2).sum()
            bn=b-(1/F-2)/(-dF/F**2)
            if not(lo<bn<hi): bn=(lo+hi)/2
            if abs(bn-b)<1e-15*max(1,b): b=bn; break
            b=bn
        return b
    def integ(self,f,x0,x1):
        # integral of f(m',r(m')) over [x0,x1]
        if x1<=x0: return 0.0
        k0=int(self.idx(x0)); k1=int(self.idx(x1)); s=0.0
        for k in range(k0,k1+1):
            lo=max(x0,self.m[k]); hi=min(x1,self.m[k+1])
            if hi<=lo: continue
            if lo==self.m[k] and hi==self.m[k+1]: x,W,R=self.glm[k],self.glW[k],self.glr[k]
            else:
                x=lo+(hi-lo)*(GL_x+1)/2; W=GL_w*(hi-lo)/2; R=self.rk(x,k)
            s+=(W*f(x,R)).sum()
        return s
    def A(self,a):
        # inverse of r on [1,Q)
        if a<=0: return 1.0
        if a>=self.cstar: return self.Q
        lo,hi=1.0,self.Q
        # bisection in log(1-m/Q)
        ul,uh=np.log(1-1/self.Q),np.log(1e-15)
        for _ in range(100):
            um=(ul+uh)/2; mm=self.Q*(1-np.exp(um))
            if self.r(mm)[0]<a: ul=um
            else: uh=um
        return self.Q*(1-np.exp((ul+uh)/2))
    def M(self,b): return self.Q if b>=self.cstar else (self.A(b)-1)/self.k
    def ell(self,x): return self.r(1+self.k*x)-self.r(x)
    def S(self,a,b,nA=None):
        n=self.A(a) if nA is None else nA; Mb=self.M(b)
        if n<=Mb: return 1-self.integ(lambda x,R:1/(b-R),0,n)
        return 0.5-self.integ(lambda x,R:(b-R)/self.ell(x)**2,Mb,n)
    def h(self,a,b,nA=None):
        if a>b: a,b=b,a
        n=self.A(a) if nA is None else nA; Mb=self.M(b)
        if n<=Mb: return b-n-(b-a)*self.S(a,b,n)
        rb=self.r(Mb)[0]
        return b-Mb-(b-rb)/2+(a-rb)/2-self.integ(lambda x,R:(b-R)*(a-R)/self.ell(x)**2,Mb,n)
    def H(self,t,a,b):
        if a>b: a,b=b,a
        if t>=self.Q*(1-1e-15): al=self.cstar; n=self.Q
        else: n=1+self.k*t; al=self.r(n)[0]
        if a<=al: return self.h(a,b)
        return self.h(al,b,n)+(a-al)*self.S(al,b,n)
    def U(self,a,b,s,N=60):
        if min(a,b)<=0: return s-abs(b-a)/2
        g=lambda t:t*(1-s/self.Q)+self.H(t,a,b)
        # t>=tau(min) gives h; dense search, then golden section around the best point
        tm=self.M(min(a,b)); ts=np.concatenate([np.linspace(0,tm,N),tm*(1-np.exp(np.linspace(-1,-20,N)))])
        ts=np.unique(ts); v=np.array([g(t) for t in ts]); i=int(v.argmin())
        lo=ts[max(i-1,0)]; hi=ts[min(i+1,len(ts)-1)]
        gr=(np.sqrt(5)-1)/2
        for _ in range(60):
            c=hi-gr*(hi-lo); d=lo+gr*(hi-lo)
            if g(c)<g(d): hi=d
            else: lo=c
        return s-(a+b)/2+min(v.min(),g((lo+hi)/2))
if __name__=="__main__":
    for Q in (1.01,1.1,1.25,1.5,2,3,4,5,8,16,32):
        S=Sol(Q); print(Q,S.K,"c*=%.10f"%S.cstar, "c*/(2Q)-log Q = %.6f"%(S.cstar/(2*Q)-np.log(Q)), "r(m_2)=%.12f"%S.r(S.m[2])[0], flush=True)
