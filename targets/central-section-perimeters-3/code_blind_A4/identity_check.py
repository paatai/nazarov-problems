"""Floating-point test of the reduction (not used in the proof): for a smooth symmetric convex body with non-constant perimeters
   int_S F dsigma = -int Lap_u per * R^{-1}w du + lam1 int (per-2 pi) R^{-1}w du,   w=rho-1,
where F is assembled from the certificate exactly as in Section 4, with A_theta(phi) computed by quadrature from the body itself. Every term of the certificate is also tested alone (its integral must vanish)."""
import numpy as np, sys
from scipy.special import sph_harm_y, eval_legendre
PI=np.pi
V=np.array([[1,.2,0],[0,1,.3],[.4,0,1],[.5,.6,-.4]])*1.02
def body(X):                                   # N=(0.6|x|^4+sum <x,v>^4)^(1/4), gradient, Hessian
    q=X@V.T; r2=(X*X).sum(1); S=.6*r2**2+(q**4).sum(1); dS=2.4*r2[:,None]*X+4*(q**3)@V; H=2.4*(r2[:,None,None]*np.eye(3)+2*X[:,:,None]*X[:,None,:])+12*np.einsum('ij,jk,jl->ikl',q*q,V,V)
    return S**.25,dS/(4*S[:,None]**.75),H/(4*S[:,None,None]**.75)-3/16*np.einsum('ik,il->ikl',dS,dS)/S[:,None,None]**1.75
nz,L,nt=40,36,160
z,g=np.polynomial.legendre.leggauss(nz); M=2*nz; ph=(np.arange(M)+.5)*2*PI/M; k=z>0; z,g=z[k],2*g[k]; th=np.arccos(z)
X=np.stack([np.outer(np.sin(th),np.cos(ph)).ravel(),np.outer(np.sin(th),np.sin(ph)).ravel(),np.repeat(z,M)],1); W=np.repeat(g,M)*2*PI/M; T,P=np.repeat(th,M),np.tile(ph,len(z)); Y=[];d=[]
for l in range(0,L+1,2):
    for q in range(l+1):
        y=sph_harm_y(l,q,T,P); Y+=[y.real] if q==0 else [2**.5*y.real,2**.5*y.imag]; d+=[l]*(1 if q==0 else 2)
Y=np.array(Y).T; d=np.array(d); R=2*PI*eval_legendre(d,0.)
a=np.where(np.abs(X[:,:1])<.9,[[1.,0,0]],[[0,1.,0]]); e=np.cross(X,a); e/=np.linalg.norm(e,axis=1)[:,None]; f=np.cross(X,e); t=(np.arange(nt)+.5)*PI/nt
C=np.cos(t)[None,:,None]*e[:,None]+np.sin(t)[None,:,None]*f[:,None]; Tn=-np.sin(t)[None,:,None]*e[:,None]+np.cos(t)[None,:,None]*f[:,None]
n,D,_=body(C.reshape(-1,3)); n=n.reshape(C.shape[:2]); q=(D.reshape(C.shape)*Tn).sum(2); per=(np.hypot(n,q)/n**2).sum(1)*2*PI/nt
N_,D_,H_=body(X); rho=1/N_; w=rho-1; cw=Y.T@(W*w); cp=Y.T@(W*per); lam=-d*(d+1.); etac=cw/R; LAP=(lam*cp*etac).sum(); PER=(cp*etac).sum()-2*PI*(W*w).sum()/(2*PI)
gN=D_-N_[:,None]*X; v=-gN/N_[:,None]; XX=(v*v).sum(1); e1=v/np.sqrt(XX)[:,None]; e2=np.cross(X,e1); Q=H_/N_[:,None,None]; Qee=np.einsum('ik,ikl,il->i',e1,Q,e1); Q22=np.einsum('ik,ikl,il->i',e2,Q,e2); Qex=np.einsum('ik,ikl,il->i',e1,Q,e2); dQ=Qee*Q22-Qex**2
NP=64; phi=np.arange(NP)*PI/NP; c,s=np.cos(phi),np.sin(phi); gr,gw=np.polynomial.legendre.leggauss(60); r=(gr+1)*PI/4; gw=gw*PI/4; A=np.zeros((len(X),NP))
for sg in (1,-1):
    for m in range(NP):
        dirn=c[m]*e1+s[m]*e2; Pt=np.cos(r)[None,:,None]*X[:,None]+sg*np.sin(r)[None,:,None]*dirn[:,None]; A[:,m]+=((1/body(Pt.reshape(-1,3))[0].reshape(len(X),-1)-rho[:,None])/np.sin(r)*gw).sum(1)
jj=np.abs(np.fft.fftfreq(NP,1/NP)); J=lambda h: np.fft.ifft(np.fft.fft(h,axis=1)*jj,axis=1).real/(2*PI)
pair=lambda h: h.mean(1)*w+(J(h)*A).sum(1)*2*PI/NP    # int over S_theta of (R^{-1}w) h
x=np.sqrt(XX)[:,None]; q=x*c; p=-x*s; Z=1+q*q; ro=rho[:,None]; Qtt=Qee[:,None]*c*c+2*Qex[:,None]*c*s+Q22[:,None]*s*s; Quu=Qee[:,None]*s*s-2*Qex[:,None]*c*s+Q22[:,None]*c*c; Qtu=-Qee[:,None]*c*s+Qex[:,None]*(c*c-s*s)+Q22[:,None]*c*s; dq=dQ[:,None]
tot=pair(-ro*(Z**.5-Z**-1.5*dq+3*p*p*Qtt*Z**-2.5)); print('E2 : pairing with -Lap per %.8f, spectral %.8f'%((W*tot).sum(),-LAP))
def loc(Phi=None,Psi=None):                    # functions of (w,X) with y- and X-derivatives (y=log rho)
    r_=0
    if Phi: F,Fy,FX=Phi; r_=r_+Fy*XX+2*FX*(XX+XX**2-XX*Qee)+F*(2+XX-Qee-Q22)
    if Psi: F,Fy,FX=Psi; r_=r_+(2*F+2*XX*FX)*(1+XX-Qee-(1+XX)*Q22+dQ)-F*XX+Fy*XX*(1-Q22)
    return r_
mono=lambda i:(w**i, i*w**(i-1.)*rho if i else 0*w); zero=0*w
def fs(i,co=1.):                               # function f(rho)=co w^i in the identity (6.5) together with Psi=-w f
    fv,f1=mono(i); f2=((i*(i-1)*w**(i-2.) if i>1 else 0*w)*rho+(i*w**(i-1.) if i else 0*w))*rho; F,F1,F2=fv[:,None],f1[:,None],f2[:,None]
    kf=2*F*(-Z+Z*Quu+(1+p*p)*Qtt-2*q*p*Qtu-dq)+F2*q*q*p*p+4*F1*q*p*(q*p-Qtu)-F1*q*q*(1+p*p-Quu)+2*F*q*q
    G,Gy=mono(i+1); return fv*XX*(rho*(1-Q22)+w)-pair(kf)+loc(Psi=(-G,-Gy,zero))
def GG(i,k,kind):
    a,a1=(u[:,None] for u in mono(i)); tt=q*q/Z
    if kind=='G': g=q*tt**k; gq=tt**k*(1+2*k/Z); gp=0*q
    else: m=k+1; g=q*p*p*Z**-m; gq=p*p*(Z**-m-2*m*q*q*Z**(-m-1.)); gp=2*q*p*Z**-m
    return pair(a1*g*q+a*gq*(Z-Qtt)+a*gp*(q*p-Qtu))
u=XX/(1+XX); up=1/(1+XX)**2; F,Fy=mono(1); F2,F2y=mono(2); tot=tot+loc(Phi=(F+F2,Fy+F2y,zero),Psi=(-(F+F2)/2,-(Fy+F2y)/2,zero)); worst=0; lam1=0
for line in open(sys.argv[1] if len(sys.argv)>1 else 'certificate.txt'):
    if line[0]=='#': continue
    nm,i,k,co=line.split(); i,k,co=int(i),int(k),float(co)
    if nm=='lam1': lam1=co; T_=pair(ro*Z**.5)-w; print('E1 : pairing with per-2pi %.8f, spectral %.8f'%((W*T_).sum(),PER)); tot=tot+co*T_; continue
    if nm=='fs': T_=fs(i)
    elif nm in 'GH': T_=GG(i,k,nm)
    elif nm=='kd': F,Fy=mono(i+2); T_=loc(Phi=(-F,-Fy,zero),Psi=(F/2,Fy/2,zero))
    elif nm=='kc': F,Fy=mono(i+2); T_=loc(Phi=(-F,-Fy,zero))
    else: F,Fy=mono(i); trip=(F*u**k,Fy*u**k,F*k*u**(k-1)*up); T_=loc(Phi=trip) if nm=='Phi' else loc(Psi=trip)
    worst=max(worst,abs((W*T_).sum())/(W*np.abs(T_)).sum()); tot=tot+co*T_
print('free identities: largest |integral|/integral of |.| = %.1e'%worst); print('total: int F = %.8f, expected %.8f'%((W*tot).sum(),-LAP+lam1*PER)); print('max X %.3f, rho from %.3f to %.3f, relative variation of per %.3f'%(XX.max(),rho.min(),rho.max(),(per.max()-per.min())/per.mean()))
