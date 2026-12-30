# Curated by Paata Ivanisvili
# Theorem 1.4 on E=[0,1]: prescribed masses, one interval A_j=[p_j,q_j] near each z_j; own implementation of Sections 4.3 and 4.4.
# With x=p+(q-p)(1-cos th)/2 the density is beta_j=(q-p)/(2 pi)*(lambda_j-cos th)*rest(x) dth, 0<th<pi.
import numpy as np
def run(zs,ms,s=0.01,ratio=0.02,K=4001):
    zs=np.array(zs,complex); ms=np.array(ms,complex); n=len(zs); p=zs.real+s; q=p+s*ratio
    b=lambda j,z: np.log((z-p[j]+0j)/(z-q[j]+0j)); db=lambda j,z: 1/(z-p[j])-1/(z-q[j])
    mt=ms.copy(); u=np.zeros(n,complex)
    for it in range(500):
        lam=np.array([2*u[j]/db(j,zs[j]) for j in range(n)]); Phi=lambda c,z: np.cosh(b(c,z)/2)+lam[c]*np.sinh(b(c,z)/2)
        dPhi=lambda c,z: db(c,z)/2*(np.sinh(b(c,z)/2)+lam[c]*np.cosh(b(c,z)/2))
        P=np.array([np.prod([Phi(c,zs[j]) for c in range(n)]) for j in range(n)]); R=np.array([sum(dPhi(c,zs[j])/Phi(c,zs[j]) for c in range(n)) for j in range(n)])-u
        nu=np.array([-sum(mt[i]/(zs[j]-zs[i]) for i in range(n) if i!=j)/mt[j] for j in range(n)])-R; nm=ms/P
        err=max(abs(nu-u).max(),abs(nm-mt).max()); u,mt=nu,nm
        if err<1e-14: break
    th=(np.arange(K)+0.5)*np.pi/K; X=[p[j]+(q[j]-p[j])*(1-np.cos(th))/2 for j in range(n)]
    rest=lambda j,x: sum(mt[i]/(x-zs[i]) for i in range(n))*np.prod([Phi(c,x) for c in range(n) if c!=j] or [np.ones_like(x,complex)],axis=0)
    W=[(q[j]-p[j])/(2*np.pi)*(lam[j]-np.cos(th))*rest(j,X[j])*np.pi/K for j in range(n)]
    atoms=lambda z,j: sum(ms[i]/(z-zs[i]) for i in range(n) if i!=j)
    f=[atoms(zs[j],j)+sum((W[c]/(zs[j]-X[c])).sum() for c in range(n)) for j in range(n)]; pv=[]
    for j in range(n):
        k=int(0.37*K); t0=th[k]+np.pi/K/2; x0=p[j]+(q[j]-p[j])*(1-np.cos(t0))/2; h=lambda t: (lam[j]-np.cos(t))*rest(j,p[j]+(q[j]-p[j])*(1-np.cos(t))/2)
        own=(1/np.pi)*((h(th)-h(np.array([t0]))[0])/(np.cos(th)-np.cos(t0))).sum()*np.pi/K        # p.v. int dth/(cos th-cos t0)=0
        pv.append(abs(atoms(x0,-1)+own+sum((W[c]/(x0-X[c])).sum() for c in range(n) if c!=j))/abs(sum(ms[i]/(x0-zs[i]) for i in range(n))))
    print('masses',[complex(m) for m in ms],'sigma',np.round(sum(ms[i]*ms[j] for i in range(n) for j in range(i)),6)); print('  iterations',it,' field without beta',[round(abs(atoms(zs[j],j)),3) for j in range(n)],' with beta',['%.1e'%abs(x) for x in f],' p.v. on A_j (relative)',['%.1e'%x for x in pv],' |beta| = %.4f'%sum(abs(w).sum() for w in W))
run([.3,.7],[1,1]); run([.3,.7],[1+1j,2j]); run([.2,.5,.9],[1,1j,-2]); run([.2,.45,.6,.9],[1,1,np.exp(2j*np.pi/3),np.exp(4j*np.pi/3)]); run([.3,.7],[1,1],s=0.001)
