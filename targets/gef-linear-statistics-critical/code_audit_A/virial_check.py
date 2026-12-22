# Curated by Paata Ivanisvili
# Hostile audit A, evidence only: test of the scaling identity behind Theorem 4(b).
# Under R_s ~ exp(s int_D U-bar) dP the scaling argument gives, in the bulk of a large disc D,  E|F^|^2 = tau := 1+pi s/2,
# hence by Jensen p'(s) = E U-bar <= log(tau)/2+gamma/2.  Moves: Crank-Nicolson on random blocks, and scaling of the first n1 coefficients.
import numpy as np, math, sys, time
sys.argv+=['']*4; seed=int(sys.argv[1] or 7); rho=float(sys.argv[2] or 4.5); S=[float(x) for x in (sys.argv[3] or '-0.3,-0.5,-0.6,0.5').split(',')]; steps=int(sys.argv[4] or 3000)
rng=np.random.default_rng(seed); gam=0.5772156649015329; dx=.2
n=int(math.ceil(rho/dx)); x=(np.arange(-n,n)+.5)*dx; X,Y=np.meshgrid(x,x); z=(X+1j*Y).ravel(); z=z[np.abs(z)<rho]
N=int((rho+4.5)**2)+4; B=np.zeros((N,z.size),dtype=np.complex64); b=np.exp(-np.abs(z)**2/2).astype(complex); B[0]=b
for k in range(1,N): b=b*z/math.sqrt(k); B[k]=b
inn=np.abs(z)<rho-2.2; da=dx*dx; M=24
cn=lambda *s: ((rng.standard_normal(s)+1j*rng.standard_normal(s))/math.sqrt(2)).astype(np.complex64)
print(f'rho={rho} points={z.size} coefficients={N} bulk points={inn.sum()} chains={M} steps={steps} seed={seed}',flush=True)
for s in S:
    tau=1+math.pi*s/2; t0=time.time()
    ze=cn(M,N); half=M//2; prof=1/(1+np.exp((np.arange(N)-rho**2)/3.0)); ze[half:]*=(1+(math.sqrt(tau)*(.5 if s<0 else 1.3)-1)*prof).astype(np.float32)   # second half starts too deep / too high
    F=ze@B; I=(np.log(np.abs(F))+gam/2).sum(1)*da; beta=.15; acc=0; rec=[]
    for t in range(steps):
        if t%3==2:
            n1=int(rng.integers(4,int(2.2*rho**2))); u=rng.normal(0,.08 if t%2 else .25,M); lam=np.exp(u); Fl=ze[:,:n1]@B[:n1]; F2=F+((lam-1)[:,None]*Fl).astype(np.complex64)
            I2=(np.log(np.abs(F2))+gam/2).sum(1)*da; q=(np.abs(ze[:,:n1])**2).sum(1); a=np.log(rng.random(M))<2*n1*u-(lam**2-1)*q+s*(I2-I)
            ze[a,:n1]*=lam[a,None].astype(np.float32); F[a]=F2[a]; I[a]=I2[a]
        else:
            m=rng.random(N)<rng.choice([.08,.25,1.0]); c=min(.95,beta*rng.choice([.3,1.,2.5])); new=ze.copy(); new[:,m]=math.sqrt(1-c*c)*ze[:,m]+c*cn(M,int(m.sum()))
            F2=new@B; I2=(np.log(np.abs(F2))+gam/2).sum(1)*da; a=np.log(rng.random(M))<s*(I2-I); ze[a]=new[a]; F[a]=F2[a]; I[a]=I2[a]; acc+=a.mean()
            if t<steps//4 and t%60==58: r=acc/40; beta=min(.6,max(.01,beta*(1.3 if r>.35 else .75 if r<.2 else 1))); acc=0
        if t%200==0: F=ze@B; I=(np.log(np.abs(F))+gam/2).sum(1)*da
        if t>=steps//4 and t%6==0: f=np.abs(F[:,inn]); rec.append(np.stack([(np.log(f)+gam/2).mean(1),(f*f).mean(1)]))
    r=np.array(rec); h=[r[:,:,:half],r[:,:,half:]]; m=r.mean((0,2)); e=r.mean(0).std(1)/math.sqrt(M)
    print(f's={s:6.3f} tau={tau:.4f}  bulk E|F^|^2={m[1]:.4f}+-{e[1]:.4f} (halves {h[0][:,1].mean():.4f} {h[1][:,1].mean():.4f})   p\'={m[0]:.4f}+-{e[0]:.4f} (halves {h[0][:,0].mean():.4f} {h[1][:,0].mean():.4f})  bound(4b)={.5*math.log(tau)+gam/2:.4f}  gaussian value {.5*math.log(tau):.4f} [{time.time()-t0:.0f}s]',flush=True)
