"""Hostile audit A, N062: Theorem 2 with p != 1 or beta != 0, tested on non-univalent polynomials.
Minimise int_{|arg f|<eps}|f|^p(1-|z|^2)^beta dA / int_D |f|^p(1-|z|^2)^beta dA over f=sum_{k=1}^n a_k z^k.
Threshold of the claim: p(2-2eps/pi) < 2+beta <=> the infimum over all n is positive."""
import numpy as np, sys, time
from polymin import Obj, optimise
from numpy.fft import ifft
class ObjP(Obj):
    def __init__(s,n,eps,p,beta,Nr=None,Nt=None):
        super().__init__(n,eps,Nr,Nt); s.p=p
        # Gauss-Jacobi in t=r^2 for the weight (1-t)^beta
        from scipy.special import roots_jacobi
        x,w=roots_jacobi(s.Nr,beta,0); t=(x+1)/2; s.r=np.sqrt(t); s.W=w/2**(beta+1)*np.pi/s.Nt; s.P=s.r[:,None]**np.arange(1,n+1)
    def val(s,a):
        f=s.F(a); m=abs(f)**s.p*s.W[:,None]; return m[abs(np.angle(f))<s.eps].sum()/m.sum()
    def fg(s,x,h):
        a=x[:s.n]+1j*x[s.n:]; f=s.F(a); th=np.angle(f); m1=np.maximum(abs(f),1e-14)**(s.p-1); m=m1*abs(f)
        u=np.clip((s.eps-abs(th))/h,-60,60); ch=1/(1+np.exp(-u)); dch=-ch*(1-ch)/h*np.sign(th)
        W=s.W[:,None]; N=(W*m*ch).sum(); D=(W*m).sum(); e=np.exp(-1j*th)*m1*W
        GN=(s.p*ch-1j*dch)*e; GD=s.p*e
        SN=(s.P*(ifft(GN,axis=1)*s.Nt)[:,1:s.n+1]).sum(0); SD=(s.P*(ifft(GD,axis=1)*s.Nt)[:,1:s.n+1]).sum(0)
        g=(SN*D-SD*N)/D**2; return N/D,np.concatenate([g.real,-g.imag])
if __name__=="__main__":
    rng=np.random.default_rng(11); degs=[4,8,16,32]; bud=float(sys.argv[1]) if len(sys.argv)>1 else 25
    for p,beta,deg in ((2,0,70),(2,0,90),(2,0,110),(2,0,130),(1,-0.5,30),(1,-0.5,45),(1,-0.5,70),(3,4,20)):
        eps=np.deg2rad(deg); hs=[eps/3,eps/8,eps/25,eps/60]; prev=None; out=[]
        for n in degs:
            o=ObjP(n,eps,p,beta); of=ObjP(n,eps,p,beta,Nr=2*o.Nr+5,Nt=4*o.Nt); t=time.time(); bv=1; tr=0; ba=None
            while time.time()-t<bud or tr<3:
                a=np.zeros(n,complex)
                if prev is not None and tr%2==0:
                    a[:len(prev)]=prev; a[len(prev):]=0.05*abs(prev).max()*(rng.normal(size=n-len(prev))+1j*rng.normal(size=n-len(prev)))*(tr>0)
                    if tr>1: a*=1+0.2*(rng.normal(size=n)+1j*rng.normal(size=n))
                else: a=(rng.normal(size=n)+1j*rng.normal(size=n))*np.arange(1,n+1)**rng.uniform(-1.5,1.5)
                a=optimise(o,a,hs,it=200); v=of.val(a); tr+=1
                if v<bv: bv=v; ba=a
            prev=ba; out.append(bv)
        sl=[np.log2(out[i]/out[i+1]) for i in range(len(out)-1)]
        print("p=%g beta=%g eps=%d deg  q-(2+beta)=%+.3f :"%(p,beta,deg,p*(2-2*eps/np.pi)-2-beta)," ".join("n=%d:%.5f"%(n,v) for n,v in zip(degs,out)),"  log2 ratios:"," ".join("%.2f"%s for s in sl),flush=True)
