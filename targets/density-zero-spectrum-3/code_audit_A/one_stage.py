# One stage of Lemma 3 with a cut-off theta that is not 0 (toy parameters; own code, direct sums over the pulses).
import numpy as np, sys
def f(u): return np.where(u>0,np.exp(-1/np.where(u>0,u,1)),0.)
def eta(u): return f(u)/(f(u)+f(1-u))
def gauss(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return (a+b)/2+(b-a)/2*x,(b-a)/2*w
s,ws=gauss(-1,1,800); ps=f(1-s*s); ps/=np.sum(ws*ps)
def psih(u):
    u=np.asarray(u,float); out=np.empty(u.size); v=u.ravel()
    for i in range(0,v.size,20000): out[i:i+20000]=np.cos(np.outer(v[i:i+20000],s))@(ws*ps)
    out[np.abs(v)>1000]=0.                               # |psih(u)| ~ exp(-sqrt u) < 1e-13 there; the quadrature is not valid beyond
    return out.reshape(u.shape)
chi=lambda x: eta(1-np.abs(x)); rho=lambda t: eta(2-2*np.abs(t))
def Phi(x,a,b,u,v): return eta((x-a+v)/(v-u))*eta((b+v-x)/(v-u))
# G = psi(t/4)/4*(1+0.5cos 2t): support [-4,4]
Gh=lambda x: psih(4*x)+.25*psih(4*(x-2))+.25*psih(4*(x+2))
th=lambda x: Phi(x,1.2,2.2,.15,.30)                      # old allowed interval with transition zones of width 0.15
Om=8; N=2*Om+1
def run(T,kap,M,A,seed=0):
    de=T**-.5; Lam=np.ceil(4*N*(1+kap*M)+4*Om+10); w=1/(A*Lam)
    lam=Lam+kap*np.arange(N); ik=np.arange(N)-Om
    xq=np.linspace(-1,1,1601)[1:-1]; h=xq[1]-xq[0]
    pulses=0; tn=[];c=[]; B=512
    def geo(x,k,C,n0,q):                                 # sum over n of C_n exp(-i x t_n), t_n=2 pi n/lam_k, by blocks of length B (exact, only faster)
        a=2*np.pi/lam[k]; E1=np.exp(-1j*np.outer(x,a*np.arange(B))); E2=np.exp(-1j*np.outer(x,a*(n0+B*np.arange(q))))
        return np.einsum('xj,xj->x',E2@C,E1)
    for k in range(N):
        y=ik[k]+xq; gk=Gh(y)*(1-th(y))*chi(xq)/psih(w*y)
        n0=-int(lam[k]*T/2/np.pi); n=np.arange(n0,-n0+1); t=2*np.pi*n/lam[k]
        g=np.empty(t.size,complex)
        for i in range(0,t.size,4000): g[i:i+4000]=np.exp(1j*np.outer(t[i:i+4000],y[::4]))@gk[::4]*4*h/2/np.pi
        cc=2*np.pi/lam[k]*g*rho(t/T); pulses+=2*w*np.count_nonzero(np.abs(cc)>0)
        q=-(-t.size//B); C=np.zeros(q*B,complex); C[:t.size]=cc; tn.append((n0,q)); c.append(C.reshape(q,B))
    def Fh(x):   # transform of G - sum P_k, by direct summation over all pulses
        x=np.asarray(x,float); out=Gh(x).astype(complex)
        for k in range(N):
            for i in range(0,x.size,200): out[i:i+200]-=psih(w*x[i:i+200])*geo(x[i:i+200],k,c[k],*tn[k])
        return out
    rng=np.random.default_rng(seed); emax=np.max(np.abs(Gh(np.linspace(-9,9,4001))))
    xb=np.linspace(-Om,Om,1201); Fb=Fh(xb); band=np.max(np.abs(Fb-Gh(xb)*th(xb)))
    thn=lambda x: Phi(x,1.2,2.2,.30,.45)                 # enlarged cut-off: new error in the old zone
    old=np.max(np.abs(Fb*(1-thn(xb)))); wrong=np.max(np.abs(Fb*(1-th(xb))))
    cen=lambda k,m: ik[k]+lam[k]*m
    res=[]
    for ms in ([1,-1],[M-1,M]):                          # at the copies, and at distance >= delta/2 from them
        at=[];off=[]
        for m in ms:
            for kk in rng.integers(0,N,6):
                at.append(cen(kk,m)+rng.uniform(-1,1,8)); d=1+de/2+np.concatenate([[0,.02,.1],rng.uniform(0,3,5)]); off.append(cen(kk,m)+d*rng.choice([-1,1],8))
        res+=[np.max(np.abs(Fh(np.concatenate(at)))),np.max(np.abs(Fh(np.concatenate(off))))]
    far=np.concatenate([cen(kk,m)+rng.uniform(-1.2,1.2,8) for m in (5*A,-20*A,60*A,-150*A) for kk in rng.integers(0,N,4)])
    gap=rng.uniform(40,Lam-Om-2,150); g=np.max(np.abs(Fh(gap)))
    print(f"T={T:3d}: |supp|={pulses:.1f} <= {8*T/np.pi/A*N:.1f} | band |x|<={Om}: {band/emax:.1e}; old transition zone: with the enlarged cut-off {old/emax:.1e}, with the old one {wrong/emax:.1e} | "
          f"m=1: at the copies {res[0]/emax:.1e}, off {res[1]/emax:.1e}; m=M-1,M: {res[2]/emax:.1e}, off {res[3]/emax:.1e} | far copies: max |F|/|psih(wx)| = {np.max(np.abs(Fh(far))/np.abs(psih(w*far)))/emax:.2f} | between band and copies {g/emax:.1e}",flush=True)
if __name__=='__main__':
    for T in (16,32,64,128): run(T,20,3,12)
