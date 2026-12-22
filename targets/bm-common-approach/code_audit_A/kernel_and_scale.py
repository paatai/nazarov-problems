# Curated by Paata Ivanisvili
# Independent checks (evidence only) of (2.5)-(2.8) and of Lemma 3.1: slow growth (3.3), property (b), bound (3.2), and property (d) on hard families.
import numpy as np
from scipy.integrate import quad
from scipy.special import dawsn
# --- kernel: int G_M |D|phi = pi phi(0) - int beta_M phi, phi(x) = exp(-(x-c)^2);  |D|phi = (H phi)' with H phi = (2/sqrt(pi)) Dawson(x-c)
DD=lambda x,c:2/np.sqrt(np.pi)*(1-2*(x-c)*dawsn(x-c))
err=0
for M in (1.0,1.37,2.0):
    for c in (0.0,0.6,-1.9,3.0):
        G=lambda s:np.log((M+np.sqrt(max(M*M-s*s,0)))/abs(s))
        l=sum(quad(lambda s:G(s)*DD(s,c),a,b,limit=400)[0] for a,b in ((-M,0),(0,M)))
        bt=lambda p:np.exp(-(M/np.cos(p)-c)**2)+np.exp(-(M/np.cos(p)+c)**2)                    # s = M/cos(phi) turns beta_M ds into d phi
        err=max(err,abs(l-(np.pi*np.exp(-c*c)-quad(bt,0,np.pi/2,limit=400)[0])))
print("kernel identity (2.5), max error over 12 tests: %.1e"%err)
# --- Lemma 3.1
rng=np.random.default_rng(41)
def make(l,c,A,A1):
    def Ls(x):
        x=np.atleast_1d(x)[:,None]; return (A*l*(1+abs(x-c)/(A1*l))**-2*np.minimum(1,abs(x)/abs(c))**2).max(1)
    return Ls
w33=0; wb=9; w32=0
for T in range(300):
    n=rng.integers(1,30); th=10**rng.uniform(-6,-1); c=rng.choice([-1,1],n)*10**rng.uniform(1,8,n); c[:n//2]=c[0]*(1+rng.uniform(-5,5,n//2)*th); l=abs(c)*th*10**rng.uniform(-3,0,n)
    A=10**rng.uniform(1.5,2.5); A1=A*10**rng.uniform(0,3); Ls=make(l,c,A,A1); eps=2/A
    x=np.concatenate([c+l*rng.uniform(-.5,.5,n)]*8+[c+A1*l*rng.normal(size=n)*10**rng.uniform(-1,2,n) for _ in range(20)]+[rng.choice([-1,1],200)*10**rng.uniform(0,9,200)])
    s=x*rng.uniform(-.5,.5,len(x))*10**rng.uniform(-6,0,len(x)); Lx=1/eps+Ls(x); w33=max(w33,((1/eps+Ls(x+s)-9*Lx)/(6*(A/A1)**(2/3)*abs(s)**(2/3)*Lx**(1/3))).max())
    t=(c[:,None]+l[:,None]*np.linspace(-.5,.5,9)); wb=min(wb,(Ls(t.ravel()).reshape(t.shape)/(l[:,None]/eps)).min())
    g=np.unique(np.concatenate([-np.logspace(-2,11,1500),np.logspace(-2,11,1500)]+[a+z*b*np.logspace(-3,9,200) for a,b in zip(c,l) for z in (1,-1)])); m=(g[1:]+g[:-1])/2
    I=(np.diff(g)*Ls(m)/(np.pi*(1+m*m))).sum(); w32=max(w32,I/((8*A*A1/np.pi)*(l**2/c**2).sum()+(4*A*A1**2/np.pi)*(l**3/abs(c)**3).sum()))
print("(3.3): max (L(x+s)-9L(x))/(6(A/A')^(2/3)|s|^(2/3)L^(1/3)) = %.3f (claim <=1); (b): min eps L/|I_j| = %.3f (claim >=1); (3.2): integral/bound = %.3f (claim <=1)"%(w33,wb,w32))
# property (d): lengths 2^k accumulating at D (n scales); beta_0 = min(1,s^-2), int = 4;  comparison: a function that is only Lipschitz (exponent a -> tails like |x-c|^-0)
D=1e12
def integral(L,x):
    s=np.concatenate([[0],np.logspace(-4,np.log10(.45*D),60001)]); tot=0
    for sg in (1,-1):
        t=x+sg*s; Lt=L(t); f=np.minimum(1,(Lt/np.maximum(abs(x-t),1e-3*Lt))**2)/Lt; tot+=((f[1:]+f[:-1])/2*np.diff(s)).sum()
    return tot
for ns in (5,10,20,28):
    k=np.arange(ns); l=2.0**k; c=D+4*l; out=[]
    for ratio in (30.,300.,3000.):
        A=32.0; Ls=make(l,c,A,A*ratio); L=lambda t:16+Ls(t); xs=np.concatenate([[D],D-10.0**np.arange(0,9,2),c[::3]+3*A*l[::3],c[::3]+A*ratio*l[::3]])
        out.append(max(integral(L,x) for x in xs)-4)
    lip=lambda t:16+.05*np.clip(abs(t-D),0,l[-1]); out2=integral(lip,D)-4
    print("(d) %2d scales: excess over int beta_0 for A'/A = 30, 300, 3000: %.3f %.3f %.3f;  Lipschitz function 16+0.05|t-D|: %.2f"%(ns,*out,out2))
