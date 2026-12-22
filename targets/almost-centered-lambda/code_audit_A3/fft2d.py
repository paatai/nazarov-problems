# Curated by Paata Ivanisvili
# Test B: Proposition A, inequality by inequality, in the plane (FFT on a large torus) for several bodies K and rough functions f.
# K is normalized: covariance matrix of the uniform law = identity.  All suprema/averages are discretized; f >= 0 is supported in the middle of the torus.
import numpy as np
rng=np.random.default_rng(5)
N=256; Lx=32.0; h=Lx/N
ax=(np.arange(N)-N//2)*h; X,Y=np.meshgrid(ax,ax,indexing='ij')
k=2*np.pi*np.fft.fftfreq(N,d=h); KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX**2+KY**2
F=np.fft.fft2; iF=lambda a: np.real(np.fft.ifft2(a))
# vertices of symmetric polygons; exact Fourier transform of the uniform law by Monte Carlo-free formula: use many quadrature points in K
def body(name,m=220):
    g=(np.arange(m)+.5)/m*2-1; A,B=np.meshgrid(g,g,indexing='ij')
    if name=='square': ins=np.ones_like(A,bool)
    if name=='l1': ins=np.abs(A)+np.abs(B)<=1
    if name=='disc': ins=A**2+B**2<=1
    if name=='hexagon': ins=(np.abs(A)<=1)&(np.abs(A+B)<=1)&(np.abs(B)<=1)
    if name=='thin': ins=(np.abs(A)<=1)&(np.abs(B)<=1-0.98*np.abs(A))
    P=np.stack([A[ins],B[ins]],1); C=np.cov(P.T,bias=True); w,V=np.linalg.eigh(C); T=V@np.diag(w**-.5)@V.T
    return P@T.T
def sym(Pts,s):   # multiplier of A_s: quadrature with the points of K (covariance renormalized), real because K=-K
    q=Pts[rng.choice(len(Pts),size=min(len(Pts),3000),replace=False)]
    C=q.T@q/len(q); w,V=np.linalg.eigh(C); q=q@(V@np.diag(w**-.5)@V.T).T
    return np.real(np.exp(1j*np.outer(k,q[:,0]*s))@np.exp(1j*np.outer(q[:,1]*s,k)))/len(q)
def funcs():
    R=X**2+Y**2; f={}
    f['disc']=(R<9.0).astype(float); f['square']=((np.abs(X)<2.5)&(np.abs(Y)<2.5)).astype(float)
    f['noise']=(rng.random((N,N))<0.3)*((np.abs(X)<5)&(np.abs(Y)<5)); f['noise']=f['noise'].astype(float)
    f['power']=np.minimum(1,(R+1e-9)**-0.5)*(R<100)
    b=np.kron(rng.random((N//8,N//8))<0.35,np.ones((8,8))); c=np.kron(rng.random((N//2,N//2))<0.5,np.ones((2,2))); f['twoscale']=b*c*((np.abs(X)<6)&(np.abs(Y)<6))
    f['spikes']=np.zeros((N,N)); 
    for _ in range(25): i,j=rng.integers(90,166,2); f['spikes'][i:i+2,j:j+2]=rng.exponential()
    f['gauss']=np.exp(-R/6)
    return f
p=4; lam=0.5
print('p',p,'lambda',lam)
fs=funcs()
for name in ('square','l1','disc','hexagon','thin'):
    P=body(name)
    for fn,f in fs.items():
        fh=F(f); row=[]
        for eps in (0.1,0.3):
            J1=J2=D=0.0; w1=w2=0
            for tau in np.exp(np.linspace(np.log(0.15),np.log(40),12)):
                G=np.exp(-tau*K2/2); uh=fh*G; ux=iF(1j*KX*uh); uy=iF(1j*KY*uh); nb=np.sqrt(tau)*np.hypot(ux,uy)
                s=eps*np.sqrt(tau); m=sym(P,s); Au=uh*m; om=nb**(p-1)
                d1=(om*(iF(Au)-iF(uh))).sum()*h*h
                nn=np.maximum(np.hypot(ux,uy),1e-300); zx=lam*s*ux/nn; zy=lam*s*uy/nn
                # A_s u(x+z)-A_s u(x) by Taylor expansion of order 4 of the smooth function A_s u (z is much smaller than sqrt(tau))
                g1=iF(1j*KX*Au)*zx+iF(1j*KY*Au)*zy
                g2=iF(-KX*KX*Au)*zx*zx+2*iF(-KX*KY*Au)*zx*zy+iF(-KY*KY*Au)*zy*zy
                g3=iF(-1j*KX**3*Au)*zx**3+3*iF(-1j*KX**2*KY*Au)*zx**2*zy+3*iF(-1j*KX*KY**2*Au)*zx*zy**2+iF(-1j*KY**3*Au)*zy**3
                d2=(om*(g1+g2/2+g3/6)).sum()*h*h
                J1+=d1; J2+=d2; D+=(nb**p).sum()*h*h
            row.append('eps %.1f: J1/(eps^2 D)=%.2f J2/(lam eps D)=%.3f'%(eps,J1/(eps**2*D),J2/(lam*eps*D)))
        print('%-8s %-9s'%(name,fn),' | '.join(row),flush=True)
