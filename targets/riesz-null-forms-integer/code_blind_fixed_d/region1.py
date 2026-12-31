# Curated by Paata Ivanisvili
# Region I: F_l(eta) > 0 for integers l >= 0, eta >= 0, N^2+eta^2 <= rho_a^2, N = (l+De-2)/2.  Taylor polynomials of the Gamma quotients in eta, Cauchy bound for the remainder.
import sys,time,math,os
from region3 import Form,FILES,A,Fr
from flint import arb,acb,ctx,arb_mat,acb_series,arb_poly,fmpq
from multiprocessing import Pool
NT=64; PR=500; RATIO=8.0; RCMAX=10.0; GL=None
def dists(F,l):
    x=Fr(l-1,2); z=[x+Fr(u,2) for u in F.us]; pole=any(q.denominator==1 and q<=0 for q in z)
    dm=min((abs(q-math.floor(q)) if q.denominator!=1 else Fr(1)) if q<=0 else q for q in z); dm=min([dm]+[min(q-math.floor(q),math.ceil(q)-q) for q in z if q<=0 and q.denominator!=1]+[Fr(1) for q in z if q<=0 and q.denominator==1])
    return pole,float(dm)
def bases(F): b={}; [b.setdefault(u%2,u) for u in F.us]; return b
def Gser(F,l,e0,tilde):
    """Taylor series (length NT) of G_u(e0+eps), or of i(e0+eps)G_u if tilde"""
    ctx.prec=PR; ctx.cap=NT; x=Fr(l-1,2); G={}
    for par,u0 in bases(F).items():
        z=x+Fr(u0,2); ns=0
        while z+ns<1: ns+=1
        g=acb_series([acb(A(z+ns),e0),acb(0,1)]).gamma()*acb_series([acb(A(x+F.De-Fr(u0,2)),-e0),acb(0,-1)]).rgamma(); done=not tilde
        for j in range(ns):
            if tilde and z+j==0: done=True; continue
            g=g/acb_series([acb(A(z+j),e0),acb(0,1)])
        if not done: g=g*acb_series([acb(0,e0),acb(0,1)])
        G[u0]=g
        for u in range(u0,max(F.us)-1,2): G[u+2]=G[u]*(acb_series([acb(A(x+Fr(u,2)),e0),acb(0,1)])*acb_series([acb(A(x+F.De-Fr(u,2)-1),-e0),acb(0,-1)]))
    return G
def sup_circle(F,l,e0,rc,tilde):
    """upper bound of |F| (or |eta^2 F|) on the complex circle |eta-e0| = rc"""
    ctx.prec=80; x=Fr(l-1,2); col=[]; NARC=2*max(12,int(math.pi*rc/0.6)+1)      # arcs of radius <= 0.6
    for k in range(NARC):
        th=(arb(2*k+1)/NARC+arb(0,1.0/NARC*(1+1e-12)))*arb.pi(); eta=acb(e0)+acb(0,th).exp()*rc; g={}
        for par,u0 in bases(F).items():
            z=A(x+Fr(u0,2))+eta*acb(0,1); w=A(x+F.De-Fr(u0,2))-eta*acb(0,1); ns=0
            while x+Fr(u0,2)+ns<1.5+rc: ns+=1
            v=((z+ns).lgamma()-w.lgamma()).real.exp()
            for j in range(ns): v=v/abs(z+j)
            if tilde: v=v*abs(eta)
            g[u0]=v.upper()
            for u in range(u0,max(F.us)-1,2): g[u+2]=(arb(g[u])*abs(A(x+Fr(u,2))+eta*acb(0,1))*abs(A(x+F.De-Fr(u,2)-1)-eta*acb(0,1))).upper()
        col.append([g[u] for u in F.us])
    Gm=arb_mat([[col[k][i] for k in range(NARC)] for i in range(len(F.us))]); T=F.absC*Gm; T2=F.absCt*Gm; best=arb(0)
    for k in range(NARC):
        kb=NARC-1-k; s=arb(0)
        for i in range(len(F.us)): s+=Gm[i,kb]*(T[i,k]+T2[i,k])        # sum |c|(|G*_v||G_u|+|G*_u||G_v|)
        s=s.upper()
        if not s.is_finite(): return arb("inf")
        if s>best: best=s
    return best/2
def prep(F):
    ctx.prec=80; n=len(F.us); ix={u:i for i,u in enumerate(F.us)}; C=[[arb(0)]*n for _ in range(n)]
    for (u,v),c in F.c.items(): C[ix[v]][ix[u]]=abs(c).upper()
    F.absC=arb_mat(C); F.absCt=F.absC.transpose(); F.byv={}
    for (u,v),c in F.c.items(): F.byv.setdefault(v,[]).append((u,c))
def Fser(F,G):
    ctx.prec=PR; ctx.cap=NT; f=[arb(0)]*NT
    for v,L in F.byv.items():
        s=acb_series([0])
        for u,c in L: s+=G[u]*c
        cv=acb_series([G[v][i].conjugate() for i in range(NT)]); w=cv*s; f=[a+w[i].imag for i,a in enumerate(f)]
    return f
def positive(co,a,b,tail):                 # polynomial with ball coefficients > tail on [a,b]
    p=arb_poly(co); st=[(a,b)]; mn=None; c=0
    while st:
        a,b=st.pop(); m=(a+b)/2; h=(b-a)/2; q=p(arb_poly([arb(m),1])); s=arb(0); hh=arb(h); c+=1
        for i in range(1,q.degree()+1): s+=abs(q[i])*hh; hh*=h
        low=q[0]-s-tail
        if low>0: continue
        if c>400 or not q[0]>tail: return False
        st+=[(a,m),(m,b)]
    return True
def do_l(l):
    F,rho=GL; N=float(l+F.De-2)/2; emax=math.sqrt(max(rho*rho-N*N,0))+1e-9; pole,dm=dists(F,l); nb=0
    # first box, centre 0
    good=False; rat=RATIO; rc=min(0.6*dm,RCMAX); G=Gser(F,l,0.0,pole); f=Fser(F,G); S=sup_circle(F,l,0.0,rc,pole); ctx.prec=PR
    if not all(f[i].contains(0) for i in range(0,NT,2)): return (l,False,'parity',0.0,nb)
    for tr in range(5):
        h=math.floor(rc/rat*2**30)/2**30; tail=(S*(arb(h)/rc)**NT/(1-arb(h)/rc)/h).upper()
        if pole and l%2==0: g=[f[i] if i%2 else arb(0) for i in range(3,NT)]; tail=(tail/arb(h)**2).upper()   # b^_l(0)=0 exactly by (C3), so f[1]=0; g = F/eta
        else: g=[f[i] if i%2 else arb(0) for i in range(1,NT)]               # F/eta, or eta F if pole; F is odd
        if positive(g,0.0,h,tail): good=True; break
        rat*=2
    if not good: return (l,False,'first box pole=%s f1=%s'%(pole,f[1].str(5)),0.0,nb)
    at0=(pole and l%2==1,float(f[1])); nb+=1; e=h
    while e<emax:
        d=math.hypot(e,0.0 if pole else dm); ok=False; rat=RATIO
        for tr in range(4):
            c=e*1.0; hh=min(0.6*d,RCMAX)/rat; hh=math.floor(hh*2**30)/2**30; c=e+hh; dd=math.hypot(c,0.0 if pole else dm); rc=min(0.6*dd,RCMAX)
            G=Gser(F,l,c,False); f=Fser(F,G); S=sup_circle(F,l,c,rc,False); ctx.prec=PR; tail=(S*(arb(hh)/rc)**NT/(1-arb(hh)/rc)).upper(); nb+=1
            if positive(f,-hh,hh,tail): ok=True; break
            rat*=2
        if not ok: return (l,False,'eta=%.6f f0=%s tail=%s'%(c,f[0].str(5),tail.str(5)),c,nb)
        e=c+hh
    return (l,True,'',at0[1] if at0[0] else math.nan,nb)
if __name__=="__main__":
    names=sys.argv[1].split(','); kap=float(sys.argv[2]); lmax=int(sys.argv[3]) if len(sys.argv)>3 else None
    for f in FILES:
        nm=os.path.basename(f)[:-5]
        if names!=['all'] and nm not in names: continue
        t=time.time(); F=Form(f); prep(F); rho=kap*float(F.Amax)*(1+1e-9); L=math.floor(2*rho-float(F.De)+2)+1; GL=(F,rho)
        if lmax is not None: L=min(L,lmax)
        with Pool(8) as pool: R=pool.map(do_l,range(L+1),chunksize=1)
        bad=[r for r in R if not r[1]]; print(nm,'region I: l = 0..%d, rho_a = %.2f:'%(L,rho),'ALL POSITIVE' if not bad else 'FAILED %d: %s'%(len(bad),bad[:3]),'| boxes %d, l with a pole at eta=0 and lim eta F: %s, %.0fs'%(sum(r[4] for r in R),[(r[0],'%.3g'%r[3]) for r in R if r[3]==r[3] and r[1]],time.time()-t),flush=True)
