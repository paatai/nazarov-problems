# Curated by Paata Ivanisvili
# Proposition 10 in the limit M -> infinity: only the modes k*nu_ij survive. Solve (6.2) for them (n=10, harmonics to 16) and
# check in PHYSICAL SPACE that the mean of (d_u g - m(u))^2 over lines orthogonal to u=u_ij is independent of the line.
import numpy as np
n,Kmax,eta=10,16,0.35; rng=np.random.default_rng(3)
x=np.sort(rng.uniform(0,.5,n)+np.arange(n))[::-1]; y=rng.normal(size=n); a=np.c_[x,eta*y]
u=np.zeros((n,n,2)); xi=a[:,None]-a[None]
for i in range(n):
    for j in range(n):
        if i!=j: u[i,j]=xi[i,j]/np.linalg.norm(xi[i,j])
q=np.zeros((n,n,Kmax+1)); I,J=np.triu_indices(n,1)
s=np.sign(np.arange(n)[None]-np.arange(n)[:,None])               # +1 for i<j
q[:,:,1]=s
def Bk(q,i,j,k):
    p=abs(k); v=q[i,j]*s[i,j]                                     # v_l=q_{|l| nu} with nu=nu_ij, i<j
    tot=sum(v[abs(l)]*v[abs(p-l)] for l in range(-Kmax,Kmax+1) if l not in(0,p) and abs(p-l)<=Kmax)
    for c in range(n):
        if c not in(i,j): tot+=2*(u[i,c] @ u[i,j])*(u[c,j] @ u[i,j])*q[i,c,p]*q[c,j,p]
    return tot
for it in range(400):
    new=q.copy()
    for i,j in zip(I,J):
        b1=Bk(q,i,j,1)
        for k in range(2,Kmax+1): new[i,j,k]=Bk(q,i,j,k)/b1; new[j,i,k]=-new[i,j,k]
    d=abs(new-q).max(); q=new
    if d<1e-15: break
m=np.array([-0.5*Bk(q,i,j,1) for i,j in zip(I,J)])
print("iterations",it,"change %.1e"%d,"; m_ij in [%.3f,%.3f], -(n-2)=%d; max q_k: "%(m.min(),m.max(),-(n-2)),np.round(abs(q[I,J]).max(0)[1:8],5))
def mean(uu,mu,z,R=3000.0,step=0.05):
    t=np.arange(-6*R,6*R,step); w=np.exp(-t*t/(2*R*R)); w/=w.sum(); p=np.array([-uu[1],uu[0]]); val=np.zeros(len(t))
    for i,j in zip(I,J):
        e=np.exp(1j*(z*(xi[i,j] @ uu)+t*(xi[i,j] @ p))); c=u[i,j] @ uu; acc=np.zeros(len(t),complex)
        for k in range(Kmax,0,-1): acc=(acc+q[i,j,k])*e
        val-=2*c*acc.real
    return np.sum(w*(val-mu)**2)
for t in (0,7,20):
    i,j=I[t],J[t]; zs=(0.0,0.21,0.5,0.9)
    r=np.array([mean(u[i,j],m[t],z) for z in zs]); r0=np.array([mean(u[i,j],0.0,z) for z in zs])
    print("pair",(i,j),"m=%.4f"%m[t],"mean over the line:",np.round(r,6),"spread %.1e; with m=0 the spread is %.1f"%(np.ptp(r),np.ptp(r0)))
