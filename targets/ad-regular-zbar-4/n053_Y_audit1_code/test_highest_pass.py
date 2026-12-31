# Curated by Paata Ivanisvili
# N053, hostile audit 1 of constructor_Y.md: numerical test of the integers (5.1), of formula (A) (for F=z and F=z^2) and of the sign (6.2)
# for C(z)=sum a_j/(z-p_j), a_j>0 (finitely many poles in the place of E; heights p=Re(e^{i phi}C) above the value 0 at infinity only).
import numpy as np, mpmath as mp, sys
mp.mp.dps=40
def setup(P,A,phi): 
    C=lambda z:sum(a/(z-p) for a,p in zip(A,P)); dC=lambda z:-sum(a/(z-p)**2 for a,p in zip(A,P)); return C,dC
def critical(P,A):
    num=np.poly1d([0j])
    for j in range(len(P)):
        q=np.poly1d([A[j]+0j])
        for i in range(len(P)):
            if i!=j: q=q*np.poly1d([1,-P[i]])**2
        num=num+q
    return num.roots
def polish(P,A,z,m):                  # Newton for C^{(m-1)}=0 (zero of C-w0 of order m)
    z=mp.mpc(z)
    for _ in range(80):
        s=sum(a/(z-p)**m for a,p in zip(A,P))/sum(-m*a/(z-p)**(m+1) for a,p in zip(A,P)); z-=s
        if abs(s)<mp.mpf(10)**-34: break
    return z
def ascend(P,A,phi,z,dirn):          # ODE l'=e^{-i phi}/C'(l) in double precision, end = index of the pole
    C,dC=setup(P,A,phi); z=complex(z)+dirn; e=np.exp(-1j*phi); f=lambda z:e/dC(z); x=0
    for _ in range(200000):
        dist=min(abs(z-p) for p in P); v=f(z); h=0.02*dist/max(abs(v),1e-300)
        k1=v;k2=f(z+h/2*k1);k3=f(z+h/2*k2);k4=f(z+h*k3); z+=h/6*(k1+2*k2+2*k3+k4)
        j=int(np.argmin([abs(z-p) for p in P])); d=abs(z-P[j]); sep=min(abs(P[i]-P[j]) for i in range(len(P)) if i!=j)
        if d<1e-3*sep and (np.exp(1j*phi)*C(z)).real>50*sum(abs(a) for a in A)/sep: return j
        if abs(z)>1e4: return -1
    return -2
def order(C,z,w0,scale):              # order of the zero of C-w0 at z
    v=[abs(C(z+scale*r)-w0) for r in (mp.mpf(1)/1000,mp.mpf(1)/2000)]; return int(round(float(mp.log(v[0]/v[1],2))))
def cost(P,A,phi,n,a0,M0):            # gap between the two groups of poles; max of p on the circle of contour() minus M0; largest frequency/r
    s=[(np.conj(n)*p).real for p in P]; y=[(np.conj(n)*p).imag for p in P]; lo=max(v for v in s if v<=a0); hi=min(v for v in s if v>a0); a=(lo+hi)/2; Rad=6*max(1,max(abs(v) for v in y))**2/(hi-lo)+3; c=n*(a+Rad)
    th=np.linspace(-np.pi,np.pi,20001); zz=c+Rad*np.exp(1j*th); k0=1-min(0.5,3/Rad); uu=np.linspace(-np.pi,np.pi,20001); zu=c-Rad*np.exp(1j*(uu-k0*np.sin(uu)))*n; return hi-lo,max((np.exp(1j*phi)*sum(aa/(zz-p) for aa,p in zip(A,P))).real)-M0,np.max(np.abs(np.gradient(sum(aa/(zu-p) for aa,p in zip(A,P)),uu)))
def contour(P,A,phi,n,a0,w0c,w0,r,M0,name):  # e^{-t w0} int_b e^{tC} dF, b = one big circle with exactly the poles {<n,p>>a0} inside; trapezoid rule, MPFR
    import gmpy2
    s=[(np.conj(n)*p).real for p in P]; y=[(np.conj(n)*p).imag for p in P]; lo=max(v for v in s if v<=a0); hi=min(v for v in s if v>a0); a=(lo+hi)/2; Rad=6*max(1,max(abs(v) for v in y))**2/(hi-lo)+3; c=n*(a+Rad)
    assert all((abs(p-c)<Rad)==(v>a0) for p,v in zip(P,s))
    th=np.linspace(-np.pi,np.pi,400001); zz=c+Rad*np.exp(1j*th); pmax=max((np.exp(1j*phi)*sum(aa/(zz-p) for aa,p in zip(A,P))).real); dig=int(50+1.05*r*max(0,pmax-M0)/2.3)
    gmpy2.get_context().precision=int(dig*3.33); G=gmpy2.mpc; pi=gmpy2.const_pi(); mpw=G(gmpy2.mpfr(mp.nstr(mp.re(w0),38)),gmpy2.mpfr(mp.nstr(mp.im(w0),38))); t=G(r)*gmpy2.exp(G(0,1)*gmpy2.mpfr(float(phi))); PP=[G(p) for p in P]; AA=[G(q) for q in A]; cc=G(complex(c)); old=None; k0=1-min(0.5,3/Rad); uu=np.linspace(-np.pi,np.pi,400001); zz=c-Rad*np.exp(1j*(uu-k0*np.sin(uu)))*n; NN=2**int(np.ceil(np.log2(4096+3*r*np.max(np.abs(np.gradient(sum(aa/(zz-p) for aa,p in zip(A,P)),uu))))))      # more nodes than the largest frequency, otherwise the doubling test can be fooled
    while True:                     # concentrate the nodes near the point of the circle next to the poles: theta=u-0.98 sin u style map
        tot=G(0)
        for k in range(NN):
            u=2*pi*k/NN; th=u-k0*gmpy2.sin(u); dth=1-k0*gmpy2.cos(u); e=-gmpy2.exp(G(0,1)*th)*G(complex(n)); z=cc+gmpy2.mpfr(Rad)*e; val=gmpy2.exp(t*(sum(q/(z-p) for q,p in zip(AA,PP))-mpw))
            tot+=val*(1 if name=="z" else 3*z*z+2*z)*G(0,1)*gmpy2.mpfr(Rad)*e*dth
        tot=tot*2*pi/NN
        if old is not None and abs(tot-old)<1e-14*abs(tot): break
        old=tot; NN*=2
        if NN>1100000: print("no convergence",abs(tot-old)); break
    return mp.mpc(mp.mpf(str(tot.real)),mp.mpf(str(tot.imag)))
def run(P,A,phi,n,a0,rs,merge=1e-9,verbose=True):
    C,dC=setup(P,A,phi); e=mp.expjpi(phi/mp.pi); om=[1 if (np.conj(n)*p).real>a0 else 0 for p in P]
    if sum(om) in (0,len(P)): return None
    cr=[]; 
    for z in critical(P,A):
        if all(abs(z-c)>1e-4 for c in cr): cr.append(complex(np.mean([y for y in critical(P,A) if abs(y-z)<=1e-4])))
    data=[]
    for z0 in cr:
        sc=min([abs(z0-p) for p in P]+[abs(z0-c) for c in cr if c!=z0]); m=order(C,mp.mpc(z0),C(mp.mpc(z0)),sc); z=polish(P,A,z0,m); w0=C(z); ht=mp.re(mp.expj(phi)*w0)
        if ht<=1e-9: continue
        # C-w0=c(z-z*)^m: ascending directions
        c=(C(z+sc*mp.mpf(1)/2000)-w0)/(sc*mp.mpf(1)/2000)**m; al=-phi-float(mp.arg(c)); dirs=[(al+2*np.pi*k)/m for k in range(m)]; dirs.sort()
        ends=[ascend(P,A,phi,z,1e-3*sc*np.exp(1j*t)) for t in dirs]
        if min(ends)<0: continue
        oo=[om[j] for j in ends]
        if len(set(oo))==2: data.append((float(ht),z,w0,m,dirs,ends,oo,sc))
    if not data: return None
    M0=max(d[0] for d in data); top=[d for d in data if d[0]>M0-merge]; w0=top[0][2]
    lim=0; tot=[]
    for d in top:
        m,ends,oo=d[3],d[5],d[6]; nj=[oo[(i+1)%m]-oo[i] for i in range(m)]; tot.append(nj); lim+=sum(nj[i]*P[ends[i]] for i in range(m))
    sign=(np.conj(n)*lim).real
    # valley lines v_j^i: C=w0-e^{-i phi}x, start direction dirs[i]+pi/m; continuation by Newton
    eps=0.15*min([d[7]**d[3]*abs((C(d[1]+d[7]*mp.mpf(1)/2000)-w0)/(d[7]*mp.mpf(1)/2000)**d[3]) for d in top]); others=[d[0] for d in data if d[0]<=M0-merge]
    eps=float(min(eps,0.4*(M0-max(others)) if others else eps,0.6*M0)); em=mp.expj(-phi)
    def R(xs,F):
        out=[mp.mpf(0)]*len(xs)
        for d,nj in zip(top,tot):
            m=d[3]; c=(C(d[1]+d[7]*mp.mpf(1)/2000)-w0)/(d[7]*mp.mpf(1)/2000)**m
            for i in range(m):
                if nj[i]==0: continue
                z=None
                for q,x in enumerate(xs):
                    if z is None: z=d[1]+(x/abs(c))**(mp.mpf(1)/m)*mp.expj(d[4][i]+np.pi/m)
                    tgt=w0-em*x
                    for _ in range(80):
                        s=(C(z)-tgt)/dC(z); z-=s
                        if abs(s)<mp.mpf(10)**-32: break
                    out[q]+=nj[i]*(F(z)-F(d[1]))
        return out
    res=[]
    if rs:
        L=m_all=int(np.lcm.reduce([d[3] for d in top])); K=60; nodes,wts=np.polynomial.legendre.leggauss(K); ys=[(mp.mpf(t)+1)/2*mp.mpf(eps)**(mp.mpf(1)/L) for t in nodes]; xs=[y**L for y in ys]
        for name,F in (("z",lambda z:z),("z^3+z^2",lambda z:z**3+z*z)):
            RR=R(xs,F); Re=R([mp.mpf(eps)*k/40 for k in range(1,41)],F)[-1]
            for r in rs:
                lhs=contour(P,A,phi,n,a0,complex(w0),w0,r,M0,name)
                rhs=mp.exp(-r*eps)*Re+r*sum(w*(mp.mpf(eps)**(mp.mpf(1)/L))/2*mp.exp(-r*x)*v*L*y**(L-1) for w,x,v,y in zip(wts,xs,RR,ys)); res.append((name,r,complex(lhs),complex(rhs),abs(lhs-rhs)/abs(rhs),float(mp.exp(-r*eps))))
    return dict(M0=M0,orders=[d[3] for d in top],n=tot,sign=sign,eps=eps,res=res,ends=[d[5] for d in top])
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); cnt=0; worst=-1e9
    for _ in range(int(sys.argv[2]) if len(sys.argv)>2 else 150):
        k=rng.integers(3,9); P=[complex(*v) for v in rng.uniform(-1,1,(k,2))]; A=list(rng.uniform(0.2,1,k)); phi=rng.uniform(0,2*np.pi); n=np.exp(1j*rng.uniform(0,2*np.pi)); a0=np.median([(np.conj(n)*p).real for p in P])+1e-3
        r=run(P,A,phi,n,a0,[])
        if r: cnt+=1; worst=max(worst,r["sign"])
    print("(6.2): random configurations with a pass of positive height:",cnt," max of <n,lim R_+> = %.4f (must be < 0)"%worst)
