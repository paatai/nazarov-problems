# Curated by Paata Ivanisvili
# Control of Sections 3 and 4 (no proof uses it).  Points are x=exp(rho+i theta); x/(x-y)=k(w), w=(rho_y-rho_x)+i(theta_y-theta_x), k(w)=1/(1-e^w).
# Part A: Lemma 2 for random smooth g: V of the shifted measure on radii exp(+-delta) against -g, delta->0; positivity; mass/(l N(g)).
# Part B: K_0 = arc of half-length alpha.  Step 1: correction of f=1/2 on K_0 by 2M arcs of half-length tau.  Step 2: coupled correction of K_0 and of all new arcs.
import numpy as np
k=lambda w:-1/np.expm1(w)
class Local:                                       # Lemma 2 on J of half-length l; coordinates p=tan(phi/2)/a, p=cos(t)
    def __init__(s,l,g,N,margin=1.02):
        s.l,s.a=l,np.tan(l/2); a=s.a; t=(np.arange(N)+.5)*np.pi/N; p=np.cos(t); s.t,s.p=t,p; s.phi=2*np.arctan(a*p); G=g(s.phi); n=np.arange(1,N)
        v=-G.imag; keep=min(N-1,60 if N>5000 else 200); n=n[:keep]; an=(2/N)*np.array([(np.sin(j*t)*v*np.sin(t)).sum() for j in n])
        s.cR=np.r_[0,an]/np.pi; J=2*a/(1+a*a*p*p); R1=np.cos(np.outer(t,np.arange(len(s.cR)))) @ s.cR
        c1=np.pi/N*(a*a*p*R1/(1+a*a*p*p)).sum(); gam=np.pi/N*(a*a*p*p/np.pi/(1+a*a*p*p)).sum(); s.beta=c1/(1-gam)/np.pi
        R=R1+s.beta*p; E=np.sqrt(1+a*a)/(2*np.pi*a); m=np.pi/N*(R*J).sum(); st=np.sin(t); K=0.
        for _ in range(200): K=max(0,((abs(G.real+(m+K)/2)/np.pi*st-R)/E).max())
        s.K=K*margin; s.mass=m+s.K; s.E=E; d=(G.real+s.mass/2)/np.pi; w=np.pi/N*J
        s.wp=(R+s.K*E+d*st)/2*w; s.wm=(R+s.K*E-d*st)/2*w; s.g=g; s.d0=lambda ph:(g(ph).real+s.mass/2)/np.pi
        s.minimum=min(s.wp.min(),s.wm.min())
    def cells(s,M):                                # masses of s^+, s^- on M equal cells of J (Gauss quadrature in t)
        ed=np.linspace(-s.l,s.l,M+1); te=np.arccos(np.clip(np.tan(ed/2)/s.a,-1,1)); x,wx=np.polynomial.legendre.leggauss(8); lo,hi=te[1:],te[:-1]; T=(lo+hi)[:,None]/2+(hi-lo)[:,None]/2*x; p=np.cos(T); J=2*s.a/(1+(s.a*p)**2)
        R=np.zeros_like(p); c=s.cR; nz=np.nonzero(abs(c)>1e-17)[0]
        for j in nz: R+=c[j]*np.cos(j*T)
        S=(R+s.beta*p+s.K*s.E)*J; D=s.d0(2*np.arctan(s.a*p).ravel()).reshape(p.shape)*np.sin(T)*J; W=(hi-lo)[:,None]/2*wx
        return (ed[1:]+ed[:-1])/2,((S+D)/2*W).sum(1),((S-D)/2*W).sum(1)
def field(rx,tx,ry,ty,m,chunk=2000):
    out=np.zeros(len(tx),complex)
    for i in range(0,len(tx),chunk): out[i:i+chunk]=(k((ry[None]-rx[i:i+chunk,None])+1j*(ty[None]-tx[i:i+chunk,None]))*m[None]).sum(1)
    return out
if __name__=="__main__":
    rng=np.random.default_rng(1)
    print("Part A: l, max |V lambda_delta + g| on the middle 80% of J for delta/l=1e-2,1e-3,1e-4; min density weight; mass/(l*N(g))")
    for l in (.25,.02,1e-4):
        c=rng.normal(size=(2,5)); g=lambda ph,l=l,c=c:sum((c[0,j]+1j*c[1,j])*np.cos(j*ph/l+j) for j in range(5)); L=Local(l,g,60000); th=np.linspace(-.8*l,.8*l,41); err=[]
        for q in (1e-2,1e-3,1e-4):
            de=q*l; V=field(np.zeros(41),th,np.full(len(L.phi),de),L.phi,L.wp)+field(np.zeros(41),th,np.full(len(L.phi),-de),L.phi,L.wm); err.append(abs(V+g(th)).max())
        ph=np.linspace(-l,l,4001); G=g(ph); Nn=abs(G).max(); D=G
        for j in range(1,5): D=np.gradient(D,ph[1]-ph[0]); Nn+=l**j*abs(D[10:-10]).max()
        print(f"  {l:8.0e}  {err[0]:.2e} {err[1]:.2e} {err[2]:.2e}   {L.minimum:.1e}   {L.mass/l/Nn:.3f}")
    al=.1; de1=2e-3; M1=500; tau=1e-7
    L0=Local(1.15*al,lambda ph:0*ph+.5+0j,4000); c,mp,mm=L0.cells(M1); th=np.linspace(-al,al,201)
    R1=np.r_[np.full(M1,de1),np.full(M1,-de1)]; T1=np.r_[c,c]; m1=np.r_[mp,mm]; f0=lambda ph:.5+field(np.zeros(len(ph)),ph,R1,T1,m1)
    print(f"Part B: alpha={al}, nu_0(K_0)=1.  Step 1: {2*M1} arcs, total mass {m1.sum():.4f}, min mass {m1.min():.1e}; max|V| on K_0: 0.5 -> {abs(f0(th)).max():.4f}")
    # fields on the new arcs (centres): own p/2, equilibrium measure of K_0, other new arcs
    q=(np.arange(4000)+.5)*np.pi/4000; a0=np.tan(al/2); phE=2*np.arctan(a0*np.cos(q)); wE=np.sqrt(1+a0*a0)/(2*np.pi*a0)*2*a0/(1+(a0*np.cos(q))**2)*np.pi/4000
    n=2*M1; dr=R1[None]-R1[:,None]; dt=T1[None]-T1[:,None]; W=dr+1j*dt; np.fill_diagonal(W,1); Kn=k(W); np.fill_diagonal(Kn,0)
    fI=m1/2+field(R1,T1,np.zeros(4000),phE,wE)+Kn @ m1
    print(f"        max|V| on the new arcs (half-length tau={tau:g}): {abs(fI).max():.2f}  (does not depend on tau)")
    # step 2: coupled ideal problem, fields on the tiny arcs are constants up to O(tau)
    g0=f0; gI=fI.copy(); 
    for it in range(6):
        S0=Local(1.05*al,g0,4000); SI=[Local(1.1*tau,lambda ph,z=z:0*ph+z,16) for z in gI]; mI=np.array([s.mass for s in SI])
        g0=lambda ph,mI=mI:f0(ph)+field(np.zeros(len(ph)),ph,R1,T1,mI)
        new=fI+field(R1,T1,np.zeros(4000),S0.phi,S0.wp+S0.wm)+Kn @ mI; ch=abs(new-gI).max(); gI=new
    print(f"Step 2: coupled system solved (last change {ch:.1e}); added mass near K_0 {S0.mass:.2e}, near the {n} new arcs {mI.sum():.2e}; min weights {S0.minimum:.1e}, {min(s.minimum for s in SI):.1e}")
    for de2,M2 in ((2e-4,4000),(5e-5,16000)):
        c0,p0,q0=S0.cells(M2); x0=np.zeros(201)
        r0=f0(th)+field(x0,th,R1,T1,mI)+field(x0,th,np.full(M2,de2),c0,p0)+field(x0,th,np.full(M2,-de2),c0,q0)
        rat=de2/2e-4*.02; worst=0; loc=np.linspace(-tau,tau,21); z=np.zeros(21); base=fI+field(R1,T1,np.r_[np.full(M2,de2),np.full(M2,-de2)],np.r_[c0,c0],np.r_[p0,q0])+Kn @ mI
        for i,s in enumerate(SI):
            cc,pp,qq=s.cells(int(3*2.2/rat)); V=base[i]+field(z,loc,np.full(len(cc),rat*tau),cc,pp)+field(z,loc,np.full(len(cc),-rat*tau),cc,qq); worst=max(worst,abs(V).max())
        tot=1+m1.sum()+S0.mass+mI.sum(); Vt=0
        for t in (th[100],th[150],th[190]):          # truncated integrals of the measure added in step 2 near K_0
            yy=np.r_[c0,c0]; ss=np.r_[np.full(M2,de2),np.full(M2,-de2)]; mm2=np.r_[p0,q0]; ww=k(ss+1j*(yy-t))*mm2; o=np.argsort(-abs(np.expm1(ss+1j*(yy-t)))); Vt=max(Vt,abs(np.cumsum(ww[o])).max())
        print(f"        delta={de2:g} (K_0), {rat:g}*tau (new arcs): max|V| on K_0 {abs(r0).max():.1e}; on the new arcs {worst:.2f}; nu(K_0)/nu(C)={1/tot:.4f}; sup_rho|V_rho| of the added measure near K_0 at 3 points {Vt:.1e}",flush=True)
