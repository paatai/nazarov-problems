# Curated by Paata Ivanisvili
# Paper audit v3_1: the steady state of Lemma 4.1, computed with own code (evidence only).  Lambda psi = lam_e*mu*f(psi) - b*sigma on
# (R/(8pi/3)) x (R/4pi).  Checks: residual, size of psi^e / b, strain lambda_0, axis velocity V(y), (4.7), f(psi)=0 near the grid.
import numpy as np
a,lam=0.75,1.25
def grid(Nx,Ny):
    global x,y,X,Y,kx,ky,R,e,sg,ne
    x=np.arange(Nx)*(2*np.pi/a)/Nx; y=np.arange(Ny)*(4*np.pi)/Ny; X,Y=np.meshgrid(x,y,indexing='ij')
    kx=np.fft.fftfreq(Nx,1/Nx)*a; ky=np.fft.fftfreq(Ny,1/Ny)/2; R=np.hypot(kx[:,None],ky[None,:])
    e=np.sin(a*X)*np.sin(Y); sg=np.sign(np.round(np.sin(Y/2),14)); ne=(e**2).mean()
F,Fi=np.fft.fft2,lambda h:np.fft.ifft2(h).real
def run(s,b,it=4000,w=0.35):
    f=lambda r:np.sign(r)*np.maximum(np.abs(r)-s,0); g=lambda r:r-f(r); ph=np.zeros_like(e); mu=1.0; best=None
    for k in range(it):
        ps=e+ph; G=g(ps); mu=1/(1-(G*e).mean()/ne); rhs=lam*mu*(G-(G*e).mean()/ne*e)+b*sg; h=F(rhs); D=R-lam*mu; m=np.abs(R-lam)<1e-9; D[m]=1; h=-h/D; h[m]=0; h[0,0]=0
        new=Fi(h); new-=(new*e).mean()/ne*e; d=np.abs(new-ph).max(); ph=(1-w)*ph+w*new
        if d<1e-12: break
    ps=e+ph; res=Fi(F(ps)*R)-lam*mu*f(ps)+b*sg; return ps,mu,f,d,k,np.sqrt((res**2).mean())
for s,b,n in ((0.04,0.002,1),(0.02,0.002,1),(0.01,0.002,2),(0.01,0.0005,2),(0.005,0.0005,3),(0.0025,0.0005,4)):
    grid(768*n,1152*n)
    ps,mu,f,d,k,res=run(s,b); fl=np.roll(ps[::-1],1,axis=0); pe,po=(ps+fl)/2,(ps-fl)/2
    h=F(po); dxdy=Fi(h*(1j*kx[:,None])*(1j*ky[None,:])); l0=dxdy[0,0]; V=-Fi(h*(1j*kx[:,None]))[0]; j=(y>0.05)&(y<np.pi-0.05); q=-V[j]/(l0*np.sin(y[j]))
    d1=np.abs((x+np.pi/a/2)%(np.pi/a)-np.pi/a/2)[:,None]; dy=np.abs((y+np.pi/2)%np.pi-np.pi/2)[None,:]; near=((d1<=s/2)|(dy<=s/2)); m=((d1<0.2)|(dy<0.2))&(d1*dy>1e-9); rat=np.abs(po)[m]/(d1*dy)[m]
    print('s=%.3f b=%.4f: steps %d change %.1e residual(rms) %.1e mu-1=%.4f |phi|/s=%.2f |psi^e|/b=%.2f lambda_0=%.4f (a=0.75)  -V/(l0 sin y) in [%.4f,%.4f]  |psi^o|/(d1 d) in [%.3f,%.3f]  max|f(psi)| at distance <= s/2 %.1e   (a-lambda_0)/s^(1/2)=%.2f'%(s,b,k,d,res,mu-1,np.abs(ps-e).max()/s,np.abs(pe).max()/b,l0,q.min(),q.max(),rat.min(),rat.max(),np.abs(f(ps))[near].max(),(a-l0)/s**.5))
