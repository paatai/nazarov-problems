# Lemma E: own check. (1) formula (3.3) by quadrature; (2) (3.1); (3) error terms E1, E2 and the box integral by direct summation. Curated by Paata Ivanisvili
import numpy as np, math
rng=np.random.default_rng(5)
beta=lambda x: 8*np.maximum(1-8*np.abs(x),0); bh=lambda x: np.sinc(np.asarray(x,float)/8)**2; e=lambda x: np.exp(2j*np.pi*x)
# I(kappa) by exact piecewise integration of beta
B=lambda u: np.where(u<=0,.5*(1+8*np.clip(u,-.125,.125))**2,1-.5*(1-8*np.clip(u,-.125,.125))**2)
Psi=lambda y: B(y-.5)-B(y-1)
def I(k): q=np.linspace(.3,1.4,400001); return np.trapezoid(Psi(q)*Psi(k*q)/q,q)/np.pi
print("I(kappa) at 5/6,0.9,1,1.1,6/5:",[round(float(I(k)),4) for k in (5/6,.9,1,1.1,6/5)],"; lower bound used: %.5f"%(math.log(7/6)/math.pi))
print("0.035 at L=2^14: %.5f"%(math.log(7/6)/math.pi-228/2**14-260/2**28))
# (3.3): Theta by direct 2d integration (tail of hat beta summed to |x|<=X with smooth handling in sigma) against the q-integral
def theta_direct(xi,eta,kap,c,X=600,h=.02):
    s=np.arange(-X,X+h/2,h); r=np.arange(-X,X+h/2,h); g=bh(r)*e(eta*r); G=np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*h)]); G=G[-1]-G   # int_r^X
    Y=c+kap*s; inner=np.interp(Y,r,G.real,left=G[0].real,right=0)+1j*np.interp(Y,r,G.imag,left=G[0].imag,right=0)
    return np.trapezoid(bh(s)*e(xi*s)*inner,s)
def theta_q(xi,eta,kap,c):
    q=np.linspace(eta-.125,eta+.125,20001); return 1j/2/np.pi*np.trapezoid(beta(eta-q)*beta(xi+kap*q)*e(q*c)/q,q)
m=0
for _ in range(12):
    kap=rng.uniform(5/6,6/5); eta=rng.uniform(.5,1)*rng.choice([-1,1]); xi=-kap*eta+rng.uniform(-.2,.2); c=rng.uniform(-1,1)
    m=max(m,abs(theta_direct(xi,eta,kap,c)-theta_q(xi,eta,kap,c)))
print("(3.3): max |direct - formula| in 12 random cases (also c' of size 1): %.1e"%m)
kap,eta,xi,c=1.1,.7,-.8,.3
print("(3.3): error for step h=.04,.02,.01 and cut-off X=1200:",["%.1e"%abs(theta_direct(xi,eta,kap,c,1200,h)-theta_q(xi,eta,kap,c)) for h in (.04,.02,.01)],"; |Theta| = %.3f"%abs(theta_q(xi,eta,kap,c)))
# (3.1)
w=0
for L2 in (16,64,256,1024):
    k=np.arange(-400*L2,400*L2+1)
    for t2 in rng.uniform(.5,1,6)/L2:
        ph=bh(k/L2)*e(k*t2); S=np.cumsum(ph[::-1])[::-1]
        hh=1/16; u=np.arange(-400*L2,400*L2+hh/2,hh); f=bh(u/L2)*e(u*t2); F=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*hh)]); F=F[-1]-F
        for y in rng.uniform(-6*L2,6*L2,200): j=int(round((y+400*L2)/hh)); yy=u[j]; mm=math.ceil(yy); w=max(w,abs(S[mm+400*L2]-F[j]))
print("(3.1): max |G(ceil y)-G~(y)| = %.3f (bound 28.5)"%w)
# box integral by direct summation (all lattice points with |k_i|<=60 L_i), random y0, both signs of alpha; comparison with I(kappa)
def box(L1,L2,kap,y0,nt=24,X=60):
    al=kap*L2/L1; k1=np.arange(-X*L1,X*L1+1); k2=np.arange(-X*L2,X*L2+1); m=np.clip(np.ceil(y0+al*k1).astype(int),k2[0],k2[-1]+1)-k2[0]
    t=(np.arange(nt)+.5)/nt*.5+.5; W1=bh(k1/L1); E=np.exp(2j*np.pi*np.outer(t/L1,k1))*W1; tot=0
    for sg in (1,-1):
        for tt in t/L2:
            z=bh(k2/L2)*np.exp(2j*np.pi*sg*tt*k2); C=np.concatenate([np.cumsum(z[::-1])[::-1],[0]]); tot+=np.abs(E@C[m]).sum()
    return 2*tot*(.5/nt)**2/(L1*L2)
for L1,L2 in ((128,128),(512,64),(64,512),(1024,128),(1024,1024)):
    r=[]
    for kap in (5/6,1.,6/5): 
        y0=rng.uniform(-1,1); r.append((box(L1,L2,kap,y0),float(I(kap))))
    print(f"L1={L1} L2={L2}: box integral / I(kappa):",["%.4f/%.4f"%x for x in r],flush=True)
