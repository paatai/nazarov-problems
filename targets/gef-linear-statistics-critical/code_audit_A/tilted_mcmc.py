# Curated by Paata Ivanisvili
# Hostile audit A, evidence only. Metropolis (Crank-Nicolson proposals, which keep the law of the coefficients) for tilted laws of the GEF.
# Part 1: law R_s ~ exp(s int_D U-bar) dP, D = D(0,rho). Bulk mean of U-bar under R_s = p'(s); compare with
#         (4b) p'(s) <= log(1+pi s/2)/2 + gamma/2  and with the integral p(s) = int_0^s p'.
# Part 2: law ~ exp(theta r^2 nbar(r,h)) dP for h(x) = (1-|x|^2)_+^4. Localisation predicts
#         E_theta nbar -> P_+'(theta) = int (Lap h/2pi) p'(theta Lap h/2pi) dA.
import numpy as np, math, sys, time
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 5); gam=0.5772156649015329
def basis(R,dx,extra=4.5):
    n=int(math.ceil(R/dx)); x=(np.arange(-n,n)+.5)*dx; X,Y=np.meshgrid(x,x); z=(X+1j*Y).ravel(); z=z[np.abs(z)<R]
    N=int((R+extra)**2)+4; B=np.zeros((N,z.size),dtype=np.complex64); b=np.exp(-np.abs(z)**2/2).astype(complex); B[0]=b
    for k in range(1,N): b=b*z/math.sqrt(k); B[k]=b
    return z,B
cn=lambda *s: ((rng.standard_normal(s)+1j*rng.standard_normal(s))/math.sqrt(2)).astype(np.complex64)
def run(B,w,obs,s,M=32,steps=900,burn=300,ze=None):
    # target density exp(s * sum_j w_j Ubar(z_j)); obs = weights of the observable
    N=B.shape[0]; ze=cn(M,N) if ze is None else ze; U=np.log(np.abs(ze@B))+gam/2; I=U@w; beta=.3; acc=0; out=[]
    for t in range(steps):
        # update a random block of coefficients
        m=rng.random(N)<rng.choice([.1,.3,1.0]); b=beta*rng.choice([.3,1.,2.]); b=min(b,.95)
        new=ze.copy(); new[:,m]=math.sqrt(1-b*b)*ze[:,m]+b*cn(M,int(m.sum()))
        U2=np.log(np.abs(new@B))+gam/2; I2=U2@w; a=np.log(rng.random(M))<s*(I2-I)
        ze[a]=new[a]; U[a]=U2[a]; I[a]=I2[a]; acc+=a.mean()
        if t<burn and t%50==49: r=acc/50; beta=min(.6,max(.01,beta*(1.3 if r>.35 else .75 if r<.2 else 1))); acc=0
        if t>=burn and t%5==0: out.append(U@obs)
    o=np.array(out); return o.mean(),o.mean(axis=0).std()/math.sqrt(M),ze
part=sys.argv[1]; size=float(sys.argv[2])
if part=='p':
    rho=size; dx=.2; z,B=basis(rho,dx); w=np.full(z.size,dx*dx,dtype=np.float32); inn=np.abs(z)<rho-2.2; obs=(inn/inn.sum()).astype(np.float32)
    print(f'rho={rho} points={z.size} coefficients={B.shape[0]} inner points={inn.sum()}',flush=True)
    c2=math.pi*1.2020569/4
    for grid in ([-.15,-.3,-.45,-.55,-.61],[.25,.5,1.0]):
        ze=None; P=0; s0=0; d0=0
        for s in grid:
            t0=time.time(); d,e,ze=run(B,w,obs,s,ze=ze); P+=(s-s0)*(d+d0)/2; s0,d0=s,d
            bd=.5*math.log(1+math.pi*s/2)+gam/2 if s<0 else float('nan')
            print(f's={s:7.3f} p\'={d:8.4f} +- {e:.4f}  linear {c2*s:7.4f}  bound(4b) {bd:8.4f}  p={P:7.4f}  quadratic {c2*s*s/2:.4f}  trial<= {(1-(1+math.pi*s/2)+(1+math.pi*s/2)*math.log(1+math.pi*s/2))/math.pi:.4f}  [{time.time()-t0:.0f}s]',flush=True)
else:
    r=size; dx=.2 if r>3 else .1; z,B=basis(r,dx); q=np.abs(z/r)**2; g=16*(1-q)**2*(4*q-1); g-= g.sum()/g.size*0
    w=(g*dx*dx/(2*math.pi)).astype(np.float32); obs=(w/r**2).astype(np.float32)   # theta r^2 nbar = theta*sum w U ; nbar = sum w U/r^2
    print(f'r={r} points={z.size} coefficients={B.shape[0]}  int g={g.sum()*dx*dx/r**2:.4f} int g^2={(g**2).sum()*dx*dx/r**2:.3f} (68.93)',flush=True)
    for grid in ([.1,.17,.225],[-.4,-.8]):
        ze=None
        for th in grid:
            t0=time.time(); d,e,ze=run(B,w,obs,th,ze=ze); print(f'theta={th:6.3f} E_theta nbar={d:8.4f} +- {e:.4f}  gaussian {0.0239145*68.93*th:8.4f} [{time.time()-t0:.0f}s]',flush=True)
