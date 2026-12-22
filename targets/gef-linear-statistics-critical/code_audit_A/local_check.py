# Curated by Paata Ivanisvili
# Hostile audit A, evidence only: localisation formula.  Law ~ exp(theta r^2 nbar(r,h)) dP, h(x)=(1-|x|^2)_+^4 (radial, C^3).
# Prediction (Theorem 2 / (9.1)): E_theta nbar -> P'(theta)= int (Lap h/2pi) p'(theta Lap h/2pi) dA.  Moves on contiguous blocks of coefficients
# (Crank-Nicolson and scaling); two starts: P itself, and a profile |zeta_k|^2 -> tau_k = 1+ (theta/4) Lap h(sqrt(k)/r) (local scaling identity).
import numpy as np, math, sys, time
seed=int(sys.argv[1]); r=float(sys.argv[2]); TH=[float(x) for x in sys.argv[3].split(',')]; steps=int(sys.argv[4]); rng=np.random.default_rng(seed); gam=0.5772156649015329
dx=.2; n=int(math.ceil(r/dx)); x=(np.arange(-n,n)+.5)*dx; X,Y=np.meshgrid(x,x); z=(X+1j*Y).ravel(); z=z[np.abs(z)<r]
N=int((r+4.5)**2)+4; B=np.zeros((N,z.size),dtype=np.complex64); b=np.exp(-np.abs(z)**2/2).astype(complex); B[0]=b
for k in range(1,N): b=b*z/math.sqrt(k); B[k]=b
lap=lambda q: np.where(q<1,16*(1-q)**2*(4*q-1),0.); w=(lap(np.abs(z/r)**2)*dx*dx/(2*math.pi)).astype(np.float32); M=20
cn=lambda *s: ((rng.standard_normal(s)+1j*rng.standard_normal(s))/math.sqrt(2)).astype(np.complex64)
print(f'r={r} points={z.size} coefficients={N} chains={M} steps={steps} seed={seed}',flush=True)
for th in TH:
    t0=time.time(); ze=cn(M,N); half=M//2; tau=np.maximum(.03,1+th/4*lap(np.arange(N)/r**2)); ze[half:]*=np.sqrt(tau).astype(np.float32)
    F=ze@B; I=np.log(np.abs(F))@w; rec=[]; beta=.2; acc=0; cnt=0
    for t in range(steps):
        L=int(rng.choice([3,8,20,N])); a0=int(rng.integers(-L//2,N)); lo,hi=max(0,a0),min(N,a0+L)
        if hi<=lo: continue
        if t%2:
            u=rng.normal(0,.6/math.sqrt(hi-lo),M); lam=np.exp(u); dF=((lam-1)[:,None]*(ze[:,lo:hi]@B[lo:hi])).astype(np.complex64); F2=F+dF
            I2=np.log(np.abs(F2))@w; q=(np.abs(ze[:,lo:hi])**2).sum(1); a=np.log(rng.random(M))<2*(hi-lo)*u-(lam**2-1)*q+th*(I2-I)
            ze[a,lo:hi]*=lam[a,None].astype(np.float32)
        else:
            c=min(.98,beta*rng.choice([.5,1.,2.])*math.sqrt(12/min(hi-lo,40))); new=math.sqrt(1-c*c)*ze[:,lo:hi]+c*cn(M,hi-lo); F2=F+((new-ze[:,lo:hi])@B[lo:hi]).astype(np.complex64)
            I2=np.log(np.abs(F2))@w; a=np.log(rng.random(M))<th*(I2-I); ze[a,lo:hi]=new[a].astype(np.complex64); acc+=a.mean(); cnt+=1
            if t<steps//4 and cnt==40: q=acc/cnt; beta=min(.9,max(.02,beta*(1.25 if q>.4 else .8 if q<.25 else 1))); acc=cnt=0
        F[a]=F2[a]; I[a]=I2[a]
        if t%150==0: F=ze@B; I=np.log(np.abs(F))@w
        if t>=steps//4 and t%8==0: rec.append(I/r**2)
    R=np.array(rec); print(f'theta={th:6.3f} E nbar={R.mean():8.4f}+-{R.mean(0).std(ddof=1)/math.sqrt(M):.4f} (starts {R[:,:half].mean():.4f} {R[:,half:].mean():.4f}; first/second half of the run {R[:len(R)//2].mean():.4f} {R[len(R)//2:].mean():.4f}) [{time.time()-t0:.0f}s]',flush=True)
