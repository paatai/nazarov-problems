# Curated by Paata Ivanisvili
# four-point dual SDP at d=infinity
import numpy as np, itertools, sys, time
from scipy.special import gammaln
s=float(sys.argv[1]); sig=float(sys.argv[2]); U0=float(sys.argv[3]); rad=int(sys.argv[4]); K=int(sys.argv[5]); ng=int(sys.argv[6])
W0=(1.5*s-4*U0)/3
# shifts: vectors in units sig: (d1..d4; e1,e2,e3) sum zero
rng=range(-rad,rad+1)
perms=list(itertools.permutations(range(4)))
pairs={frozenset((0,1)):0,frozenset((2,3)):0,frozenset((0,2)):1,frozenset((1,3)):1,frozenset((0,3)):2,frozenset((1,2)):2}
def act(p,v):
    u=[0]*4
    for i in range(4): u[p[i]]=v[i]
    w=[0]*3
    for (a,b),k in (((0,1),0),((0,2),1),((0,3),2)): w[pairs[frozenset((p[a],p[b]))]]=v[4+k]
    return tuple(u)+tuple(w)
orb={}
maxabs=int(sys.argv[7]) if len(sys.argv)>7 else 4
for d in itertools.product(rng,repeat=6):
    e3=-sum(d)
    if abs(e3)>rad: continue
    v=tuple(d)+(e3,)
    if sum(abs(x) for x in v)>maxabs: continue
    u=[U0+sig*x for x in v[:4]]+[W0+sig*x for x in v[4:]]
    if min(u)<0 or max(u[:4])>s/2+1e-9 or max(u[4:])>s/2+1e-9: continue
    o=frozenset(act(p,v) for p in perms); key=min(o)
    orb[key]=sorted(o)
keys=sorted(orb); print('s',s,'U0,W0',U0,W0,'orbits',len(keys),flush=True)
def logE(ex,v1,v2,v3,v4,p12,p13,p14):
    return -(ex[0]*np.log(v1)+ex[1]*np.log(v2)+ex[2]*np.log(v3)+ex[3]*np.log(v4)+ex[4]*np.log(p12)+ex[5]*np.log(p13)+ex[6]*np.log(p14))
def exps(v): return np.array([U0+sig*x for x in v[:4]]+[W0+sig*x for x in v[4:]])
# PSD blocks: base points 1,4 with c14=w=1; y=2 has weights (a1,a4), z=3 has (b1,b4)
span=float(sys.argv[8]) if len(sys.argv)>8 else 1.2
g=np.exp(np.linspace(-span,span,ng)); A1,A4=[x.ravel() for x in np.meshgrid(g,g,indexing='ij')]; n=len(A1)
w=1.0
a1=A1[:,None]; a4=A4[:,None]; b1=A1[None,:]; b4=A4[None,:]
v1=a1+b1+w; v2=a1+a4+0*b1; v3=b1+b4+0*a1; v4=w+a4+b4; p12=b1+w+a4; p13=a1+w+b4; p14=a1+b1+a4+b4
base=np.array([U0]*4+[W0]*3); Lb=logE(base,v1,v2,v3,v4,p12,p13,p14); dg=np.exp(-np.diag(Lb)/2); 
def blocks(v):
    ex=exps(v); L=np.exp(logE(ex,v1,v2,v3,v4,p12,p13,p14))*dg[:,None]*dg[None,:]
    out=[]
    # coefficient of gamma^k of (v1-2g)^-u1 (p14-2g)^-w3, rescaled by 1/(k! ...) positive factor
    c1=[1.0]; c2=[1.0]
    for i in range(1,K+1): c1.append(c1[-1]*(ex[0]+i-1)/i*2/v1); c2.append(c2[-1]*(ex[6]+i-1)/i*2/p14)
    for k in range(K+1): out.append(L*sum(c1[i]*c2[k-i] for i in range(k+1)))
    return out
t0=time.time()
Mlist=[]
for key in keys:
    acc=[0]*(K+1)
    for v in orb[key]:
        b=blocks(v); acc=[acc[k]+b[k] for k in range(K+1)]
    Mlist.append([(m+m.T)/2 for m in acc])
M=np.array(Mlist)   # (nu,K+1,n,n)
scal=np.array([np.abs(M[:,k]).max() for k in range(K+1)]); M=M/scal[None,:,None,None]
cn=np.sqrt((M[:,0]**2).sum(axis=(1,2)))
# flux equalities: triple (1,2,4): c12=a,c14=ww,c24=e ; z=3 attached to 1 with weight b
lb=np.linspace(-9,9,721); B=np.exp(lb); wb=B*(lb[1]-lb[0])
sh=np.exp(np.linspace(-1.6,1.6,7)); rows=[]
for a in sh:
    for e in np.concatenate([[0.02],sh]):
        ww=1.0; r=[]
        x1=a+B+ww; x2=a+e+0*B; x3=B; x4=ww+e+0*B; q12=B+ww+e; q13=a+ww+0*B; q14=a+B+e
        lbz=logE(base,x1,x2,x3,x4,q12,q13,q14)+(s-1)/2*np.log(B); nm=np.sum(np.exp(lbz)*wb*(2*U0/x1+2*W0/q14))
        for key in keys:
            t=0
            for v in orb[key]:
                ex=exps(v); f=np.exp(logE(ex,x1,x2,x3,x4,q12,q13,q14)+(s-1)/2*np.log(B))*(2*ex[0]/x1+2*ex[6]/q14); t+=np.sum(f*wb)
            r.append(t/nm)
        rows.append(r)
Q=np.array(rows)/cn[None,:]; M=M/cn[:,None,None,None]
u_,sv,vt=np.linalg.svd(Q); print('singular values of flux map',np.array2string(sv,precision=1,max_line_width=200)); 
np.savez('/tmp/w/four_%g.npz'%s,M=M,Q=Q,keys=np.array(keys)); print('built',round(time.time()-t0),'n',n,flush=True)
sys.exit()
tol=1e-7; rk=(sv>tol*sv[0]).sum(); Nul=vt[rk:].T; print('null dimension',Nul.shape[1])
if Nul.shape[1]>0:
    MN=np.tensordot(Nul.T,M,1)  # (m,K+1,n,n)
    x=cp.Variable(Nul.shape[1]); lam=cp.Variable(); cons=[cp.norm(x,2)<=1]
    # reduce block size by projecting to the leading eigenvectors of the sum of squares
    for k in range(K+1):
        S=sum(m @ m for m in MN[:,k]); ev,V=np.linalg.eigh(S); V=V[:,ev>1e-12*ev[-1]]; r=V.shape[1]
        G=np.array([V.T @ m @ V for m in MN[:,k]]); print('block',k,'rank',r)
        ex=cp.reshape(G.reshape(G.shape[0],-1).T @ x,(r,r),order='F')
        cons.append((ex+ex.T)/2-lam*np.eye(r)>>0)
    pr=cp.Problem(cp.Maximize(lam),cons); pr.solve(solver=cp.CLARABEL); print('max min-eig',lam.value,pr.status,'time',round(time.time()-t0))
    xs=x.value; print('norm x',np.linalg.norm(xs)); 
    for k in range(K+1): print(k,np.array2string(np.linalg.eigvalsh(np.tensordot(xs,MN[:,k],1))[[0,1,2,-2,-1]],precision=3))
