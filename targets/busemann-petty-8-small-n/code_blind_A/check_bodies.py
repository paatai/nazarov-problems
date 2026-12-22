# Curated by Paata Ivanisvili
"""Floating-point test (evidence only) of every step of the proof of Theorem B on origin-symmetric polytopes in R^4, put into isotropic position.
Integrals over S^3 by quasi-random points; sections A_K(u) by integration of rho^3 over the great sphere orthogonal to u."""
import numpy as np, itertools, sys
from scipy.spatial import ConvexHull
from scipy.stats import qmc, norm
rng=np.random.default_rng(7)
def sphere(n,d,seed):
    g=norm.ppf(np.clip(qmc.Sobol(d,seed=seed).random_base2(int(np.log2(n))),1e-12,1-1e-12)); return g/np.linalg.norm(g,axis=1)[:,None]
WW=sphere(2**15,4,1); UU=sphere(2**10,4,2); V3=sphere(2**10,3,3)
def om(x,r): return np.sqrt(r)*(np.sqrt(x*(r+x))-r*np.arcsinh(np.sqrt(x/r)))
def body(P):
    P=np.vstack([P,-P]); H=ConvexHull(P); T=P[H.simplices]; dets=abs(np.linalg.det(T)); vol=dets.sum()/24
    # second moment of the simplices conv(0,T): (sum_i x_i x_i^t + (sum x)(sum x)^t) * vol/((n+1)(n+2))
    s=T.sum(1); M=(np.einsum('k,kia,kib->ab',dets/24,T,T)+np.einsum('k,ka,kb->ab',dets/24,s,s))/30
    L=np.linalg.cholesky(np.linalg.inv(M)); return P@L
def test(name,P):
    P=body(P); H=ConvexHull(P); N=H.equations[:,:4]; h=-H.equations[:,4]; key=np.round(np.c_[N,h],9); _,i=np.unique(key,axis=0,return_index=True); N,h=N[i],h[i]
    def rho(w):
        out=np.empty(len(w)); idx=np.empty(len(w),int)
        for k in range(0,len(w),8192):
            z=(w[k:k+8192]@N.T)/h; idx[k:k+8192]=z.argmax(1); out[k:k+8192]=1/z.max(1)
        return out,idx
    r0,ix=rho(WW); kap=np.mean(r0**3)**(-1/3); rh=r0*kap; hh=h*kap; E=np.mean
    lam=E(rh**6)/E(rh**4); r=np.sqrt(lam/2); ca=hh[ix]/rh; V=E(rh**3/ca); D=V-1; S=H.area*kap**3/(2*np.pi**2); vol=H.volume*kap**4/(np.pi**2/2)
    dw2=r*rh/(r+rh)*rh**2*(1/ca**2-1); w=om(rh,r)-om(1,r); X=rh**6-1; y=rh**3-1
    def deg2(g): A=np.einsum('k,ki,kj->ij',g,WW,WW)/len(g); A-=np.eye(4)*np.trace(A)/4; return 12*(A**2).sum()
    # sections
    t=np.empty(len(UU))
    for k,u in enumerate(UU):
        q,_=np.linalg.qr(np.c_[u,np.eye(4)[:,np.argsort(abs(u))[:3]]]); t[k]=E((rho(V3@q[:,1:].T)[0]*kap)**3)-1
    A5=E((1+t)**5);A4=E((1+t)**4); J=np.log(A5)-1.25*np.log(A4); Lq=np.log(S)-.75*np.log(vol); Et2=E(t*t); tb=E(y*y)/25+16/225*deg2(y)
    row=dict(L=Lq,J=J,ratio=Lq/J,R=lam/2,rmin_over_r=hh.min()/r,rmax_over=np.linalg.norm(P,axis=1).max()*kap/(np.sqrt(5)*r),grad=E(dw2)/D,spec=E(dw2)/(24*w.var()-16*deg2(w)),x62=deg2(X)/X.var(),t2=Et2/tb,tmax=t.max(),V=V/S,e=E((rh-1)**2))
    print('%-22s'%name,' '.join('%s=%.4g'%kv for kv in row.items()),flush=True); return row
if __name__=='__main__':
    I=np.eye(4); C=np.array(list(itertools.product([1,-1],repeat=4)),float); R=[]
    if len(sys.argv)<2:                         # with an argument: only the second part
        R.append(test('cube',C)); R.append(test('cross-polytope',I)); R.append(test('24-cell',np.array([np.eye(4)[i]+s*np.eye(4)[j] for i in range(4) for j in range(i) for s in (1,-1)])))
        c3=np.array(list(itertools.product([1,-1],repeat=3)),float); sp=sphere(256,3,5)
        R.append(test('double cone/cube',np.vstack([np.c_[c3,0*c3[:,:1]],[[0,0,0,3.]]]))); R.append(test('double cone/ball',np.vstack([np.c_[sp,0*sp[:,:1]],[[0,0,0,1.5]]]))); R.append(test('cylinder ball x I',np.vstack([np.c_[sp,1+0*sp[:,:1]],np.c_[sp,-1+0*sp[:,:1]]])))
        a=np.linspace(0,2*np.pi,24,endpoint=False); D2=np.c_[np.cos(a),np.sin(a)]; R.append(test('disc x disc',np.array([np.r_[p,q] for p in D2 for q in D2]))); R.append(test('disc * disc (join)',np.vstack([np.c_[D2,0*D2],np.c_[0*D2,D2]])))
    b=sphere(128,4,9)
    for s in (1.15,1.35,1.6): R.append(test('ball + 1 spike %.2f'%s,np.vstack([b,[[s,0,0,0]]])))
    R.append(test('ball + 4 spikes 1.5',np.vstack([b,1.5*I]))); R.append(test('ball + 8 spikes 1.4',np.vstack([b,1.4*C/2])))
    Y=b[:,0]**4-0; R.append(test('degree 4 perturbation',b*(1+.08*(b**4).sum(1))[:,None]))
    for m in (5,6,8,12,20,40):
        for _ in range(6): R.append(test('random %d'%m,rng.normal(size=(m,4))*np.exp(rng.normal(size=(m,1))*.3)))
    print('smallest quotient L/J:',min(x['ratio'] for x in R),' max grad (must be <=1):',max(x['grad'] for x in R),' min spec (>=1):',min(x['spec'] for x in R),' max t2 (<=1):',max(x['t2'] for x in R),' min rmin/r (>=1):',min(x['rmin_over_r'] for x in R),' max rmax/(sqrt5 r) (<=1):',max(x['rmax_over'] for x in R),' R range:',min(x['R'] for x in R),max(x['R'] for x in R))
