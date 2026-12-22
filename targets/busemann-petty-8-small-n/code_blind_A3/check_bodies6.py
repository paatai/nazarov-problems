# Curated by Paata Ivanisvili
"""Floating-point test (evidence only) of every step of the proof of Theorem A_6 on origin-symmetric polytopes in R^6, put into isotropic position.
Integrals over S^5 by quasi-random points; sections A_K(u) by integration of rho^5 over the great sphere orthogonal to u."""
import numpy as np, itertools, json, sys
from scipy.spatial import ConvexHull
from scipy.stats import qmc, norm
from search6 import Cell,capV,capb,BCU,HCU,KT,PS
rng=np.random.default_rng(6); E=np.mean
def sphere(n,d,seed): g=norm.ppf(np.clip(qmc.Sobol(d,seed=seed).random_base2(int(np.log2(n))),1e-12,1-1e-12)); return g/np.linalg.norm(g,axis=1)[:,None]
WW=sphere(2**15,6,1); UU=sphere(2**9,6,2); V5=sphere(2**11,5,3); Z=json.load(open('certificate6.json'))
def Gam(a,x):
    b=a**7; lo=np.full_like(b,.05); hi=np.full_like(b,20.)
    for _ in range(60): m=(lo+hi)/2; d=b*(m**5+m**7)<2; lo=np.where(d,m,lo); hi=np.where(d,hi,m)
    y=np.maximum((lo+hi)/2,x); return b*(1/y-y)+(1-y**-6.)/3
def body(P):
    P=np.vstack([P,-P]); H=ConvexHull(P); Q=P[H.simplices]; d=abs(np.linalg.det(Q)); s=Q.sum(1); M=(np.einsum('k,kia,kib->ab',d/720,Q,Q)+np.einsum('k,ka,kb->ab',d/720,s,s))/56; return P@np.linalg.cholesky(np.linalg.inv(M))
def cell_terms(r,x):
    """the function F of (6.1) or (7.1) at the sample x of rho, and the pieces of the proof"""
    s=Cell(r['l1'],r['l2'],r['N1'],r['N2']); x1,x2,dd,ep,ey=[r[k] for k in ('x1','x2','dd','ep','ey')]; X=lambda x:x**8-1; GG=lambda x:x**5-1-dd*X(x); BX=max(0,r['cX'][0]); BY=max(0,r['cY'][0]); v1,v2=r['N1']**(2/3),r['N2']**(2/3); z=np.array(r['z']); g=np.array(r['gl']); dg=np.diff(np.r_[0,g]); y=x**5-1; Yn=np.where(x>x2,GG(x2),GG(x)); Yf=abs(GG(x)-Yn); Xf=np.maximum(X(x)-X(x1),0)
    if r['kind']=='ball': de,al,gm=0.,0.,r['C']; k,k0,d0=r['k'],1.,0.; B1=-r['cd'][0]; low=x**4+8*(x**4-(1+B1)*x*x+B1); vb=1+2/3*(x**6-1); mu=16*(1-B1)/5; mom=0*x
    else: de,al,gm=r['g']; k,k0,d0,mu=r['F']; low=x**4+8*(x*x-r['w0'])**2-8*r['hh']**2; Nh=r['Nh']; vb=Nh**(2/3)+2/3*Nh**(-1/3)*(x**6-Nh); mom=s.G(x)@np.array(r['b'])
    low=low-5*(1+ep)*(x*x-k*np.minimum(X(x),X(x1))-k0)**2-100*(1+1/ep)*k*k*BX*Xf; U=9/1225*y*y+(1/25-9/1225)*((1+ey)*(Yn-d0)**2+20*(1+1/ey)*BY*Yf); st=0*x; tail=[]
    for xj,o,c in zip(r['lev'],r['om'],r['cM']): u=z*r['N2']**(1/6)/xj; ok=u<1; M=min(1,c[0]); B=(dg[ok]*capV(capb(M)+np.arccos(u[ok]))).sum(); st=st+o*B/M*(x>xj); tail.append(E(x>xj)-c[0])
    return dict(low=low,U=U,st=st,F=low-vb-v2*(de+gm*U)+v1*st-mu*y+mom,z=z,g=g,phi=(de,al,gm),Xf=E(Xf)-BX,Yf=E(Yf)-BY,tail=max(tail or [-1]),kind=r['kind'])
def test(name,P):
    P=body(P); H=ConvexHull(P); n,h=H.equations[:,:6],-H.equations[:,6]; _,i=np.unique(np.round(np.c_[n,h],8),axis=0,return_index=True); n,h=n[i],h[i]
    def rho(w):
        out=np.empty(len(w)); ix=np.empty(len(w),int)
        for k in range(0,len(w),2048): zz=(w[k:k+2048]@n.T)/h; ix[k:k+2048]=zz.argmax(1); out[k:k+2048]=1/zz.max(1)
        return out,ix
    x,ix=rho(WW); kap=E(x**5)**-.2; x=x*kap; hf=h*kap; N=E(x**6); lam=E(x**8)/N; s=np.sqrt(lam)/N; V2=E(x**6/hf[ix]**2); r0=hf.min()
    a=np.empty(len(UU))
    for k,u in enumerate(UU): q,_=np.linalg.qr(np.c_[u,np.eye(6)[:,np.argsort(abs(u))[:5]]]); a[k]=E((rho(V5@q[:,1:].T)[0]*kap)**5)
    hu=(UU@(P*kap).T).max(1); xu=hu/N**(1/6); H_=np.interp(a*s,BCU,HCU); EG=E(Gam(a,xu)); D=V2/N**(2/3)-1
    mom=max([E(x**(6+p))/(lam**(p/2)*N)/min(A+l*s for A,l in KT[p]) for p in PS if p>2]+[max(A-l*s for A,l in KT[1])*lam**.5*N/E(x**7)])
    c=[c for c in Z['cells'] if c['l1']<=lam<=c['l2'] and c['N1']<=N<=c['N2']]; row=dict(lam=lam,N=N,r0=r0/np.sqrt(3*lam/8),rmax=x.max()/np.sqrt(3.5*lam),h=(hu/(np.sqrt(lam/8)*H_)).min(),mom=mom,D=D,EG=EG)
    if c:
        t=cell_terms(c[0],x); de,al,gm=t['phi']; gu=np.r_[0,t['g']][np.searchsorted(t['z'],xu,side='right')]; row.update(V2=V2-E(t['low']),U=E(t['U'])-E((a-1)**2),Gam=(de+al*(a-1)+gm*(a-1)**2-gu-Gam(a,xu)).min(),Levy=E(gu)-E(t['st']),Xf=-t['Xf'],Yf=-t['Yf'],tail=-t['tail'],gap=V2-N**(2/3)*(1+EG)-E(t['F']),EF=E(t['F'])); row['kind']=t['kind']
    print('%-20s'%name,' '.join(('%s=%s' if isinstance(v,str) else '%s=%.4g')%(k,v) for k,v in row.items()),flush=True); return row
if __name__=='__main__':
    I=np.eye(6); C6=np.array(list(itertools.product([1,-1],repeat=6)),float); C5=np.array(list(itertools.product([1,-1],repeat=5)),float); R=[]; s5=sphere(32,5,5); b=sphere(32,6,9)
    R.append(test('cube',C6)); R.append(test('cross-polytope',I)); R.append(test('double cone/cube',np.vstack([np.c_[C5,0*C5[:,:1]],[[0,0,0,0,0,3.]]]))); R.append(test('double cone',np.vstack([np.c_[s5,0*s5[:,:1]],[[0,0,0,0,0,1.5]]])))
    R.append(test('D6 roots',np.array([I[i]+t*I[j] for i in range(6) for j in range(i) for t in (1,-1)]))); R.append(test('cylinder',np.vstack([np.c_[s5,1+0*s5[:,:1]],np.c_[s5,-1+0*s5[:,:1]]])))
    for t in (1.2,1.5,2.): R.append(test('ball + spike %.1f'%t,np.vstack([b,[[t,0,0,0,0,0]]])))
    R.append(test('ball + 6 spikes',np.vstack([b,1.6*I])))
    for m in (7,8,10,14,20):
        for _ in range(4): R.append(test('random %d'%m,rng.normal(size=(m,6))*np.exp(rng.normal(size=(m,1))*.3)))
    g=lambda k,f:f(x[k] for x in R if k in x); print('bodies %d; must be >=1: min rho/bound %.4f, h/bound %.4f; must be <=1: rho/upper bound %.4f, moments %.4f'%(len(R),g('r0',min),g('h',min),g('rmax',max),g('mom',max)))
    print('must be >=0 (smallest values): '+', '.join('%s %.2e'%(k,g(k,min)) for k in ('V2','U','Gam','Levy','Xf','Yf','tail','gap','EF')),'; bodies in cells: %d'%sum('gap' in x for x in R)); print('smallest V2/N^(2/3)-1-E Gamma: %.4f'%min(x['D']-x['EG'] for x in R))
