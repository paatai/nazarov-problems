# Curated by Paata Ivanisvili
# Paper audit 2: Gauss-Newton for per(Gamma_a+g)=per(Gamma_a) in the class X_4 (modes 0,4,...,20), g with a prescribed component in the kernel direction, a free.
# The result is then tested with polygon lengths (no derivatives, Richardson extrapolation) on random planes, and for convexity.
import numpy as np
from own_pair import *
import sys
modes=[0,4,8,12,16,20]; L=int(sys.argv[1]) if len(sys.argv)>1 else 64; eps=.0045; nu,nb,nt=(38,7,440) if L<=64 else (50,6,480)
x,_=np.polynomial.legendre.leggauss(2*nu); u3=np.repeat(x[nu:],nb); be=np.tile((np.arange(nb)+.5)/nb*np.pi/4,nu); D=Disc(modes,L,u3,be,nt); N=len(D.idx)
sc=np.array([1/(1+l)**1.0 for m,l in D.idx])            # scaling of the unknowns
a=.1545; y0,p0=D.base(a); J=D.lin(y0,p0); i4=[i for i,(m,l) in enumerate(D.idx) if m==4]
U,S,Vt=np.linalg.svd(J[:,i4]*sc[i4],full_matrices=False); k=np.zeros(N); k[i4]=Vt[-1]; print("planes %d, unknowns %d; mode 4 singular values: %.1e, %.1e, ..., %.1e"%(len(u3),N,S[-1],S[-2],S[0]))
c=eps*k.copy()                                        # g=sum c_i sc_i Y_i, constraint <c,k>=eps
def resid(c,a): y0,p0=D.base(a); C=c*sc; return D.per(y0+np.tensordot(C,D.Y,1),p0+np.tensordot(C,D.Yt,1))-D.per(y0,p0)
for it in range(4):
    y0,p0=D.base(a); C=c*sc; y,p=y0+np.tensordot(C,D.Y,1),p0+np.tensordot(C,D.Yt,1); r=D.per(y,p)-D.per(y0,p0); h=1e-5; ra=(resid(c,a+h)-resid(c,a-h))/(2*h)
    print("  it %d: a=%.9f  max|residual| on the collocation planes %.2e"%(it,a,abs(r).max()),flush=True)
    M=np.vstack((np.column_stack((D.lin(y,p)*sc,ra)),np.append(k,0)*10)); s=np.linalg.lstsq(M,-np.append(r,(c@k-eps)*10),rcond=1e-13)[0]; c=c+s[:-1]; a+=s[-1]
C=c*sc
def g(th):
    z=th[...,2]; ch=np.arctan2(th[...,1],th[...,0]); o=0.; i=0
    for m in modes: P=leg(L,m,z)[0]; o=o+np.tensordot(C[i:i+len(P)],P,1)*np.cos(m*ch); i+=len(P)
    return o
G1=lambda th: gauge(np.hypot(th[...,0],th[...,1]),th[...,2],a)[0]; G2=lambda th: G1(th)+g(th)
def per_poly(f,u,ns=(1500,3000,6000,12000)):
    u=u/np.linalg.norm(u); e1=np.cross(u,[.31,.47,.83]); e1/=np.linalg.norm(e1); e2=np.cross(u,e1); L_=[]
    for n in ns: t=2*np.pi*np.arange(n)/n; th=np.cos(t)[:,None]*e1+np.sin(t)[:,None]*e2; q=th/f(th)[:,None]; L_.append(np.linalg.norm(np.roll(q,-1,0)-q,axis=1).sum())
    for kk in (4,16,64): L_=[(kk*B-A)/(kk-1) for A,B in zip(L_,L_[1:])]
    return L_[0]
rng=np.random.default_rng(2026); us=rng.normal(size=(60,3)); p1=np.array([per_poly(G1,u) for u in us]); p2=np.array([per_poly(G2,u) for u in us])
th=rng.normal(size=(200000,3)); th/=np.linalg.norm(th,axis=1)[:,None]; q=g(th)/G1(th)
print("final a=%.8f ; max|Gamma_2/Gamma_1-1| on 2e5 random points: %.3e"%(a,abs(q).max()))
print("60 random planes, polygon lengths: perimeters between %.3f and %.3f ; max|per K2-per K1| = %.2e"%(p1.min(),p1.max(),abs(p2-p1).max()))
gl=g; g4=lambda th:eps*0
lin=np.array([per_poly(lambda x:G1(x)+(lambda z,ch:np.tensordot((eps*k*sc)[i4],leg(L,4,z)[0],1)*np.cos(4*ch))(x[...,2],np.arctan2(x[...,1],x[...,0])),u) for u in us[:20]]); print("for comparison, kernel direction alone (first order), 20 planes: max difference %.2e"%abs(lin-p1[:20]).max())
rot=lambda b:(lambda x:G2(np.stack((np.cos(b)*x[...,0]-np.sin(b)*x[...,1],np.sin(b)*x[...,0]+np.cos(b)*x[...,1],x[...,2]),-1))); pr=np.array([per_poly(rot(.3),u) for u in us[:20]]); print("K2 rotated by 0.3 about the axis: max|per-per K1| = %.2e ; largest relative difference of the gauge functions of K2 and its image %.2e"%(abs(pr-p1[:20]).max(),abs(rot(.3)(th)/G2(th)-1).max()))
mn=[9.,9.]
for u in rng.normal(size=(400,3)):
    u=u/np.linalg.norm(u); e1=np.cross(u,[.31,.47,.83]); e1/=np.linalg.norm(e1); e2=np.cross(u,e1); n=1200; t=2*np.pi*np.arange(n)/n; X=np.cos(t)[:,None]*e1+np.sin(t)[:,None]*e2
    for j,f in enumerate((G1,G2)): v=f(X); F=np.fft.fft(v); w=np.fft.fftfreq(n,1/n); F[abs(w)>200]=0; mn[j]=min(mn[j],(v+np.fft.ifft(-w*w*F).real).min())
print("convexity: min of Gamma+Gamma_tt over 400 random great circles: K1 %.4f, K2 %.4f"%tuple(mn)); np.save('/tmp/n115a2/pair.npy',np.append(C,a))
