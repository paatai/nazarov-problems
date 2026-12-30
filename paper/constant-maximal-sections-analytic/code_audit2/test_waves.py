# Curated by Paata Ivanisvili
# Proposition 9.2(b): explicit example with J = 6, eta = 0.1, M = 300, frequencies k nu_ij (|k|<=8) and all other nu with |nu|<=2.
# The fixed point equation (9.7) is iterated on this finite set; then (9.1) is tested directly: Gaussian averages of (d_u g - m(u))^2 along the lines <v,u> = z.
import numpy as np, itertools
rng=np.random.default_rng(4); J=6; eta=.1; M=300.; Kmax=8
x=np.sort(rng.normal(size=J)*2)[::-1]; y=rng.normal(size=J)*2
e=np.eye(J,dtype=int); nuij={(i,j):e[i]-e[j] for i in range(J) for j in range(i+1,J)}
S={}
for (i,j),v in nuij.items():
    for k in range(-Kmax,Kmax+1):
        if k: S[tuple(k*v)]=(i,j,k)
for v in itertools.product(range(-2,3),repeat=J):
    if sum(v)==0 and 0<sum(abs(a) for a in v)<=4 and v not in S: S[v]=None
keys=list(S); Nn=len(keys); idx={k:n for n,k in enumerate(keys)}; A=np.array(keys); xi=np.stack([A @ x,eta*(A @ y)],1); U=xi/np.linalg.norm(xi,axis=1)[:,None]
print('frequencies:',Nn,' min |xi| = %.3f'%np.linalg.norm(xi,axis=1).min())
trip=[(a,b,idx[tuple(A[a]+A[b])]) for a in range(Nn) for b in range(Nn) if tuple(A[a]+A[b]) in idx]; ta,tb,tc=np.array(trip).T
w=(U[ta]*U[tc]).sum(1)*(U[tb]*U[tc]).sum(1)
B=lambda q:np.bincount(tc,w*q[ta]*q[tb],Nn)
q=np.zeros(Nn)
for n,k in enumerate(keys):
    if S[k] and abs(S[k][2])==1: q[n]=S[k][2]
up=np.where(np.abs(U[:,1])>1e-12,np.sign(U[:,1]),np.sign(U[:,0])) # sign of m for the other directions
for it in range(60):
    b=B(q); new=q.copy(); m=np.zeros(Nn); mij={p:-.5*b[idx[tuple(v)]] for p,v in nuij.items()}
    for n,k in enumerate(keys):
        t=S[k]
        if t: m[n]=np.sign(t[2])*mij[t[:2]]
        else: m[n]=M*up[n]
        if not(t and abs(t[2])==1): new[n]=-b[n]/(2*m[n])
    d=abs(new-q).max(); q=new
    if d<1e-15: break
print('iterations %d, last change %.1e; m_ij between %.3f and %.3f (the paper: about -(J-2) = %d); q at 2nu_12, 3nu_12: %.4f %.4f'%(it+1,d,min(mij.values()),max(mij.values()),-(J-2),q[idx[tuple(2*nuij[0,1])]],q[idx[tuple(3*nuij[0,1])]]))
def linemean(u,mu,z,R=6e4,n=600001):
    s=np.linspace(-6*R,6*R,n); W=np.exp(-s*s/(2*R*R));W/=W.sum(); per=np.array([-u[1],u[0]]); c=q*(U @ u); al=xi @ u; be=xi @ per; dg=np.zeros(n)
    for cc,a,b in zip(c,al,be):
        if abs(cc)>1e-9: dg-=cc*np.cos(a*z+b*s)
    return (W*(dg-mu)**2).sum()
n12=idx[tuple(nuij[0,1])]; n25=idx[tuple(nuij[1,4])]; other=max((n for n in range(Nn) if not S[keys[n]]),key=lambda n:abs(q[n])); P=2*np.pi/np.linalg.norm(xi,axis=1)
for name,n in (('u_12',n12),('u_25',n25),('u_nu, nu not in K',other)):
    z=np.linspace(0,P[n],7)[:-1]; v=np.array([linemean(U[n],m[n],zz) for zz in z]); v0=np.array([linemean(U[n],-m[n],zz) for zz in z])
    print('direction %-18s m(u) = %9.3f: line means for 6 values of z: min %.6f max %.6f, variation %.1e; with the wrong sign of m: variation %.1e'%(name,m[n],v.min(),v.max(),np.ptp(v),np.ptp(v0)),flush=True)
