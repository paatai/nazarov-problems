# Curated by Paata Ivanisvili
# Test of the identity of Section 6.5:
#   int_K h_{Pi (IK)^o} = 1 - (1/8) int_{S^2} A(u)^{-2} oint (Z'^2 - Z^2) dpsi du ,   Z = X_x R - (X_x A / A) R .
# Frames (x,u,w), w = x cross u; X_u: x' = -w ; X_x: u' = w .  Derivatives X_x by central differences, X_u by FFT.
import numpy as np
z,w=np.polynomial.legendre.leggauss(16); f=2*np.pi*np.arange(32)/32; Zz,F=np.meshgrid(z,f,indexing='ij'); s=np.sqrt(1-Zz**2)
U=np.stack([s*np.cos(F),s*np.sin(F),Zz],-1).reshape(-1,3); WU=np.repeat(w,32)*2*np.pi/32
def test(r,N=32,n=64,h=1e-3):
    e=np.where(np.abs(U[:,:1])<.6,np.array([1.,0,0]),np.array([0,1.,0])); a=np.cross(U,e); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(U,a)   # u x a = b
    psi=2*np.pi*np.arange(N)/N
    x=a[:,None]*np.cos(psi)[None,:,None]+b[:,None]*np.sin(psi)[None,:,None]; u=np.broadcast_to(U[:,None],x.shape); ww=np.cross(x,u)
    k=np.fft.fftfreq(n,1/n); sg=2*np.pi*np.arange(n)/n
    def RA(x,u,ww):              # orbit of X_u through the frame: x(s) = x cos s - w sin s
        c=r(x[...,None,:]*np.cos(sg)[:,None]-ww[...,None,:]*np.sin(sg)[:,None]); A=c.mean(-1)*np.pi
        ck=np.fft.fft(c,axis=-1)/n; kk=np.where(k==0,1,k); return np.where(k==0,0,ck/(1j*kk)).sum(-1).real,A
    R,A=RA(x,u,ww); up,um=u*np.cos(h)+ww*np.sin(h),u*np.cos(h)-ww*np.sin(h)
    Rp,Ap=RA(x,up,np.cross(x,up)); Rm,Am=RA(x,um,np.cross(x,um)); P=(Rp-Rm)/(2*h); aa=(Ap-Am)/(2*h)
    Zf=P-aa/A*R; kN=np.fft.fftfreq(N,1/N); Zk=np.fft.fft(Zf,axis=1)/N; q=2*np.pi*((kN**2-1)*np.abs(Zk)**2).sum(1)
    right=1-(WU*q/A[:,0]**2).sum()/8
    left=(WU*(2*np.pi/N)*((r(x)**2*(1/A**2-aa**2/A**4)).sum(1))).sum()/8
    print('left',left,' right',right,' min over u of oint(Z\'^2-Z^2)',q.min())
test(lambda x:1+0*x[...,0])
test(lambda x:1/(x[...,0]**2+.6*x[...,1]**2+1.5*x[...,2]**2))
test(lambda x:1+.5*x[...,0]**4+.3*x[...,1]**2*x[...,2]**2+.2*x[...,0]*x[...,1])
test(lambda x:(x[...,0]**4+x[...,1]**4+x[...,2]**4)**-.5)
test(lambda x:1+.8*x[...,0]**6-.4*x[...,1]*x[...,2]**3)
