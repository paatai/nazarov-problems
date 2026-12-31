# Curated by Paata Ivanisvili
# own tests of Theorem 1.6, Prop. 7.6, Theorem 7.4 (two variables), Remark 7.7, Prop. 7.8, Section 7.4 (smoothed coordinates), Theorem 7.2(a)-type inequality for f>=0
import numpy as np, math
rng=np.random.default_rng(213)
def gen(pi,w): L=np.diag(w.sum(1)/pi)-w/pi[:,None]; return L
def fp(f,p): return np.sign(f)*abs(f)**(p-1)
# --- Theorem 1.6
worst=[0,0]; err=0
for it in range(3000):
    n=rng.integers(3,8); pi=np.exp(rng.normal(size=n)*rng.choice([.3,1.5])); w=np.exp(rng.normal(size=(n,n))*rng.choice([.5,2])); w=(w+w.T)/2; np.fill_diagonal(w,0)
    N=gen(pi,w); s=np.sqrt(pi); lam,V=np.linalg.eigh((s[:,None]*N/s[None,:]+(s[:,None]*N/s[None,:]).T)/2); V=V/s[:,None]
    k=rng.integers(1,n); c=rng.normal(size=n-k)*np.exp(rng.normal(size=n-k)); u=V[:,k:] @ c
    p=rng.choice([2.2,3,4,7]); q=p/(p-1)
    for m,(r,sx) in enumerate(((q,p),(p,q))):
        nr=lambda v: (pi @ abs(v)**r)**(1/r)
        a=nr(N @ u)/nr(u); h=N @ u+a*u; eta=a*np.linalg.solve(N+a*np.eye(n),abs(h/a)**r); assert (eta>0).all()
        P=np.concatenate([pi*eta**2]*2); W=np.zeros((2*n,2*n)); W[:n,:n]=W[n:,n:]=w*np.outer(eta,eta); d_=.5*pi*eta*((N+a*np.eye(n)) @ eta); W[range(n),range(n,2*n)]=W[range(n,2*n),range(n)]=d_
        assert d_.min()>-1e-9*abs(d_).max()
        Nh=gen(P,W); f=np.concatenate([u/eta,-u/eta]); g=np.concatenate([h/eta,-h/eta]); err=max(err,abs(Nh @ f-g).max()/abs(g).max())
        I=(P @ (fp(f,sx)*(Nh @ f)))/(P @ abs(f)**sx); worst[m]=max(worst[m],I/(2**(1+p-q)*a))
print('Theorem 1.6: largest quotient to the bound',[round(x,3) for x in worst],'identity error %.1e'%err)
# --- Prop 7.6: beta = 3/2, M = 3, pi = beta^|x| ; k = 8 -> m_x = 12, 18, 27 ; w/(pi pi')
from fractions import Fraction as Fr
be=Fr(3,2); X=[1,2,3,-1,-2,-3]; pi={x:be**abs(x) for x in X}; w={}
for x in (1,2): 
    for s in (1,-1): w[(s*x,s*(x+1))]=w[(s*(x+1),s*x)]=be**(x+1)
w[(1,-1)]=w[(-1,1)]=be/2; w[(3,-3)]=w[(-3,3)]=be**4/2
k=8; l=math.lcm(*[(v/(pi[a]*pi[b])).denominator for (a,b),v in w.items()]); m={x:int(k*pi[x]) for x in X}
Y=[x for x in X for _ in range(m[x])]; idx={x:[i for i,y in enumerate(Y) if y==x] for x in X}; L=np.zeros((len(Y),len(Y))); cnt=0
for a in X:
    for b in X:
        if X.index(a)<X.index(b) and (a,b) in w:
            r=int(l*w[(a,b)]/(pi[a]*pi[b])); 
            for i in idx[a]:
                for j in idx[b]: L[i,i]+=r/2; L[j,j]+=r/2; L[i,j]-=r/2; L[j,i]-=r/2; cnt+=r
NX=np.zeros((6,6))
for (a,b),v in w.items(): i,j=X.index(a),X.index(b); NX[i,i]+=float(v/pi[a]); NX[i,j]-=float(v/pi[a])
f=rng.normal(size=6); F=np.array([f[X.index(y)] for y in Y]); g=k*l/2*NX @ f; print('Prop. 7.6: |Y| =',len(Y),'involutions',cnt,'error',abs(L @ F-np.array([g[X.index(y)] for y in Y])).max())
# --- Theorem 7.4, two variables, complex coefficients
from numpy.polynomial.hermite_e import hermegauss,hermeval
x,wq=hermegauss(40); wq=wq/wq.sum(); WQ=np.outer(wq,wq); H=[hermeval(x,[0]*j+[1])/math.sqrt(math.factorial(j)) for j in range(7)]
low=[9,9]; close=9
for it in range(4000):
    deg=rng.integers(1,7); c={(i,j):(rng.normal()+1j*rng.normal()*rng.choice([0,1]))*np.exp(rng.normal()*2) for i in range(deg+1) for j in range(deg+1-i)}
    if rng.random()<.5: c={k_:v for k_,v in c.items() if rng.random()<.5} or {(1,0):1.}
    p=rng.choice([2.,2.5,3,4,6]); ev=lambda t: sum(v*math.exp(-t*(i+j))*np.outer(H[i],H[j]) for (i,j),v in c.items())
    f=ev(0); Nf=sum(v*(i+j)*np.outer(H[i],H[j]) for (i,j),v in c.items()); np_=lambda g:(WQ*abs(g)**p).sum()
    I=(WQ*abs(f)**(p-2)*f.conj()*Nf).sum().real/np_(f); t=rng.choice([.01,.1,.5,1,3]); L=math.log(np_(ev(t))/np_(f))/p
    a=L+p/4*I*math.log(1+2*(p-1)/p*(math.exp(2*t)-1)); b=L+(p-1)*t*I; low=[min(low[0],a/t),min(low[1],b/t)]
print('Theorem 7.4: least (log quotient)/t: first %.2e, second %.2e (must be >= 0)'%tuple(low))
# --- Remark 7.7
p=4; E=.5*(3-2**(1/p)-2**(1-1/p)); ds=(3+2*2**.5)/2; print('Remark 7.7: energy %.5f, d* %.5f, quotient %.5f'%(E,ds,E/ds))
# --- Prop. 7.8 and the text after it
for be_ in (1.02,1.05,1.2,1.5,2):
    M=int(60/(be_-1)) if be_<1.2 else 200; xs=np.arange(1,M+1); th=np.pi/(M+1); ph=np.pi*np.arange(1,M)/M
    e2=be_**(-xs.astype(float))*np.sin(xs*th)**2; lam1=1+be_-2*be_**.5*math.cos(th)
    lp=1+be_-2*be_**.5*np.cos(ph); 
    ef=be_**(-xs/2)[None,:]*(be_**.5*np.sin(np.outer(ph,xs))-np.sin(np.outer(ph,xs-1))); wt=be_**(xs-xs[0]*1.0)
    if M*math.log(be_)>600: continue
    co=(ef*(e2*wt)[None,:]).sum(1)**2/((ef**2*wt[None,:]).sum(1)); tot=(e2**2*wt).sum(); print('beta %.2f M %d: share of |e_1^2|^2 above 2 lambda_1: %.3e, highest j/(2 lambda_1) with share > 1e-12: %.2f; (N^2H)(1) = %.3f'%(be_,M,co[lp>2*lam1].sum()/tot, lp[co/tot>1e-12].max()/(2*lam1), be_-7+5/be_))
# --- Section 7.4: e^{-tN} psi >= e^{-Ct} psi on (0,infty)
xg,wg=hermegauss(180); wg=wg/wg.sum(); mn=9
for w_ in (1,.7,.4):
    C=math.pi**2/(4*w_**2)+1; psi=lambda g: np.sign(g)*np.where(abs(g)<w_,np.sin(math.pi*abs(g)/(2*w_)),1.)
    zz=np.linspace(-9,9,20001); wz=np.exp(-zz**2/2); wz/=wz.sum()
    for t in (.001,.01,.1,1,3):
        for g in (.01,.1,.3,.6,1,2,4): r=(wz*psi(math.exp(-t)*g+math.sqrt(1-math.exp(-2*t))*zz)).sum()/(math.exp(-C*t)*psi(np.array(g))); mn=min(mn,r)
print('Section 7.4: least quotient e^{-tN}psi/(e^{-Ct}psi) = %.4f (must be >= 1)'%mn)
