# Curated by Paata Ivanisvili
# Hostile audit no. 1 of N058: sanity test of Theorem 1 (A-averages against S_nu) and Theorem 2 (one oscillating odd kernel)
# on simple measures. A is replaced by the maximum over a small dictionary of kernels with radial cancellation.
import numpy as np, sys, time
rng=np.random.default_rng(1)
def phi(u):
    v=np.clip(u-1,1e-9,1-1e-9); a=np.exp(-1/v); b=np.exp(-1/(1-v)); r=b/(a+b)
    return np.where(u<=1,1.0,np.where(u>=2,0.0,r))
def bump(r,c,w):
    z=(r-c)/w; out=np.zeros_like(r); m=np.abs(z)<1; out[m]=np.exp(1-1/(1-z[m]**2)); return out
grid=np.linspace(0,1,4001)[1:]
def make_radial(s):
    B=[(0.25,0.2),(0.5,0.25),(0.75,0.25)]
    I=[np.trapezoid(bump(grid,c,w)*grid**(s-1),grid) for c,w in B]
    pairs=[(0,1),(1,2)]
    return [(B[i],I[i],B[j],I[j]) for i,j in pairs]
def eta(rad,r):
    (b1,I1,b2,I2)=rad
    return 0.1*(bump(r,*b1)*(I2/I1)-bump(r,*b2))
def run(X,W,s,tmin,tmax,per=4,chunk=256,Kfun=None):
    n,d=X.shape; ts=np.exp(np.arange(np.log(tmin),np.log(tmax),np.log(2)/per)); dl=np.log(2)/per
    rads=make_radial(s); S2=np.zeros(n); A2=np.zeros(n); W2=np.zeros(n); Lam=0; TK=np.zeros(n)
    for a in range(0,n,chunk):
        D=X[None,:,:]-X[a:a+chunk,None,:]            # y-x
        r=np.sqrt((D**2).sum(2)); om=D/np.maximum(r,1e-300)[:,:,None]; om[r==0]=0
        ang=[np.ones_like(r)]+[om[:,:,i] for i in range(d)]
        if d==2: ang+=[om[:,:,0]**2-om[:,:,1]**2,2*om[:,:,0]*om[:,:,1],4*om[:,:,0]**3-3*om[:,:,0],3*om[:,:,1]-4*om[:,:,1]**3]
        else: ang+=[om[:,:,i]*om[:,:,j]-(1/d if i==j else 0) for i in range(d) for j in range(i,d)]
        for t in ts:
            f=phi(r/t)*W[None,:]
            R=(D*f[:,:,None]).sum(1)/t**(s+1); S2[a:a+chunk]+=(R**2).sum(1)*dl
            th=((r<=t)*W[None,:]).sum(1)/t**s; Lam=max(Lam,th.max()); W2[a:a+chunk]+=th**2*dl
            best=np.zeros(r.shape[0])
            for rad in rads:
                e=eta(rad,r/t)*W[None,:]
                for g in ang: best=np.maximum(best,np.abs((e*g).sum(1))/t**s)
            A2[a:a+chunk]+=best**2*dl
        if Kfun is not None:
            m=r>tmin; rr=np.where(m,r,1.0); TK[a:a+chunk]=np.where(m,Kfun(rr,om)*rr**(-s),0) @ W
    tot=W.sum()
    return (A2 @ W)/tot,(S2 @ W)/tot,(W2 @ W)/tot,Lam,((TK**2) @ W)/tot
def cantor(n,ratio,corners):
    P=np.zeros((1,corners.shape[1]))
    for k in range(n): P=(P[None,:,:]+corners[:,None,:]*(1-ratio)*ratio**k).reshape(-1,corners.shape[1])
    return P
K2=lambda r,om:(om[:,:,0]*np.cos(3*np.log(r)))+(4*om[:,:,0]**3-3*om[:,:,0])*np.sin(2*np.log(r))
def show(name,res):
    A,S,Wf,L,T=res; print(f"{name:38s} A2={A:8.4f} S2={S:8.4f} Wolff={Wf:9.3f} Lam={L:6.3f} |T_K|^2={T:8.3f}  A2/(S2+L^2)={A/(S+L*L):7.4f}  T/(S2+L^2)={T/(S+L*L):7.3f}",flush=True)
if __name__=="__main__":
    t0=time.time()
    N=1000; x=(np.arange(N)+.5)/N; w=np.ones(N)/N
    show("segment",run(np.c_[x,0*x],w,1,4/N,8,Kfun=K2))
    show("cross of two segments",run(np.r_[np.c_[x-.5,0*x],np.c_[0*x,x-.5]],np.r_[w,w]/2,1,4/N,8,Kfun=K2))
    show("two parallel segments, h=0.02",run(np.r_[np.c_[x,0*x],np.c_[x,0*x+.02]],np.r_[w,w]/2,1,4/N,8,Kfun=K2))
    show("graph 0.02 sin(60x)",run(np.c_[x,.02*np.sin(60*x)],w,1,4/N,8,Kfun=K2))
    M=32; g=(np.arange(M)+.5)/M; G=np.array([(a,b) for a in g for b in g]); show("lattice 32x32, scales>=1/M^2",run(G,np.ones(M*M)/M**2,1,1/M**2,8,Kfun=K2))
    c4=np.array([[0,0],[1,0],[0,1],[1,1.]])
    for n in range(1,6): show(f"4-corner Cantor, n={n}",run(cantor(n,.25,c4),np.ones(4**n)/4**n,1,4.0**-n,8,Kfun=K2))
    c3=np.array([[i,j,k] for i in (0,1) for j in (0,1) for k in (0,1)],float)
    K3=lambda r,om:om[:,:,0]*np.cos(3*np.log(r))
    for n in range(1,4): show(f"8-corner Cantor, s=2, d=3, n={n}",run(cantor(n,8**-.5,c3),np.ones(8**n)/8**n,2,8**(-.5*n),8,Kfun=K3))
    m=32; g=(np.arange(m)+.5)/m; G=np.array([(a,b,0) for a in g for b in g]); show("square in a plane, s=2, d=3",run(G,np.ones(m*m)/m**2,2,4/m,8,Kfun=K3))
    print("seconds",round(time.time()-t0,1))
