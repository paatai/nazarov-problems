# Curated by Paata Ivanisvili
# Independent floating-point test of the certificates of format 4, from the definitions (evidence only, not part of the proof).
# (1) mean of Psi >= 0 for bodies of revolution in the covariance position (no solutions; the moment terms m3,m5,k0 are removed, the other mean relations do not use the equation), all functions by quadrature;
# (2) Psi < 0 at random points (x,z,t,Y,M z,M f,T_k,y,sig,zeta) that satisfy the pointwise inequalities of a solution.
# usage: python3 check_direct4.py step file ...
import sys; import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"search4"))
from check_direct import Body
import numpy as np
LOC=['eta','lam','gam','mu','beta','b4','zc','yu','yl']
def read(fn):
    tok=[t for l in open(fn) if not l.startswith('#') for t in l.split()]; pos=0; out=[]
    def I(k):
        nonlocal pos
        r=[int(t) for t in tok[pos:pos+k]]; pos+=k; return r
    def F(k):
        nonlocal pos
        r=np.array([float(t) for t in tok[pos:pos+k]]); pos+=k; return r
    while pos<len(tok):
        fm,n,k,p,nz,nf,G,npx,npb,nT=I(10); assert fm==4; D=dict(n=n,k=k,p=p,nT=nT); D['cell']=F(4); D['c']=F(2); D['r'],D['R'],D['lg'],D['hg'],D['hs'],D['q0'],D['q1']=F(7); D['ex']=I(k); D['cen']=F(k); D['T0']=F(k*k).reshape(k,k); D['T1']=F(k*k).reshape(k,k); D['SG']=F(k*p).reshape(k,p); D['QQ']=F(p*p).reshape(p,p); D['lin']=F(2*(p+1)).reshape(p+1,2); D['m3']=F(2); D['m5']=F(2); D['k0']=F(2)
        D['N'],g0,g1,D['om'],D['kg'],D['pYY'],D['pY1'],D['p11'],D['tj']=F(9); D['gY']=(g0,g1); D['yb']=F(4); D['px']=I(npx); D['psi0']=F(1)[0]; D['psi']=F(npx); D['pb']=I(npb); D['bb']=F(npb); D['y0']=F(npb); D['xiz']=F(nz); D['xif']=F(nf); D['xg']=F(G+1); F((G+1)*(9+2*nz+nf)); D['dk']=[]; D['dl']=[]; D['W']=[]
        for q in range(nT): kq,nl=I(2); D['dk'].append(kq); D['dl'].append(F(2*nl).reshape(-1,2)); D['W'].append(F(k+1)); F(nl*(G+1))
        out.append(D)
    return out
def Psi(D,i,e,c,gm=None):
    """Psi_i from its definition; e: x, v=(d,t,Y,Mz-1..,Mf-1..), T (list of T_k), y,s,zeta; c: value of the section constant in w=c x-z and in c b; gm: true mean of rho^(n+2) (then the moment terms are omitted)"""
    n,k,p,nT=D['n'],D['k'],D['p'],D['nT']; m=n-1; ke=k-nT; x=e['x']; V=e['v']; phi=np.array([x**(-a*1.0) for a in D['ex']]); g=phi-D['cen'][:,None]; dP=np.array([-a*x**(-a-1.0) for a in D['ex']]); w=c*x-(1+V[0]); gg=x**(-(n+2.0)); y4=x**(-(n+4.0)); dg=max(D['hg']-D['cen'][1],D['cen'][1]-D['lg'],0)
    s=np.einsum('ia,ij,ja->a',g,D['T0'],g)+np.einsum('ia,ij,ja->a',V,D['QQ'],V)+2*np.einsum('ia,ij,ja->a',g,D['SG'],V)+D['lin'][0,i]*(x**(-m*1.0)-1)+D['lin'][1:,i] @ V-D['om']*gg*V[2]**2+2*D['gY'][i]*g[1]*V[2]+D['kg']*(dg**2 if gm is None else (gm-D['cen'][1])**2)
    if gm is None: s=s-D['m3'][i]*x**(-n*1.0)-D['m5'][i]*gg+D['k0'][i]
    ps=D['psi0']+sum(q*x**(-a*1.0) for a,q in zip(D['px'],D['psi'])); dps=sum(-a*q*x**(-a-1.0) for a,q in zip(D['px'],D['psi'])); s=s+ps*V[1]+dps*e['s']-D['N']*(V[0]*V[1]+e['zeta'])
    pw=lambda co: (sum(q*x**(-a*1.0) for a,q in zip(D['pb'],co)),sum(-a*q*x**(-a-1.0) for a,q in zip(D['pb'],co))); b,db=pw(D['bb']); y0,dy0=pw(D['y0']); s=s+m*x*(b*w+y0)-(db*w+c*b+dy0)*e['y']+b*e['s']+e['y']*np.einsum('ia,ij,ja->a',dP,D['T1'],dP)
    s=s+D['p11']*((n+1)/(n+3)*(n+8)/(n+2)*D['hs']*gg-y4)-D['pYY']*y4*V[2]**2-2*D['pY1']*y4*V[2]
    for q in range(nT): W=D['W'][q]; s=s+(W[0]+W[1:] @ g)*e['T'][q]-W[0]*phi[ke+q]-D['cen'][ke+q]*(W[2:] @ g[1:])
    return s
def lowf(x,r,xi,m): q=r*x; return np.where(q<xi,(r/(np.minimum(q,1)*xi+np.sqrt(np.maximum(1-q*q,0))*np.sqrt(1-xi*xi)))**m,r**m)
def points(D,N,rng,th):
    n=D['n']; m=n-1; r,R=D['r'],D['R']; c=(1-th)*D['c'][0]+th*D['c'][1]; x=np.exp(rng.uniform(np.log(1/R),np.log(1/r),N)); pw=lambda q: rng.uniform(0,1,N)**rng.choice(q,N); J=np.minimum(R,r*r*x+np.sqrt(np.maximum(0,(R*R-r*r)*(1-(r*x)**2)))); z=c/J+(c*x-c/J)*pw([.3,1,3]); w=c*x-z; ymax=r**-2-x*x; zm=z*z*(R*R*x*x-1); smin=z*w/c; ok=smin**2<=ymax*zm
    lo=smin**2/np.maximum(zm,1e-300); y=lo+(ymax-lo)*pw([.2,1,4]); smax=np.sqrt(np.maximum(y*zm,0)); s=smin+(smax-smin)*pw([1,4,50]); zl=s*s/np.maximum(y,1e-300); ze=zl+(zm-zl)*pw([1,4,50]); t=np.minimum((n-3+2*(R*x)**2)*z,m*z+2*ze/z)-rng.exponential(1,N)*rng.choice([0,1,10],N)
    yl,yu=D['yb'][2]+D['yb'][3]*c,D['yb'][0]+D['yb'][1]*c; V=[z-1,t,yl+(yu-yl)*rng.uniform(0,1,N) if rng.uniform()<.3 else np.clip(rng.normal(0,1,N)*rng.choice([.1,1],N),yl,yu)]
    for q in D['xiz']: a,b=c/R-1,c*x/q-1; V.append(a+(b-a)*pw([.2,1,4]))
    for q in D['xif']: V.append(lowf(x,r,q,m)-1+rng.exponential(1,N)*rng.choice([0,.3,3],N))
    T=[(D['dl'][q][:,0,None]*c+D['dl'][q][:,1,None]*z).min(axis=0)*(1-pw([1,5,.2])*rng.choice([0,1],N)) for q in range(D['nT'])]; return dict(x=x[ok],v=np.array(V)[:,ok],T=[q[ok] for q in T],y=y[ok],s=s[ok],zeta=ze[ok]),c
RADS=[("smooth bump",lambda T: 1+.05*np.exp(-8*(1-T*T))),("double cone",lambda T: 1/(np.sqrt(1-T*T)+.45*np.abs(T))),("cylinder",lambda T: np.minimum(1/np.sqrt(np.maximum(1-T*T,1e-12)),3.0/np.maximum(np.abs(T),1e-12))),("l4 revolution",lambda T: ((1-T*T)**2+T**4)**(-.25)),("l1.5 revolution",lambda T: ((1-T*T)**.75+np.abs(T)**1.5)**(-1/1.5)),("ball with caps cut",lambda T: np.minimum(1.0,.6/np.maximum(np.abs(T),1e-12))),("P4 type",lambda T: 1+.05*(35*T**4-30*T**2+3)/8)]
if __name__=="__main__":
    print("# Curated by Paata Ivanisvili"); rng=np.random.default_rng(7); step=int(sys.argv[1])
    for fn in sys.argv[2:]:
        L=read(fn)[::step]; n=L[0]['n']; m=n-1; worst=-1e99; cnt=0
        for D in L:
            for th in (0.0,.5,1.0):
                e,c=points(D,4000,rng,th); v=(1-th)*Psi(D,0,e,D["c"][0])+th*Psi(D,1,e,D["c"][1]); f=e['x']**(-m*1.0); v=v/(1+f+D['q0']*f*f); worst=max(worst,float(v.max())); cnt+=len(v)
        print("%s: %d certificates; largest Psi/weight at %d random admissible points: %.3e  (must be < 0)"%(fn,len(L),cnt,worst),flush=True)
        for nm,rad in RADS:
            B=Body(n,rad,'cov',N=160); A=(B.w*B.rho**n).sum(); Eg=(B.w*B.rho**(n+2)).sum(); s2=Eg/A; c=max(1.0,(B.z/B.x).max()*(1+1e-9)); vals=[]
            for D in L:
                if D['r']>B.rho.min() or D['R']<B.rho.max() or D['hs']<s2 or D['hg']<Eg: continue
                e=dict(x=B.x,v=np.array([B.z-1,B.t,B.Y]+[B.latz(q) for q in D['xiz']]+[B.latf(q) for q in D['xif']]),T=[B.Tk(k) for k in D['dk']],y=B.dx**2,s=B.dx*B.dz,zeta=B.dz**2)
                for i in (0,1): v=Psi(D,i,e,c,Eg); vals.append((B.w*v).sum()/(B.w*np.abs(v)).sum())
            print("   %-20s rho in [%.3f,%.3f] A=%.4f s=%.4f tests %d smallest E Psi/E|Psi| = %s  (must be >= 0)"%(nm,B.rho.min(),B.rho.max(),A,s2**.5,len(vals),("%.3e"%min(vals)) if vals else "-"),flush=True)
