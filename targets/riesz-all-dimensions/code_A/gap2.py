# Curated by Paata Ivanisvili
# N orthogonal k-planes, s=k: one interval per period in log r; solve k_T*phi=c on the support, soft edges; report the drift c(T)
import numpy as np, sys
from scipy.special import hyp2f1
def kern(z,k,N):
    s=float(k); a=(s-1)/2; b=0.5; c=k/2.; z=np.atleast_1d(np.asarray(z,float)); out=np.zeros_like(z)
    p=z>0; m=np.exp(-2*z[p]); F=hyp2f1(a,b,c,m); Fp=a*b/c*hyp2f1(a+1,b+1,c+1,m)
    out[p]=np.exp(-s*z[p])*(F+2*m*Fp/(s-1)+(N-1)*np.exp(-(s+1)/2*np.log1p(m)))
    q=~p; w=z[q]; m=np.exp(2*w); Fp=a*b/c*hyp2f1(a+1,b+1,c+1,m)
    out[q]=np.exp(w)*(-2*Fp/(s-1)+(N-1)*np.exp(-(s+1)/2*np.log1p(m)))
    return out
class Per:
    def __init__(s,k,N,T):
        s.k,s.N,s.T=k,N,T; e=1e-7; s.c0=0.5*e*(kern(e,k,N)[0]-kern(-e,k,N)[0]); s.J=int(45/T)+2
    def k1(s,z):
        T=s.T; z=(z+T/2)%T-T/2; z=np.where(np.abs(z)<1e-10,1e-10,z); sh=z.shape; zz=z.ravel(); r=np.zeros_like(zz)
        for j in range(-s.J,s.J+1): r+=kern(zz+j*T,s.k,s.N)
        return (r-s.c0*np.pi/T/np.tan(np.pi*zz/T)).reshape(sh)
def solve(P,h,n):
    T=P.T; j=np.arange(1,n+1); th=(2*j-1)*np.pi/(2*n); tj=h*np.cos(th); si=h*np.cos(np.arange(1,n)*np.pi/n)
    D=si[:,None]-tj[None]; M=(P.c0*np.pi/T/np.tan(np.pi*D/T)+P.k1(D))*(np.pi/n)
    A=np.vstack([M,np.ones(n)*np.pi/n]); p0=np.linalg.solve(A,np.r_[np.zeros(n-1),1.]); p1=np.linalg.solve(A,np.r_[np.ones(n-1),0.])
    def ed(p):
        cn=np.array([(2-(m==0))/n*np.sum(p*np.cos(m*th)) for m in range(n)]); return cn.sum(),(cn*(-1.)**np.arange(n)).sum()
    return tj,th,p0,p1,ed(p0),ed(p1)
def D(P,h,n):
    _,_,p0,p1,e0,e1=solve(P,h,n); return e0[0]*e1[1]-e0[1]*e1[0],e0,e1
def find(P,n,hs):
    T=P.T; res=[]; last=None
    for q in hs:
        d,e0,e1=D(P,q*T,n)
        if last is not None and d*last[1]<0:
            a,b=last[0],q; fa=last[1]
            for _ in range(40):
                m=(a+b)/2; fm=D(P,m*T,n)[0]
                if fm*fa>0: a,fa=m,fm
                else: b=m
            tj,th,p0,p1,e0,e1=solve(P,(a+b)/2*T,n); c=-e0[0]/e1[0] if abs(e1[0])>abs(e1[1]) else -e0[1]/e1[1]
            phi=(p0+c*p1); res.append(((a+b)/2,c,phi.min()/phi.max(),tj,phi/np.sin(th)))
        last=(q,d)
    return res
if __name__=="__main__":
    k=int(sys.argv[1]); N=int(sys.argv[2]); n=int(sys.argv[3]); Ts=[float(x) for x in sys.argv[4:]]
    for T in Ts:
        P=Per(k,N,T); r=find(P,n,np.linspace(0.04,0.49,24))
        print('k=%d N=%d T=%.3f'%(k,N,T),' ; '.join('h/T=%.3f c=%+.5f min/max=%+.2f'%x[:3] for x in r) if r else 'none',flush=True)
