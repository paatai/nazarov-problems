# Curated by Paata Ivanisvili
# numerical check of all identities, and end-to-end check of the reduced formulas (exact for every smooth even y): families base, E0, U_G, R_h, A, B
import numpy as np
rng=np.random.default_rng(3)
# y(x)=F(x) polynomial of even degree: sum c_j (a_j.x)^{d_j}
A_=rng.normal(size=(7,3)); A_/=np.linalg.norm(A_,axis=1)[:,None]; d_=np.array([2,2,4,4,6,6,4]); c_=np.array([.12,-.15,.10,-.12,.08,-.07,.05])*1.3
def F0(x): s=x@A_.T; return (c_*s**d_).sum(-1)
def F1(x): s=x@A_.T; return (c_*d_*s**(d_-1))@A_
def F2(x): s=x@A_.T; return np.einsum('...j,ja,jb->...ab',c_*d_*(d_-1)*s**(d_-2),A_,A_)
AP=1.0; wf=lambda y:(np.exp(AP*y)-1)/AP; w1=lambda y:np.exp(AP*y)
nt,nf=30,60; zt,wt=np.polynomial.legendre.leggauss(nt); f=np.arange(nf)*2*np.pi/nf
Z_,F_=np.meshgrid(zt,f,indexing='ij'); Wq=(np.repeat(wt[:,None],nf,1)*2*np.pi/nf).ravel()/(4*np.pi); sn=np.sqrt(1-Z_**2)
U=np.stack([sn*np.cos(F_),sn*np.sin(F_),Z_],-1).reshape(-1,3)
y=F0(U); g=F1(U); xg=(g*U).sum(1); v=g-xg[:,None]*U; X=(v**2).sum(1); nv=np.sqrt(X); e1=v/nv[:,None]; e2=np.cross(U,e1)
H=F2(U); h=lambda a,b:np.einsum('ij,ijk,ik->i',a,H,b)-xg*(a*b).sum(1)
H11,H22,H12=h(e1,e1),h(e2,e2),h(e1,e2); Q11=1+X-H11; Q22=1-H22; Q12=-H12; det=Q11*Q22-Q12**2; rho=np.exp(y); w=wf(y)
N=48; ps=(np.arange(N)+.5)*np.pi/N; c=np.cos(ps)[None]; s=np.sin(ps)[None]
Mop=sum(m*2/N*np.cos(2*m*(ps[:,None]-ps[None,:])) for m in range(1,N//2))
# A_theta(phi), phi measured from e1
nr=40; xr,wr=np.polynomial.legendre.leggauss(nr); r=(xr+1)*np.pi/4; wr=wr*np.pi/4
Ath=np.zeros((len(U),N))
for k in range(N):
    e=np.cos(ps[k])*e1+np.sin(ps[k])*e2
    for sg in (1,-1):
        P=np.cos(r)[None,:,None]*U[:,None,:]+sg*np.sin(r)[None,:,None]*e[:,None,:]; Ath[:,k]+=((wf(F0(P))-w[:,None])/np.sin(r)*wr).sum(1)
avg=lambda q:(Wq*q).sum()
def pair(Z):   # Z array (points, psi): avg over theta of int_{C_theta} Z k du = Z_0 w + (1/pi) int A * (1/2)|d| Z
    zt_=Z@Mop.T; return avg(Z.mean(1)*w)+avg((Ath*zt_).sum(1)*np.pi/N/np.pi)
X_=X[:,None]; xi=nv[:,None]*c; R=rho[:,None]; Y=y[:,None]; q11,q22,q12,dt=(a[:,None] for a in (Q11,Q22,Q12,det)); C1=(1+xi**2)**-.5; C3=C1**3
Qtt=c*c*q11+s*s*q22+2*c*s*q12; Qt2=c*q12+s*q22
# k=R^{-1} w by projection on Legendre kernels
from numpy.polynomial import legendre as Lg
L=26; G=np.clip(U@U.T,-1,1); kf=np.zeros(len(U)); wl=np.zeros(len(U)); dk=np.zeros(len(U)); Pm=np.ones_like(G); Pl=G.copy(); P0=1.; 
def addl(l,P):
    global kf,wl,dk
    pl=(2*l+1)*(P@(Wq*w)); lam=2*np.pi*Lg.legval(0.,[0]*l+[1]); kf+=pl/lam; wl+=pl; dk+=-l*(l+1)*pl/lam
addl(0,Pm)
for l in range(2,L+1):
    Pn=((2*l-1)*G*Pl-(l-1)*Pm)/l; Pm,Pl=Pl,Pn
    if l%2==0: addl(l,Pn)
print('harmonic truncation error of w:',abs(wl-w).max())
tt=(np.arange(96)+.5)*2*np.pi/96; b1=np.stack([-np.sin(F_),np.cos(F_),0*F_],-1).reshape(-1,3); b2=np.cross(U,b1)
P=np.cos(tt)[None,:,None]*b1[:,None,:]+np.sin(tt)[None,:,None]*b2[:,None,:]; T=-np.sin(tt)[None,:,None]*b1[:,None,:]+np.cos(tt)[None,:,None]*b2[:,None,:]
per=(np.exp(F0(P))*np.sqrt(1+(F1(P)*T).sum(-1)**2)).sum(1)*2*np.pi/96
print('X max',X.max(),'range y',y.min(),y.max())
import a4_lib as cert2
_TEST=1
print('base :',pair(R*(C3*dt-C1*X_*s*s-2*C3*X_*0-2*C3*nv[:,None]**2*s*Qt2)),'=',avg((per*(kf-dk))))
print('E0   :',pair(R/C1),'=',avg(per*kf))
for (gt,g_y,gam,gamx,nm) in [(1+.3*Y,.3+0*Y,xi**3/(1+xi**2),(3*xi**2*(1+xi**2)-2*xi**4)/(1+xi**2)**2,'xi^3/(1+xi^2)'),(np.exp(Y),np.exp(Y),xi**5,5*xi**4,'e^y xi^5')]:
    print('U_G  :',nm,pair(g_y*gam*xi+gt*gamx*(1+xi**2-Qtt)),'= 0')
for (hh,h1,nm) in [(1.+0*Y,0*Y,'h=1'),(np.exp(.7*Y),.7*np.exp(.7*Y),'h=e^{.7y}')]:
    Zh=.5*h1*X_**2*(s*c)**2+2*hh*X_*(X_*s*s*c*c+(q22-q11)*s*s*c*c+q12*s*c*(c*c-s*s))-.5*hh*X_*c*c*(1+X_*s*s-s*s*q11-c*c*q22+2*s*c*q12)
    Zh=Zh-Zh.mean(1,keepdims=True); loc=w*(h1[:,0]*X**2/16+hh[:,0]*X*(4+3*X-3*Q11-Q22)/16)
    print('R_h  :',nm,pair(Zh)+avg(loc),'= 0','(sizes',avg(abs(loc)),')')
Ph=np.exp(.4*y)*(1+X)**-.5; Py=.4*Ph; PX=-.5*np.exp(.4*y)*(1+X)**-1.5
print('A    :',avg(Py*X+Ph*(2+X-Q11-Q22)+2*PX*X*(1+X-Q11)),'= 0')
gt=np.exp(.4*y)*(1+X)**-.5; gy=.4*gt; Gb=gt+X*(-.5*np.exp(.4*y)*(1+X)**-1.5)
print('B    :',avg(Gb*det),'=',avg(.5*gt*Q11+Q22*(.5*gt+.5*(2*gt+gy)*X+(Gb-gt)*(1+X))))

# end-to-end test of the reduced formulas (cert2.red) with the certificate and with random coefficients
b=cert2.Bas(dh=3,gj=4,pj=3,ej=3); 
for lab,cf in (('certificate',np.loadtxt('certificate.txt')),('random',np.random.default_rng(0).normal(size=b.nv))):
    xx=np.append(cf,1.); tot=0.
    for i in range(len(U)):
        Lm,Zm=cert2.red(b,y[i],X[i],ps); l=Lm@xx; zt=np.einsum('qkn,k->qn',Zm,xx)@Mop.T; Er=(zt*Ath[i]).sum(1)*np.pi/N/np.pi
        # rows: 1,11,22,12,det ; all divided by X ; det row: remaining coefficient of det Q
        v=l+Er; tot+=Wq[i]*X[i]*(v[0]+v[1]*Q11[i]+v[2]*Q22[i]+v[3]*Q12[i]+v[4]*det[i])
    rhs=avg(per*(kf-dk))+cf[0]*avg(per*kf)-(1+cf[0])*avg(w); print('end-to-end',lab,tot,'=',rhs)
