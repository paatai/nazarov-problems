# Curated by Paata Ivanisvili
# Lemma E: the integral of the windowed lattice half-plane over the box D_{a,d}, computed by direct summation, against the formula I(kappa).
import numpy as np
bh=lambda x: np.sinc(np.asarray(x)/8.0)**2      # hat beta(x) = (sin(pi x/8)/(pi x/8))^2
def I(kap,M=200001):
    # Psi(y)=int_{y-1}^{y-1/2} beta, beta(x)=8(1-8|x|)_+
    def Bcum(u):  # int_{-inf}^u beta
        u=np.clip(u,-0.125,0.125)
        return np.where(u<=0, 4*(1+8*u)**2/8*1.0, 1-4*(1-8*u)**2/8)
    Psi=lambda y: Bcum(y-0.5)-Bcum(y-1.0)
    q=np.linspace(0.3,1.2,M); f=Psi(q)*Psi(kap*q)/q
    return np.trapezoid(f,q)/np.pi
def edge(L1,L2,kap,y0,K=60,nt=48):
    al=kap*L2/L1
    k1=np.arange(-K*L1,K*L1+1); k2=np.arange(-K*L2,K*L2+1)
    w1=bh(k1/L1); w2=bh(k2/L2)
    m=np.ceil(y0+al*k1).astype(int)
    m=np.clip(m,k2[0],k2[-1]+1)
    # midpoints of a grid on S = [1/(2L),1/L)
    t1=(np.arange(nt)+0.5)/nt*(0.5/L1)+0.5/L1; t2=(np.arange(nt)+0.5)/nt*(0.5/L2)+0.5/L2
    tot=0.0
    E1=np.exp(2j*np.pi*np.outer(t1,k1))*w1        # nt x K1
    for s in (1,-1):
        for tt in t2:
            z=w2*np.exp(2j*np.pi*s*tt*k2)
            C=np.concatenate([np.cumsum(z[::-1])[::-1],[0]])   # C[i]=sum_{k2>=k2[i]}
            G=C[m-k2[0]]
            T=E1@G
            tot+=np.abs(T).sum()
    cell=(0.5/L1/nt)*(0.5/L2/nt)
    return 2*tot*cell      # factor 2: t -> -t
for kap in (5/6,0.9,1.0,1.1,6/5):
    print("kappa %.3f  I(kappa)=%.4f"%(kap,I(kap)), flush=True)
for L1,L2 in ((64,64),(128,32),(256,32),(256,256)):
    for kap in (5/6,1.0,6/5):
        for y0 in (0.0,0.5):
            print("L1=%d L2=%d kappa=%.3f y0=%.1f  int_D |T| = %.4f"%(L1,L2,kap,y0,edge(L1,L2,kap,y0)), flush=True)
