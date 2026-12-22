"""Floating-point examples for NOTE_B_general.md, Section 7 (second test measure). Not a proof.
N=(sum_j |<x,v_j>|^p)^(1/p), w=log N, m=R(1+Lap w)/(8 pi^2), T=int per_K (m-1/(4 pi)) du, H=int |grad R w|^2 du/(8 pi^2).
Checks: (7.1) m(u)=-A''(0)/(8 pi^2), A(t)=area of K cut by <x,u>=t; (7.2) the double integral for T; the ratio T/H."""
import numpy as np
from scipy.special import sph_harm_y, eval_legendre
PI=np.pi
def norm(V,p):
    V=np.asarray(V,float)
    def f(X):
        q=X@V.T; a=np.abs(q); s=a.max(1,keepdims=True); b=a/s; S=(b**p).sum(1); return s[:,0]*S**(1/p), ((b**(p-1))*np.sign(q))@V*(S**(1/p-1))[:,None]
    return f
class Sphere:                                    # Gauss grid on the half sphere, even harmonics up to degree L, nt points on each half circle
    def __init__(s,nz,L,nt):
        z,g=np.polynomial.legendre.leggauss(nz); M=2*nz; ph=(np.arange(M)+.5)*2*PI/M; k=z>0; z,g=z[k],2*g[k]; th=np.arccos(z)
        s.X=np.stack([np.outer(np.sin(th),np.cos(ph)).ravel(),np.outer(np.sin(th),np.sin(ph)).ravel(),np.repeat(z,M)],1); s.W=np.repeat(g,M)*2*PI/M; T=np.repeat(th,M); P=np.tile(ph,len(z)); Y=[]; d=[]
        for l in range(0,L+1,2):
            for q in range(l+1):
                y=sph_harm_y(l,q,T,P); Y+=[y.real] if q==0 else [2**.5*y.real,2**.5*y.imag]; d+=[l]*(1 if q==0 else 2)
        s.Y=np.array(Y).T; s.d=np.array(d); s.R=2*PI*eval_legendre(s.d,0.); s.nt=nt
        a=np.where(np.abs(s.X[:,:1])<.9,np.array([[1.,0,0]]),np.array([[0,1.,0]])); e=np.cross(s.X,a); e/=np.linalg.norm(e,axis=1)[:,None]; f=np.cross(s.X,e); t=(np.arange(nt)+.5)*PI/nt
        s.C=np.cos(t)[None,:,None]*e[:,None]+np.sin(t)[None,:,None]*f[:,None]; s.D=-np.sin(t)[None,:,None]*e[:,None]+np.cos(t)[None,:,None]*f[:,None]; s.e,s.f,s.t=e,f,t
    def run(s,F):
        sh=s.C.shape; n,g=F(s.C.reshape(-1,3)); n=n.reshape(sh[:2]); q=(g.reshape(sh)*s.D).sum(2); per=(np.hypot(n,q)/n**2).sum(1)*2*PI/s.nt; N,G=F(s.X); lam=-s.d*(s.d+1.)
        a=s.Y.T@(s.W*np.log(N)); m1=s.R*lam*a/(8*PI**2); c=s.Y.T@(s.W*per); k=s.d>0; T=(c*m1)[k].sum(); H=-(s.R**2*lam*a*a)[k].sum()/(8*PI**2); return T,H,1/(4*PI)+s.Y@m1,(s.W/N).sum()/(4*PI),N.max()/N.min(),per
S=Sphere(48,44,192)
V=np.array([[1,.2,0],[0,1,.3],[.4,0,1],[.5,.6,-.4]]); F=norm(V,3.); T,H,m,sc,ra,per=S.run(F)
i=777; u=S.X[i]; ez,ef=S.e[i],S.f[i]
def area(t,nr=1200):                             # radial function of the slice by bisection
    c=np.cos(np.linspace(0,2*PI,nr,endpoint=False))[:,None]*ez+np.sin(np.linspace(0,2*PI,nr,endpoint=False))[:,None]*ef; lo=np.zeros(nr); hi=np.full(nr,9.)
    for _ in range(60): mid=(lo+hi)/2; ok=F(c*mid[:,None]+t*u)[0]<=1; lo=np.where(ok,mid,lo); hi=np.where(ok,hi,mid)
    return .5*(lo**2).mean()*2*PI
h=.02; A2=(-area(2*h)+16*area(h)-30*area(0)+16*area(-h)-area(-2*h))/(12*h*h); print("(7.1) m(u) %.6f, -A''(0)/(8 pi^2) %.6f"%(m[i],-A2/(8*PI**2)))
# (7.2): polar coordinates (r,phi) at each x; T=1/(8 pi^2) int rho int_0^{2pi} a(x,phi) int_{-pi/2}^{pi/2} 2 (w(y)-w(x)-w_tau sin r)/sin^2 r dr dphi
G=Sphere(20,18,8); Nx,Dx=F(G.X); wx=np.log(Nx); grad=Dx/Nx[:,None]-G.X; nr,nph=100,48; r=(np.arange(nr)+.5)*PI/nr-PI/2; tot=0
for j in range(nph):
    ph=j*2*PI/nph; tau=np.cos(ph)*G.e+np.sin(ph)*G.f; s_=(grad*tau).sum(1); Y=np.cos(r)[None,:,None]*G.X[:,None]+np.sin(r)[None,:,None]*tau[:,None]; wy=np.log(F(Y.reshape(-1,3))[0]).reshape(len(wx),nr)
    a=(1+(grad**2).sum(1))/(1+s_**2)**1.5; tot+=(G.W/Nx*a*(2*(wy-wx[:,None]-s_[:,None]*np.sin(r))/np.sin(r)**2).sum(1)*PI/nr).sum()*2*PI/nph
print('(7.2) T from the definition %.6f, from the double integral %.6f'%(T,tot/(8*PI**2)))
print('T/H, max N/min N, 4 pi min m (negative values: truncation of the series for nearly polyhedral K)')
for p in (1.05,1.5,3,4,6,10): T,H,m,sc,ra,per=S.run(norm(np.eye(3),p)); print('  l^%-4s'%p,'%.3f %.2f %.3f'%(T/sc/H,ra,4*PI*m.min()))
B=[(13.68,[[-0.266,0.576,-0.598],[0.591,-1.226,-1.204],[0.761,-0.126,0.403],[-0.796,-0.394,-0.008],[0.317,0.684,-0.439]]),(8.12,[[-0.204,1.417,-0.092],[-1.286,-0.244,-0.367],[-0.819,0.628,3.503],[-1.096,0.847,-0.274],[0.205,0.244,0.69],[-1.021,0.056,-0.203],[0.92,1.057,0.084],[0.376,-0.272,-1.652],[0.548,-0.39,0.818]])]
for p,V in B: T,H,m,sc,ra,per=S.run(norm(V,p)); print('  minimiser of a direct search, p=%.1f: %.3f %.2f %.3f'%(p,T/sc/H,ra,4*PI*m.min()))
rng=np.random.default_rng(3); q=[]
for _ in range(60): k=rng.integers(3,12); V=rng.normal(size=(k,3)); T,H,m,sc,ra,per=S.run(norm(V,rng.choice([1.2,1.5,3,5,8,12]))); q.append((T/sc/H,ra))
q=np.array(q); print('  60 random bodies: T/H between %.3f and %.3f, max N/min N up to %.1f'%(q[:,0].min(),q[:,0].max(),q[:,1].max()))
# star bodies (not convex): w=0.15 P_2(z)+oscillation of frequency 60 and slope scale s concentrated where rho is small; only degrees<=8 of w enter
S=Sphere(28,24,2048); Q=Sphere(120,8,8); rng=np.random.default_rng(1); E=rng.normal(size=(7,3)); E/=np.linalg.norm(E,axis=1)[:,None]
def star(s,k=60.):
    def f(Y):
        z=Y[:,2]; q=k*(Y@E.T); c=np.cos(q).sum(1); a=s/k/3.5**.5; g=a*(z*z)[:,None]*(-np.sin(q)@E*k); g[:,2]+=.45*z+2*a*z*c; return .15*(3*z*z-1)/2+a*z*z*c,g
    per=np.empty(len(S.X))
    for i in range(0,len(per),64): C=S.C[i:i+64]; w,g=f(C.reshape(-1,3)); per[i:i+64]=(np.exp(-w)*np.sqrt(1+((g.reshape(C.shape)*S.D[i:i+64]).sum(2)**2).ravel())).reshape(C.shape[:2]).sum(1)*2*PI/S.nt
    b=Q.Y.T@(Q.W*f(Q.X)[0]); a=np.zeros(len(S.d)); a[:len(b)]=b; lam=-S.d*(S.d+1.); return (((S.Y.T@(S.W*per))*S.R*lam*a)[S.d>0].sum())/(-(S.R**2*lam*a*a).sum())
print('  star bodies with fast oscillation, slope scale 0,1,2,3: T/H =',' '.join('%.2f'%star(s) for s in (0,1,2,3)))
