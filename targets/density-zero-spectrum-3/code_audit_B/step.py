# Checks for the second proof (blind_reconstruction_A.md): kernel, one step, count of intervals, bookkeeping of the tree, growth. Own code.
import numpy as np, itertools, math
rng=np.random.default_rng(3)
def f(u): return np.where(u>0,np.exp(-1/np.where(u>0,u,1)),0.)
def eta(u): return f(u)/(f(u)+f(1-u))
zeta=lambda x: eta(2-np.abs(x))
# 1. kernel (2.3),(2.4)
worst=[0,0,0]
for eps in (1,.5,.2,.05,.01):
    for M in (3,5,8,13,30):
        for L in (math.ceil(2*np.pi/eps),2*math.ceil(2*np.pi/eps)+1):
            n=2**int(np.ceil(np.log2(16*L*M))); x=2*np.pi*np.arange(n)/n; x=np.where(x>np.pi,x-2*np.pi,x)
            with np.errstate(all='ignore'): D=np.where(x==0,1,np.sin(L*x/2)/(L*np.sin(x/2)))
            beta=np.mean(D**(2*M)); V=D**(2*M)/beta; assert abs(D[0]-1)<1e-12
            worst[0]=max(worst[0],1/beta/(2*np.pi*L*np.sqrt(M)))
            Vh=np.fft.fft(V)/n; k=np.fft.fftfreq(n,1/n); assert np.max(np.abs(Vh[np.abs(k)>(L-1)*M]))<1e-12*L*M
            for d in range(0,7):
                Vd=np.real(np.fft.ifft(Vh*(1j*k)**d)*n); b=2*np.pi*L*np.sqrt(M)*(2*M*L)**d
                worst[1]=max(worst[1],np.max(np.abs(Vd))/b)
                if d<=2 and M<=13: worst[2]=max(worst[2],np.max(np.abs(Vd[np.abs(x)>=eps]))/(b*2.**(d-2*M)))
print("1. sup V/(2 pi L sqrt M) <= %.3f; |V^(d)|/bound <= %.3f; the same for |x|>=eps (d<=2) <= %.3f"%tuple(worst))
# 2. number of intervals and measure of {b != 0} for lambda>=1: k with |2 pi k/lam| < 2T+2eps/lam
w=0
for _ in range(200000):
    T=3*10**rng.uniform(0,3); et=min(1,(3/T)**4*10**rng.uniform(0,2)); ep=et/8/T; lam=1+10**rng.uniform(-6,5)*(rng.random()<.9)
    N=2*math.floor((2*T*lam+2*ep)/(2*np.pi)*(1-1e-15))+1; w=max(w,N*4*ep/lam/et)
print("2. measure of {b != 0} <= %.3f eta in 200000 random cases, lambda>=1, T>=3"%w)
# 3. identity (3.2) for one parameter set, truncated series
xi=np.linspace(-3.1,3.1,6201); k1=eta((3-np.abs(xi))/2); h=xi[1]-xi[0]
psi=lambda t: (np.cos(np.outer(np.ravel(t),xi))@k1*h/2/np.pi).reshape(np.shape(t))
T=9.; ep=.05; L=math.ceil(2*np.pi/ep); M=9; n=2**17; x=2*np.pi*np.arange(n)/n; x=np.where(x>np.pi,x-2*np.pi,x)
with np.errstate(all='ignore'): D=np.where(x==0,1,np.sin(L*x/2)/(L*np.sin(x/2)))
beta=np.mean(D**(2*M)); V=D**(2*M)/beta; th=zeta(x/ep); Gh=np.fft.fft(V*th)/n; Hh=np.fft.fft(V*(1-th))/n; k=np.fft.fftfreq(n,1/n).astype(int)
tg=np.linspace(-120,120,24001); u=psi(tg)*(1-zeta(tg/T)); dt=tg[1]-tg[0]
z=np.linspace(-1,1,401)[:-1]; kap=eta(1-np.abs(z)); J=np.arange(-60,61); ms=np.arange(-9,10); c=np.zeros((J.size,ms.size),complex)
for a,m in enumerate(ms):
    uh=np.exp(-1j*np.outer(m+z,tg))@u*dt; c[:,a]=np.exp(1j*np.outer(J,z))@(uh*kap)*(z[1]-z[0])/2/np.pi
def Gp(y,co): sel=np.argsort(-np.abs(co))[:40000]; return np.exp(1j*np.outer(y,k[sel]))@co[sel]
for lam in (1.,1.37,53.2,4001.7):
    t=rng.uniform(-25,25,300); t[:60]=(2*np.pi*rng.integers(-3,4,60)+rng.uniform(-3*ep,3*ep,60))/lam
    y=np.mod(lam*t+np.pi,2*np.pi)-np.pi; Dy=np.sin(L*y/2)/(L*np.sin(y/2)); Vy=Dy**(2*M)/beta
    b=psi(t)*zeta(t/T)*Vy*zeta(y/ep)
    rem=np.einsum('jm,xj,xm->x',c,psi(t[:,None]-J[None,:]),np.exp(1j*np.outer(t,ms)))*Gp(lam*t,Gh)+psi(t)*Gp(lam*t,Hh)
    print(f"3. lambda={lam}: max |psi V(lam t) - b - sum gamma_q ...| = {np.max(np.abs(psi(t)*Vy-b-rem)):.1e}  (sup V = {1/beta:.0f}, max of the remainder {np.max(np.abs(rem)):.1e})")
# 4. order of the tree and the sets A_N of (5.1), with Z^3 replaced by coordinates of size <=2 and length <=3
Zq=[q for q in itertools.product(range(-2,3),repeat=3) if sum(map(abs,q))<=2]
P=[()]+[(a,) for a in Zq]+[(a,b) for a in Zq for b in Zq]
sig=lambda p: len(p)+sum(abs(v) for q in p for v in q)
P.sort(key=sig); pos={p:i for i,p in enumerate(P)}
assert all(pos[p[:-1]]<pos[p] for p in P if p)
A={()}; ok=True
for N in range(1,400):
    p=P[N-1]; ok&=p in A; A=(A-{p})|{p+(q,) for q in Zq}
    if N in (1,2,17,399): ok&= A=={P[i]+(q,) for i in range(N) for q in Zq}-set(P[:N])
print("4. parents stand before children; p_N lies in A_{N-1} and A_N has the stated form for N<400:",ok)
# 5. Theorem 1' for a sample omega, random degrees K_i, frequencies chosen as in (4.3) with rho_i (exact integers)
om=lambda R: 4*math.pi*(3+math.log2(1+R)**.5)
K=[int(v) for v in rng.integers(1,6,8)]; pts=[7]; npt=1; rho=[]
for i,Ki in enumerate(K):
    npt+=2*Ki; r=i+1
    while om(r//2)<4*math.pi*(npt+1): r*=2
    rho.append(r); mu=int(rng.integers(-10**3,10**3)) if i else 7
    lam=abs(mu)+max(map(abs,pts))+8+r; pts+=[mu+s*k*lam for k in range(1,Ki+1) for s in (1,-1)]
pts.sort(); bad=0; top=math.log2(pts[-1]-pts[0])+1; w_=lambda e: int(2**(e-int(e))*2**40)<<int(e)>>40
for e in np.linspace(math.log2(rho[0])-1,top,400):
    R=w_(e)+1; j=0; best=0
    for i in range(len(pts)):
        while pts[i]-pts[j]>=2*R+7: j+=1             # 2R+2pi, rounded up
        best=max(best,i-j+1)
    bad=max(bad,2*math.pi*best/(om(R)/2))
print("5. sup over all windows of |Q cap W| / (omega(R)/2), R>=rho_1/2, for %d points up to 2^%d: %.3f"%(len(pts),top-1,bad))
