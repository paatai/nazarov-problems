# Curated by Paata Ivanisvili
# Martin function u_E of a finite union E: u_E' = +-P/sqrt|prod (x-a_j)(x-b_j)|, P monic of degree N,
# with the N conditions that the integral of u_E' over every component is 0.
import numpy as np
class Martin:
    def __init__(self,comps,n=200):
        self.c=sorted([tuple(map(float,q)) for q in comps]); N=len(self.c); self.N=N
        self.a=np.array([q[0] for q in self.c]); self.b=np.array([q[1] for q in self.c])
        self.mid=(self.a+self.b)/2; self.h=(self.b-self.a)/2
        th=(np.arange(n)+.5)*np.pi/n; self.th=th
        A=np.zeros((N,N)); r=np.zeros(N)
        for i in range(N):
            x=self.mid[i]+self.h[i]*np.cos(th); w=self._w(x,i)
            f=np.array([np.prod([x-self.mid[j] for j in range(N) if j!=k],axis=0) if N>1 else np.ones_like(x) for k in range(N)])
            A[i]=(f*w).mean(axis=1); r[i]=-(np.prod([x-self.mid[j] for j in range(N)],axis=0)*w).mean()
        self.al=np.linalg.solve(A,r)
        # values of u_E by Fourier series of u' in theta : u(theta)= int_theta^pi ... use cumulative cosine series
        self.X=[];self.U=[];self.W=[]
        for i in range(N):
            x=self.mid[i]+self.h[i]*np.cos(th); g=self.P(x)*self._w(x,i)*(-1.0)**(N-1-i)   # u'(x)dx = -P/sqrt.. dx ; dx=-h sin dtheta
            m=np.arange(n); co=2/n*(g[None,:]*np.cos(np.outer(m,th))).sum(axis=1); co[0]/=2
            u=sum(co[k]*np.sin(k*th)/k for k in range(1,n))   # int_0^theta g
            self.X.append(x);self.U.append(u);self.W.append(np.pi/n*self.h[i]*np.sin(th))
    def _w(self,x,i):
        p=np.ones_like(x)
        for j in range(self.N):
            if j!=i: p=p*np.abs((x-self.a[j])*(x-self.b[j]))
        return 1/np.sqrt(p)
    def P(self,x):
        N=self.N; s=np.prod([x-self.mid[j] for j in range(N)],axis=0)
        for k in range(N): s=s+self.al[k]*(np.prod([x-self.mid[j] for j in range(N) if j!=k],axis=0) if N>1 else 1.0)
        return s
    def max(self):   # parabola through the three largest neighbouring values (in the variable theta)
        best=0
        for u in self.U:
            j=int(np.argmax(u)); v=u[j]
            if 0<j<len(u)-1:
                p,q=u[j-1],u[j+1]; den=p-2*v+q
                if den<0: v=v-(q-p)**2/(8*den)
            best=max(best,v)
        return best
    def argmax(self):
        i=int(np.argmax([u.max() for u in self.U])); return self.X[i][int(np.argmax(self.U[i]))]
    def at(self,z):  # z off R
        z=complex(z); y=abs(z.imag)
        return y*(1+sum((U*W/abs(X-z)**2).sum() for X,U,W in zip(self.X,self.U,self.W))/np.pi)
    def onR(self,x):
        for i in range(self.N):
            if self.a[i]<x<self.b[i]: return np.interp(x,self.X[i][::-1],self.U[i][::-1])
        return 0.0
    def dy(self,x): # normal derivative on the slits
        return 1+sum((U*W/(X-x)**2).sum() for X,U,W in zip(self.X,self.U,self.W))/np.pi
    def meas(self): return (self.b-self.a).sum()
if __name__=="__main__":
    M=Martin([(-.5,.5)]); print(M.max(), M.at(1j), abs(np.sqrt(complex(.25+1))))
    M=Martin([(-1,-.1),(.1,1)]); print("two intervals: max",M.max(),"<=",M.meas()/2, " check (M1) dy vs P/sqrt:", M.dy(0.0), abs(M.P(np.array(0.0)))/np.sqrt((1*.1)**2))
