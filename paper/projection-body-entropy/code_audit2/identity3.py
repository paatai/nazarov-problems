# Curated by Paata Ivanisvili
# Monte Carlo / quadrature test of Theorem 1.2(a) for d=3: Delta(N) = I(N) + E log|det a| - E log|det X|.
# Grid method: half sphere is discretised in polar-coordinates; the densities are computed by quadrature.
import numpy as np
rng=np.random.default_rng(1)
def f(x,kind):
    if kind==0: return 1+3*x[...,0]**2+0.5*(x[...,1]*x[...,2])
    if kind==1: return 0.05+np.exp(-((1-np.abs(x[...,0]))/0.05))+np.exp(-((1-np.abs(x[...,1]))/0.08))+np.exp(-((1-np.abs(x[...,2]))/0.05))
    if kind==2: return 0.02+np.exp(-((x[...,2]/0.15)**2))+3*np.exp(-((1-np.abs(x[...,2]))/0.02))
def rand_sphere(n):
    v=rng.normal(size=(n,3)); return v/np.linalg.norm(v,axis=1,keepdims=True)
nth=256
th=2*np.pi*np.arange(nth)/nth
def frame(a):
    h=np.where(np.abs(a[:,[0]])<0.7,np.array([[1.,0,0]]),np.array([[0,1.,0]]))
    u=np.cross(a,h);u/=np.linalg.norm(u,axis=1,keepdims=True);v=np.cross(a,u)
    return u,v
def circle(a):
    u,v=frame(a); return u[:,None,:]*np.cos(th)[None,:,None]+v[:,None,:]*np.sin(th)[None,:,None]
def moments(a,kind):   # second moment matrix of f on circle -> g(a)=det
    c=circle(a);w=f(c,kind)*(2*np.pi/nth)
    M=np.einsum('ij,ijk,ijl->ikl',w,c,c); return M,w,c
def g_of(a,kind):
    M,w,c=moments(a,kind); tr=np.trace(M,axis1=1,axis2=2); tr2=np.einsum('ikl,ilk->i',M,M); return 0.5*(tr**2-tr2)
# support function k=h_L by big quadrature
def quad(n=64,m=128):
    t,wt=np.polynomial.legendre.leggauss(n); ph=2*np.pi*(np.arange(m)+.5)/m
    s=np.sqrt(1-t**2); X=np.stack([s[:,None]*np.cos(ph),s[:,None]*np.sin(ph),np.repeat(t[:,None],m,1)],-1).reshape(-1,3)
    return X,np.repeat(wt[:,None]*2*np.pi/m,m,1).reshape(-1)
QX,QW=quad()
def cos_tr(u,dens):
    out=np.empty(len(u))
    for i in range(0,len(u),500): out[i:i+500]=0.5*np.abs(u[i:i+500] @ QX.T) @ (dens*QW)
    return out
for kind in (0,1,2):
    fq=f(QX,kind); gq=np.concatenate([g_of(QX[i:i+4000],kind) for i in range(0,len(QX),4000)])
    kq=cos_tr(QX,fq); hq=cos_tr(QX,gq); vol=(gq*kq*QW).sum()/3; vol2=(fq*hq*QW).sum()/3
    m=fq*hq/(3*vol); mp=gq*kq/(3*vol)
    EntX=-(m*np.log(m)*QW).sum(); Enta=-(mp*np.log(mp)*QW).sum(); Delta=Enta-EntX
    # sample (X1,a1) and X2,X3 given a1; importance sampling with uniform triples
    n=600000
    x=[rand_sphere(n) for _ in range(3)]
    det=np.abs(np.einsum('ij,ij->i',x[0],np.cross(x[1],x[2])))
    w=det*f(x[0],kind)*f(x[1],kind)*f(x[2],kind)*(4*np.pi)**3; Z=w.mean(); w/=w.sum()
    c=[np.linalg.norm(np.cross(x[(i+1)%3],x[(i+2)%3]),axis=1) for i in range(3)]
    Lam=np.log(c[0]*c[1]*c[2]/det); ELam=(w*Lam).sum()
    # I = Ent(l|X1) - Ent(l|X1,a1);  density of the line direction l at x: kappa_x(l)
    # Ent(l|X1,a1)=Ent(X2|a1)+E log|a1.X1| - 2 E log|X1^X2| ; Ent(X2|a1)=Ent(X1)+Ent(a1|X1..)-... use flag density directly
    # joint density of flag (y,a) (y on line a): p(y,a)= f(y) * int f(y')|y x y'|^2 dy' * k(a)/ (Z/2 ...)  computed numerically on circle a
    def cond_ent_X2(a):
        M,ww,cc=moments(a,kind); q=np.einsum('ij,ijk,ikl,ijl->ij',np.ones_like(ww),cc,M,cc)
        tr=np.trace(M,axis1=1,axis2=2)[:,None]; dens=f(cc,kind)*(tr-q)   # int f(y')(1-(y.y')^2)
        dens/=dens.sum(1,keepdims=True)*(2*np.pi/nth); return -(dens*np.log(dens)).sum(1)*(2*np.pi/nth)
    sub=np.arange(0,len(QX),1); mm=mp[sub]*QW[sub]; mm/=mm.sum()
    E1=(mm*np.concatenate([cond_ent_X2(QX[sub][i:i+4000]) for i in range(0,len(sub),4000)])).sum()
    a1=np.cross(x[1],x[2]);a1/=np.linalg.norm(a1,axis=1,keepdims=True)
    e_ax=(w*np.log(np.abs((a1*x[0]).sum(1)))).sum(); e_xy=(w*np.log(np.linalg.norm(np.cross(x[0],x[1]),axis=1))).sum()
    Ecl=E1+e_ax-2*e_xy
    # Ent(l|X1): given X1=x, density of l in S(x^perp): projected measure N_x density n_x(l)=int f(cos t l+ sin t x) cos^2 t dt over t in (-pi/2,pi/2); law prop n_x(l) int n_x(l')|l x l'| dl'
    ts=(np.arange(200)+.5)/200*np.pi-np.pi/2
    def ent_l(xx):
        out=np.empty(len(xx))
        for i in range(len(xx)):
            l=circle(xx[[i]])[0]
            nx=np.zeros(nth)
            pts=np.cos(ts)[:,None,None]*l[None]+np.sin(ts)[:,None,None]*xx[i][None,None]
            nx=(f(pts,kind)*np.cos(ts)[:,None]**2).sum(0)*np.pi/200
            K=np.abs(np.sin(th[:,None]-th[None,:])); p=nx*(K @ nx); p/=p.sum()*2*np.pi/nth
            out[i]=-(p*np.log(p)).sum()*2*np.pi/nth
        return out
    idx=rng.choice(len(QX),size=800,p=m*QW/(m*QW).sum())
    El=ent_l(QX[idx]).mean(); se=ent_l(QX[idx]).std()/np.sqrt(800)
    I=El-Ecl
    print('kind',kind,'vol',vol,vol2,'Z/6',Z/6,'| Delta %.4f  I %.4f (+-%.4f)  ELambda %.4f  I-ELambda %.4f'%(Delta,I,se,ELam,I-ELam))
