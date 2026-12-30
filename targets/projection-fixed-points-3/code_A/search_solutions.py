# Curated by Paata Ivanisvili
# search for smooth solutions of Pi^2K=cK inside symmetry classes: f=exp(sum a_j Y_j), residual = projection of log(f2/f) (minus mean) to the class
import numpy as np, sys, time
from sph import Sph
group=sys.argv[1]; L0=int(sys.argv[2]); seed=int(sys.argv[3]); T=float(sys.argv[4]); L=int(sys.argv[5]) if len(sys.argv)>5 else 48
S=Sph(L); v=S.vec.reshape(3,-1).T; w=S.w.ravel(); rng=np.random.default_rng(seed)
def leg(l,m,x):
    st=np.sqrt(np.maximum(1-x*x,0)); p=np.ones_like(x)
    for k in range(1,m+1): p=-np.sqrt((2*k+1)/(2*k))*st*p
    if l==m: return p
    q=np.sqrt(2*m+3)*x*p; a0,a1=p,q
    for k in range(m+2,l+1):
        a=np.sqrt((4*k*k-1)/(k*k-m*m)); b=np.sqrt(((k-1)**2-m*m)/(4*(k-1)**2-1)); a0,a1=a1,a*(x*a1-b*a0)
    return a1
def Y(l,m,X,kind='c'):
    ph=np.arctan2(X[:,1],X[:,0]); p=leg(l,m,X[:,2]); return p*(np.cos(m*ph) if kind=='c' else np.sin(m*ph))*(np.sqrt(2) if m else 1)
def basis(group,L0):
    B=[]; lab=[]
    for l in range(2,L0+1,2):
        if group[0]=='D':   # D_{n h}: cos(m phi), m multiple of n (n even)
            n=int(group[1:]); 
            for m in range(0,l+1,n): B.append(Y(l,m,v)); lab.append((l,m))
        elif group=='O' or group=='T' or group=='I':
            X=rng.normal(size=(6*l+20,3)); X/=np.linalg.norm(X,axis=1)[:,None]
            ms=range(0,l+1,4 if group=='O' else 2); A=np.stack([Y(l,m,X) for m in ms],1); R3=np.array([[0,1,0],[0,0,1],[1,0,0.]]); gens=[R3]
            if group=='I':
                t=(1+5**.5)/2; ax=np.array([0,1,t]); ax/=np.linalg.norm(ax); c,s=np.cos(2*np.pi/5),np.sin(2*np.pi/5); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); gens.append(np.eye(3)*c+s*K+(1-c)*np.outer(ax,ax))
            D=np.vstack([np.stack([Y(l,m,X @ R.T) for m in ms],1)-A for R in gens]); U,sv,Vt=np.linalg.svd(D); sv=np.append(sv,np.zeros(max(0,Vt.shape[0]-len(sv))))
            for k in np.where(sv<1e-8)[0]: B.append(np.stack([Y(l,m,v) for m in ms],1) @ Vt[k]); lab.append((l,k))
    return np.array(B),lab
B,lab=basis(group,L0); G=B*w; print(group,'dim',len(B),'orth err',np.abs(G @ B.T-np.eye(len(B))).max(),flush=True)
def F(a):
    lf=np.clip(a @ B,-40,40); f=np.exp(lf).reshape(S.Nt,S.Np); f/=S.av(f); k=S.C(f); g=S.det(k); h=S.C(g); f2=S.det(h); 
    if g.min()<=0 or f2.min()<=0: f2=np.maximum(f2,1e-12)
    r=np.log(f2).ravel()-np.log(f).ravel(); P=S.av(S.val(h)*f2)/S.av(f*S.val(h))**2*0+S.av(g*S.val(k))/1.0
    Zf=S.av(f*S.val(h)); return G @ r, r-np.dot(w,r), Zf/S.av(f*S.val(S.C(S.det(S.C(f)))))
def Pquot(a):
    f=np.exp(np.clip(a @ B,-40,40)).reshape(S.Nt,S.Np); k=S.C(f); g=S.det(k); h=S.C(g); f2=S.det(h); Zf=S.av(f*S.val(h)); Zg=S.av(S.val(h)*f2); return 3*np.pi**2/4*Zg/Zf**2
def LM(a,itm=60):
    lam=1e-2; r=F(a)[0]; c=r @ r
    for it in range(itm):
        J=np.stack([(F(a+1e-5*e)[0]-r)/1e-5 for e in np.eye(len(a))],1); ok=False
        for _ in range(8):
            d=np.linalg.solve(J.T @ J+lam*np.eye(len(a)),-J.T @ r); nd=np.linalg.norm(d); d*=min(1,1.5/nd); rn=F(a+d)[0]; cn=rn @ rn
            if np.isfinite(cn) and cn<c: a,r,c,ok=a+d,rn,cn,True; lam=max(lam/5,1e-12); break
            lam=max(lam*6,1e-8)
        if not ok or c<1e-22: break
    return a,c
t0=time.time(); found={}; k=0
while time.time()-t0<T:
    l=np.array([x[0] for x in lab]); a=rng.normal(size=len(B))*rng.choice([.3,.7,1.2,2.])*(4./np.maximum(l,4))**rng.choice([0.,1.,2.])
    a,c=LM(a); k+=1; full=F(a)[1]; f=np.exp(a @ B); key=(round(float(np.log(max(c,1e-30))/np.log(10))), round(float(Pquot(a)),3))
    if c<1e-14 or k<=3: 
        kk=(c<1e-14,round(float(Pquot(a)),3)); found.setdefault(kk,[0,np.abs(full).max(),f.max()/f.min()]); found[kk][0]+=1
    if k%5==0: print(k,'time',round(time.time()-t0),{x:(y[0],float('%.3g'%y[1]),float('%.3g'%y[2])) for x,y in found.items()},flush=True)
print('runs',k,found)
