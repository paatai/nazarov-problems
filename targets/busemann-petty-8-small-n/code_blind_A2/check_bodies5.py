# Curated by Paata Ivanisvili
"""Floating-point test (evidence only) of every step of the proof of Theorem B_5 on origin-symmetric polytopes in R^5, put into isotropic position.
Integrals over S^4 by quasi-random points; sections A_K(u) by integration of rho^4 over the great sphere orthogonal to u.
Last columns: the function F of the cell of the certificate which contains (lambda,N,r0) of the body; the proof says V-v-v E Gamma >= E F(rho) > 0."""
import numpy as np, itertools, json
from scipy.spatial import ConvexHull
from scipy.stats import qmc, norm
rng=np.random.default_rng(11); E=np.mean
def sphere(n,d,seed): g=norm.ppf(np.clip(qmc.Sobol(d,seed=seed).random_base2(int(np.log2(n))),1e-12,1-1e-12)); return g/np.linalg.norm(g,axis=1)[:,None]
WW=sphere(2**15,5,1); UU=sphere(2**9,5,2); V4=sphere(2**11,4,3); T=np.linspace(0,1,4001)          # T=1-c
M0=(1+T+T**2+T**3+T**4)/5; M2=(1+3*T+6*T**2+10*T**3+15*T**4)/105; BC=(8*np.sqrt(7)/15*np.sqrt(M2)/M0**1.5)[::-1]; HC=np.sqrt(M0/M2)[::-1]
def Gam(a,x): y=np.maximum(x,1/a); return a**6*(1-y)+(1-y**-5.)/5
Z=json.load(open('certificate5.json')); S=Z['strips']
def cellF(lam,N,r0,x):
    """E F(rho), E Q-Qbar, -Pbar-E Q for the cell containing (lam,N,r0); x: sample of rho"""
    c=[c for c in Z['cells'] if c['l1']<=lam<=c['l2'] and c['N1']-1e-4<=N<=c['N2']+1e-4 and c['ra']<=r0*(1+1e-3) and (c['rb'] is None or r0<=c['rb'])]
    if not c or c[0]['kind']!='cell': return ('no cell' if not c else c[0]['kind']),np.nan,np.nan,np.nan
    c=c[0]; ra=c['ra']; om=lambda t:np.sqrt(ra)*(2/3*(ra+t)**1.5-2*ra*np.sqrt(ra+t)); W=om(x)-om(1.); y=x**4-1; X=x**7-1; Q=np.sqrt(ra/(1+ra))/4*y-W; Nh=c['Nh']; k,k0,d,d0,mu=c['F'][:5]; de,_,ga=c['g']; b=c['rb']
    G=[x**5-c['N2'],c['N1']-x**5,x**7-c['l2']*x**5,c['l1']*x**5-x**7,(1.5*(2/3+b-2*b*b+b**3/3+2*b*np.log(b))-np.maximum(1-x,0)**2) if b else 0*x]
    F=1+28*(W-c['w0'])**2-28*c['hh']**2-18*(W-k*X-k0)**2-Nh**.8-.8*Nh**-.2*(x**5-Nh)-c['N2']**.8*(de+ga/64*(y*y+3*(y-d*X-d0)**2))-mu*y+sum(p*g for p,g in zip(c['F'][5:],G))
    return 'cell',E(F),E(Q)-c['Q'][0],-c['P'][0]-E(Q)
def body(P):
    P=np.vstack([P,-P]); H=ConvexHull(P); Q=P[H.simplices]; d=abs(np.linalg.det(Q)); s=Q.sum(1); M=(np.einsum('k,kia,kib->ab',d/120,Q,Q)+np.einsum('k,ka,kb->ab',d/120,s,s))/42; return P@np.linalg.cholesky(np.linalg.inv(M))
def test(name,P):
    P=body(P); H=ConvexHull(P); n,h=H.equations[:,:5],-H.equations[:,5]; _,i=np.unique(np.round(np.c_[n,h],9),axis=0,return_index=True); n,h=n[i],h[i]
    def rho(w):
        out=np.empty(len(w)); ix=np.empty(len(w),int)
        for k in range(0,len(w),4096): z=(w[k:k+4096]@n.T)/h; ix[k:k+4096]=z.argmax(1); out[k:k+4096]=1/z.max(1)
        return out,ix
    r,ix=rho(WW); kap=E(r**4)**-.25; r=r*kap; hf=h*kap; Pk=P*kap; k5=8*np.pi**2/15; N=H.volume*kap**5/k5; V=H.area*kap**4/(5*k5); v=N**.8; lam=E(r**7)/E(r**5); r0=hf.min(); th=N/np.sqrt(lam)
    st=[s for s in S if s['l1']<=lam<=s['l2']][0]; Nlo=-st['lo'][0] if st['lo'] else 1.; Nhi=st['hi'][0]
    om=lambda x:np.sqrt(r0)*(2/3*(r0+x)**1.5-2*r0*np.sqrt(r0+x)); W=om(r)-om(1.); X=r**7-1; y=r**4-1
    def deg2(g): A=np.einsum('k,ki,kj->ij',g,WW,WW)/len(g); A-=np.eye(5)*np.trace(A)/5; return 17.5*(A**2).sum()
    a=np.empty(len(UU))
    for k,u in enumerate(UU): q,_=np.linalg.qr(np.c_[u,np.eye(5)[:,np.argsort(abs(u))[:4]]]); a[k]=E((rho(V4@q[:,1:].T)[0]*kap)**4)
    hu=(UU@Pk.T).max(1); c=np.interp(a/th,BC,HC); low=np.sqrt(lam/7)*c; EG=E(Gam(a,hu/N**.2)); D=V-1
    row=dict(lam=lam,N=N,r0=r0,r0min=r0/np.sqrt(3*lam/7),rmax=r.max()/np.sqrt(3*lam),X2=deg2(X)/X.var(),amin=a.min()/(th*BC[0]),amax=a.max()/(th*BC[-1]),h=(hu/low).min(),L4=(28*W.var()-18*deg2(W))/D,L5=E((a-1)**2)/((y.var()+3*deg2(y))/64),lhs=V/v-1,EG=EG,gap=V-v-v*EG,EF=0.,Nok=float(Nlo-2e-3<=N<=Nhi+2e-3))
    kd,row['EF'],row['Q'],row['P']=cellF(lam,E(r**5),r0,r); row['kind']=kd if isinstance(kd,str) else ''
    print('%-20s'%name,' '.join(('%s=%s' if isinstance(q[1],str) else '%s=%.4g')%q for q in row.items()),flush=True); return row
if __name__=='__main__':
    I=np.eye(5); C5=np.array(list(itertools.product([1,-1],repeat=5)),float); C4=np.array(list(itertools.product([1,-1],repeat=4)),float); R=[]
    R.append(test('cube',C5)); R.append(test('cross-polytope',I)); R.append(test('double cone/cube',np.vstack([np.c_[C4,0*C4[:,:1]],[[0,0,0,0,3.]]]))); s4=sphere(64,4,5)
    R.append(test('double cone/ball',np.vstack([np.c_[s4,0*s4[:,:1]],[[0,0,0,0,1.5]]]))); R.append(test('ball x I',np.vstack([np.c_[s4,1+0*s4[:,:1]],np.c_[s4,-1+0*s4[:,:1]]])))
    R.append(test('D5 roots',np.array([I[i]+s*I[j] for i in range(5) for j in range(i) for s in (1,-1)]))); a=np.linspace(0,2*np.pi,12,endpoint=False); D2=np.c_[np.cos(a),np.sin(a)]; o=np.array([[1.],[-1.]])
    R.append(test('disc x cube',np.array([np.r_[p,q] for p in D2 for q in itertools.product([1,-1],repeat=3)]))); b=sphere(64,5,9)
    for s in (1.15,1.35,1.6,2.): R.append(test('ball + spike %.2f'%s,np.vstack([b,[[s,0,0,0,0]]])))
    R.append(test('ball + 5 spikes 1.5',np.vstack([b,1.5*I]))); R.append(test('ball + 16 spikes',np.vstack([b,1.4*C5[:16]/np.sqrt(5)])))
    for m in (6,8,12,20,40):
        for _ in range(4): R.append(test('random %d'%m,rng.normal(size=(m,5))*np.exp(rng.normal(size=(m,1))*.3)))
    g=lambda k,f:f(x[k] for x in R); print('bodies %d; must be >=1: min r0/min allowed %.4f, min h/lower bound %.4f, min a/(theta b(0)) %.4f; must be <=1: max rho/allowed %.4f, a/(theta b(1)) %.4f, Lemma 4 %.4f, Lemma 5 %.4f; degree 2 part of rho^7 (0): %.1e; N in range: %s'%(len(R),g('r0min',min),g('h',min),g('amin',min),g('rmax',max),g('amax',max),g('L4',max),g('L5',max),g('X2',max),all(x['Nok'] for x in R)))
    R1=[x for x in R if x['kind']=='cell']; print('cells of the certificate: %d bodies; V-v-v E Gamma-E F must be >=0: min %.4f; min E F %.4f; E Q-Qbar, -Pbar-E Q must be <=0: max %.2e %.2e; kinds:'%(len(R1),min(x['gap']-x['EF'] for x in R1),min(x['EF'] for x in R1),max(x['Q'] for x in R1),max(x['P'] for x in R1)),sorted(set(x['kind'] for x in R)))
    print('smallest V/v-1-E Gamma: %.4f; largest E Gamma/(V/v-1): %.4f'%(min(x['lhs']-x['EG'] for x in R),max(x['EG']/x['lhs'] for x in R)))
