# Curated by Paata Ivanisvili
# Appendix A, inequality (A.11), n = 3, Euclidean metric: F = Re sum c_j exp(N x.(a_j+i b_j)).
# (eta larger than in the text, so that eta >> log N/N; for exponentials the growth holds about all centres.)
# Printed: max over w, eta, t of |{mu>=t}| t (eta N/log N)^2. It has to stay bounded when N grows.
import numpy as np
rng=np.random.default_rng(11)
def fib(m):
    i=np.arange(m)+.5;z=1-2*i/m;p=np.pi*(1+5**.5)*i;s=np.sqrt(1-z*z);return np.stack([s*np.cos(p),s*np.sin(p),z],1)
def make(N,m):
    A=[];
    for _ in range(m):
        a=rng.normal(size=3);a/=np.linalg.norm(a);b=rng.normal(size=3);b-=b @ a*a;b/=np.linalg.norm(b);A.append(a+1j*b)
    c=np.exp(1j*rng.uniform(-1.3,1.3,m)-rng.uniform(0,.15,m)*N)
    return np.array(A),c
r=.45
for N in (20,40,80,160):
    best=0;Eb=1e9
    quad=fib(6*N*N if N<100 else 4*N*N)
    om=fib(4000 if N<100 else 12000);wo=4*np.pi/len(om)
    for trial in range(4):
        A,c=make(N,1+2*trial)
        def F(x,sh): # normalised by exp(sh)
            return np.real(np.exp(N*(x @ A.T)+np.log(c)-sh).sum(1))
        w=rng.normal(size=3);w*=1/256*rng.random()/np.linalg.norm(w);sh=N*r
        beta=N**(-1.25);thr=.5*beta**.5
        for eta in (.05,.1,.2,.4):
            rad=r*np.sqrt(1-eta**2)
            Fx=F(w+rad*om,sh)
            K=96;mu=np.zeros(len(om))
            # orthonormal frame for each omega; e = cos u1 + sin u2; norms of F on S_r(z) tabulated on a grid of e-directions
            G=fib(400);T=np.array([np.sqrt(np.mean(F(w+r*eta*g+r*quad,sh)**2)*4*np.pi) for g in G])
            h=np.where(np.abs(om[:,[2]])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]]));u1=np.cross(om,h);u1/=np.linalg.norm(u1,axis=1)[:,None];u2=np.cross(om,u1)
            for a in np.arange(K)*2*np.pi/K:
                e=np.cos(a)*u1+np.sin(a)*u2
                Tp=T[np.argmax(e @ G.T,1)];Tm=T[np.argmax(-e @ G.T,1)]
                mu+=(Fx>=thr*Tp)&(Fx>=thr*Tm)
            mu*=2*np.pi/K
            for t in (.1,.5,1,3,6): best=max(best,(mu>=t).sum()*wo*t*(eta*N/np.log(N))**2)
        z=w;Tz=np.sqrt(np.mean(F(z+r*quad,sh)**2)*4*np.pi);Eb=min(Eb,(F(z+r*quad,sh)>=thr*Tz).mean()*4*np.pi/beta)
    print(N,'max |{mu>=t}| t (eta/eps)^2 =',round(best,4),'  min |E_z|/beta =',round(Eb,3))
