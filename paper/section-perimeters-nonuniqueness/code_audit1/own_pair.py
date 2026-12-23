"""Independent computation of a pair (K_1,K_2) as in Theorem 1, K_1=K(a) of Section 11.2 (closed form of the gauge function,
derived for the audit).  Unknowns: harmonics of degree <= L with modes 0,4,8,12,16 and the parameter a; Galerkin projection of
per_2-per_1; Newton with the Jacobian -T_omega.  Afterwards the perimeters are compared in random planes with a finer rule.
The perturbation is g=Gamma_a h (option rel) or g=h (option abs), h a sum of harmonics.
With the third argument s the harmonics are taken in the coordinates (x_1,x_2,x_3/s).
Usage: python3 own_pair.py L eps rel|abs s"""
import numpy as np, sys
from own_block import legendre, P0
L=int(sys.argv[1]); eps=float(sys.argv[2]); REL=sys.argv[3]=='rel'; STR=float(sys.argv[4]) if len(sys.argv)>4 else 1.; modes=[0,4,8,12,16]
def gauge(x,a):
    C=a+np.sqrt(1+a*a); p=x[...,0]**2+x[...,1]**2; q=x[...,2]**2/9
    return np.sqrt((C*(p+q)+2*np.sqrt(C*C*p*q+a*a*(p-q)**2))/(C*(C*C-4*a*a)))
def circle(u,n):                                                    # half circle, n samples; all functions are even
    a=np.array([-u[1],u[0],0]); a=a/np.linalg.norm(a); b=np.cross(u,a); t=np.pi*np.arange(n)/n; return np.outer(np.cos(t),a)+np.outer(np.sin(t),b)
def Y(x):
    x=x*np.array([1,1,1/STR]); x=x/np.sqrt((x**2).sum(-1))[...,None]; z=x[...,2].ravel(); ch=np.arctan2(x[...,1],x[...,0]).ravel(); return np.concatenate([legendre(z,m,L)*np.cos(m*ch) for m in modes],0).T
def D(f,n): k=2*np.fft.fftfreq(f.shape[-1],1/f.shape[-1]); return np.fft.ifft((1j*k)**n*np.fft.fft(f,axis=-1),axis=-1).real
def per(G): return 2*np.pi/G.shape[-1]*np.sum(np.sqrt(G**2+D(G,1)**2)/G**2,-1)
n=360 if STR==1 else 640; nth=int(L*1.1)+6; nch=11; t,w=np.polynomial.legendre.leggauss(nth); th=(t+1)*np.pi/4; w=w*np.pi/4*np.sin(th); ch=(np.arange(nch)+.5)*np.pi/4/nch
U=np.array([[np.sin(p)*np.cos(c),np.sin(p)*np.sin(c),np.cos(p)] for p in th for c in ch]); W=np.repeat(w,nch)/nch*4*np.pi
UT=U; U=U*np.array([1,1,1/STR]); U=U/np.sqrt((U**2).sum(1))[:,None]        # plane ut.xt=0 is u.x=0 with u=(ut_1,ut_2,ut_3/s)
X=np.array([circle(u,n) for u in U]); YX=Y(X).reshape(len(U),n,-1).astype(np.float64); YU=Y(UT*np.array([1,1,STR])); deg=np.concatenate([np.arange(m,L+1,2) for m in modes]); md=np.concatenate([[m]*len(range(m,L+1,2)) for m in modes])
sc=1/(2*np.pi*P0(L)[deg]); proj=lambda f: sc*(YU.T@(W*f)) if f.ndim==1 else sc[:,None]*(YU.T@(W[:,None]*f))
fac=lambda x,a: gauge(x,a) if REL else np.ones(x.shape[:-1])
def jac(G,a): om=(G+D(G,2))/(G**2+D(G,1)**2)**1.5; assert om.min()>0; return -2*np.pi/n*np.einsum('ut,utk->uk',om*fac(X,a),YX)
i4=md==4
def J4(a): return -proj(jac(gauge(X,a),a))[np.ix_(i4,i4)]
lo,hi=.14,.17; slo=np.linalg.slogdet(J4(lo))[0]; shi=np.linalg.slogdet(J4(hi))[0]; print('L=%d, stretch %g, %s, unknowns %d, planes %d; sign of det of the mode-4 block at a=%.2f, %.2f: %+d %+d'%(L,STR,sys.argv[3],len(deg),len(U),lo,hi,slo,shi))
for _ in range(22):
    m=(lo+hi)/2
    if np.linalg.slogdet(J4(m))[0]==slo: lo=m
    else: hi=m
a0=(lo+hi)/2; u_,s_,vt=np.linalg.svd(J4(a0)); print('singular at a_0=%.6f, two smallest singular values %.1e %.3f'%(a0,s_[-1],s_[-2]))
k4=np.zeros(len(deg)); k4[i4]=vt[-1]; c=eps*k4; a=a0
for it in range(7):
    G1=gauge(X,a); G=G1+fac(X,a)*(YX@c); F=per(G)-per(G1); R=np.concatenate([proj(F),[k4@c-eps]]); print('it %d: max|per_2-per_1| on the grid %.2e, projected residual %.1e, a=%.8f'%(it,np.abs(F).max(),np.abs(R).max(),a),flush=True)
    if np.abs(R).max()<1e-13: break
    h=1e-5; Fa=[per(gauge(X,a+s*h)+fac(X,a+s*h)*(YX@c))-per(gauge(X,a+s*h)) for s in (1,-1)]
    M=np.zeros((len(c)+1,)*2); M[:-1,:-1]=proj(jac(G,a)); M[:-1,-1]=proj((Fa[0]-Fa[1])/(2*h)); M[-1,:-1]=k4; d=np.linalg.solve(M,-R); c+=d[:-1]; a+=d[-1]
g=fac(X,a)*(YX@c); print('max|g/Gamma| %.2e; largest coefficient by mode:'%np.abs(g/gauge(X,a)).max(),{m:float('%.1e'%np.abs(c[md==m]).max()) for m in modes})
rng=np.random.default_rng(11); N=1500 if STR==1 else 3000; dmax=0; d1max=0; cmin=9; Pm=[]
for i in range(200):
    u=rng.standard_normal(3); u/=np.linalg.norm(u); x=circle(u,N); g1=gauge(x,a); yy=Y(x); f1=fac(x,a); g2=g1+f1*(yy@c); p1,p2=per(g1),per(g2); Pm.append(p1); dmax=max(dmax,abs(p2-p1)); d1max=max(d1max,abs(per(g1+eps*f1*(yy@k4))-p1)); cmin=min(cmin,(g2+D(g2,2)).min())
print('200 random planes: per in [%.2f,%.2f]; max|per_2-per_1| = %.1e; for the kernel element alone %.1e; min of Gamma_2+Gamma_2,tt = %.3f'%(min(Pm),max(Pm),dmax,d1max,cmin))
# K_2 is not a body of revolution about e_3: variation of the gauge function on the equator
cq=np.linspace(0,np.pi/4,9); xe=np.stack([np.cos(cq)*.8,np.sin(cq)*.8,0*cq+.6],1); print('gauge of K_2 at latitude z=0.6, chi=0..pi/4:',np.round(gauge(xe,a)+fac(xe,a)*(Y(xe)@c),6))
