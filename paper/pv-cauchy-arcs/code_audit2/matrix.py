# Curated by Paata Ivanisvili
# Theorem 1.2(b),(c), 1.3: null space of M(E) for E=p^{-1}(E_0) (dimension must be n_0), and for perturbed arcs; sign and formula for the positive solutions
import numpy as np
np.set_printoptions(precision=3,suppress=True)
def cont_roots(p,ts):
    # continuous branches of p(w)=t for t in ts (monic or not coefficients p high->low)
    out=[]; prev=None
    for t in ts:
        q=np.array(p,complex); q[-1]-=t; r=np.roots(q)
        if prev is not None:
            idx=[];left=list(range(len(r)))
            for z in prev:
                j=min(left,key=lambda k:abs(r[k]-z)); idx.append(j); left.remove(j)
            r=r[idx]
        out.append(r); prev=r
    return np.array(out).T
def gauss(n):
    x,w=np.polynomial.legendre.leggauss(n); th=(x+1)*np.pi/2; return np.cos(th)[::-1],(w*np.pi/2)[::-1],np.sin(th)[::-1]   # x=cos th, ds = sin th dth
def rho_plus(z0,arcs,k):
    pass
def edges_from(p,E0,n=120):
    X,W,S=gauss(n); ed=[]
    for a,b in E0:
        t=(a+b)/2+(b-a)/2*X; fine=np.linspace(-1,1,6001); 
        br=cont_roots(p,(a+b)/2+(b-a)/2*np.sin(np.pi/2*np.linspace(-1,1,6001)))
        for r in br:
            u=np.sin(np.pi/2*np.linspace(-1,1,6001)); zr=np.interp(X,u,r.real)+1j*np.interp(X,u,r.imag)
            tt=(a+b)/2+(b-a)/2*X
            for _ in range(6): zr=zr-(np.polyval(p,zr)-tt)/np.polyval(np.polyder(p),zr)
            dp=np.polyval(np.polyder(p),zr); dz=(b-a)/2/dp    # dz/dX
            ed.append((r[0],r[-1],zr,dz,W*S,r))
    return ed
def rho_e(z,a,b,arc):
    # branch of ((z-a)(z-b))^{1/2} with cut along arc: product of continued square roots along a path from infinity is avoided: use exp(1/2 int) formula
    # log((z-b)/(z-a)) = -int_arc dw/(z-w); q_e=exp(half)
    w=arc; dw=np.diff(w); mid=(w[1:]+w[:-1])/2
    I=np.array([np.sum(np.log((zz-w[:-1])/(zz-w[1:]))) for zz in np.atleast_1d(z)])
    return (z-a)*np.exp(-0.5*I)
def analyse(p,E0,arcs=None,label=''):
    ed=edges_from(p,E0) if arcs is None else arcs
    pts=[]; 
    for a,b,*_ in ed: pts+= [a,b]
    V=[]; deg=[]
    for z in pts:
        for i,v in enumerate(V):
            if abs(v-z)<1e-4: deg[i]+=1; break
        else: V.append(z); deg.append(1)
    odd=[v for v,d in zip(V,deg) if d%2]; k=len(odd)//2
    rows=[];wts=[];info=[]
    for i,(a,b,z,dz,wt,arc) in enumerate(ed):
        eps=1e-7; tau=dz/abs(dz); zz=z+1j*tau*eps*10
        r=np.ones(len(z),complex)
        for j,(a2,b2,_,_,_,arc2) in enumerate(ed): r*=rho_e(zz,a2,b2,arc2)
        for v,d in zip(V,deg): r/= (zz-v)**(d//2)
        # exact modulus and nearest square root
        ex=np.sqrt(np.prod([z-c for c in odd],axis=0)+0j); ex=np.where(abs(ex-r)<abs(ex+r),ex,-ex)
        h=np.array([1j/np.pi*z**j*tau/ex for j in range(k)]); ph=np.concatenate([h.imag,h.real]).T
        rows.append(ph); wts.append(abs(ex)*abs(dz)*wt); info.append((z,tau,ex,abs(dz)*wt))
    ph=np.concatenate(rows); w=np.concatenate(wts); A=np.sqrt(w)[:,None]*ph; nr=np.linalg.norm(A,axis=0); A=A/np.where(nr>1e-9*nr.max(),nr,nr.max()); u,ev,U=np.linalg.svd(A,full_matrices=False)
    print(label,'vertices',len(V),'edges',len(ed),'k',k,'log10 of the singular values:',np.round(np.log10(ev/ev[0]+1e-18),1))
    return ev,U,info,k
if __name__=='__main__':
    analyse([1,0,0],[(1,2.),(3,4.5)],label='z^2, 2 intervals on (0,oo): 4 real intervals, K=R(z), dimension 4:')
    analyse([1,0,0],[(-1,2.)],label='z^2 cross, n0=1:')
    analyse([1,0,0,0],[(1,2.)],label='z^3 one interval, 3 arcs, n0=1:')
    analyse([1,0,0,0],[(1,2.),(3,4.)],label='z^3 two intervals, 6 arcs, n0=2:')
    analyse([1,0.3+.2j,-1j,0],[(1,2.),(3,4.),(5,6.5)],label='general cubic, 3 intervals, 9 arcs, n0=3:')

    # perturbed: four real analytic arcs that are not such a preimage (dimension 0 or 1)
    ed=edges_from([1,0,0],[(1,2.),(3,4.5)]); f=lambda z:z+0.05j*z**2+0.02*z**3; df=lambda z:1+0.1j*z+0.06*z**2
    ed2=[(f(a),f(b),f(z),dz*df(z),wt,f(arc)) for a,b,z,dz,wt,arc in ed]
    analyse(None,None,ed2,label='image of the first set under a cubic map:')
