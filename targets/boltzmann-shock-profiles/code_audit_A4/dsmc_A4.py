# Curated by Paata Ivanisvili
# Hostile audit of A4, evidence only: the particle simulation of code_audit_A2/dsmc_shock.py, with the quantities of Theorem 6 (a),(b),(c).
# Printed: max rho/rho_+; sup_x of int_{|xi|<r a}f/(r rho_+); sup_x int_{|v|>B}|v|^2 f/P for B=2a,3a,4a; the smallest absorption rate per unit length rho*alpha at small |v|;
# distance of the xi-marginals (weights 1 and |v|^2/a^2) between positions x and x+h, and between the ends and M_-, M_+.   Units as in dsmc_shock.py.
import numpy as np, math, sys
def run(M,L=24.,nc=240,ppc=50,seed=2,steps=4500):
    rng=np.random.default_rng(seed); u0=M*math.sqrt(5/3); a=u0+1/u0; u1=1.25*a-u0; T1=u1*(a-u1); r1=u0/u1; P=u0*u0+1; dx=L/nc; w=dx/ppc; X=[];V=[]
    for c in range(nc):
        r,u,T=(1,u0,1.) if c<nc//2 else (r1,u1,T1); m=int(round(r*dx/w)); X.append((c+rng.random(m))*dx); V.append(rng.normal(size=(m,3))*math.sqrt(T)+[u,0,0])
    X=np.concatenate(X);V=np.concatenate(V); vm=np.full(nc,4*math.sqrt(T1)+u0); dt=.25*dx/(u0+3*math.sqrt(T1)); RR=(.05,.1,.2,.4); BB=(2,3,4); nb=48; edges=np.linspace(-3*a,3*a,nb+1); acc=np.zeros((nc,1+len(RR)+len(BB)+1)); h0=np.zeros((nc,nb)); h2=np.zeros((nc,nb)); na=0
    for st in range(steps):
        X=X+V[:,0]*dt
        for side,(r,u,T) in enumerate(((1,u0,1.),(r1,u1,T1))):
            H=(abs(u)+6*math.sqrt(T))*dt; m=rng.poisson(r*H/w); x=rng.random(m)*H; v=rng.normal(size=(m,3))*math.sqrt(T)+[u,0,0]; xx=(-x if side==0 else L+x)+v[:,0]*dt; ok=(xx>0)&(xx<L); X=np.concatenate([X,xx[ok]]);V=np.concatenate([V,v[ok]])
        ok=(X>0)&(X<L); X=X[ok];V=V[ok]; o=np.argsort((X/dx).astype(int),kind='stable'); X=X[o];V=V[o]; ce=(X/dx).astype(int); cnt=np.bincount(ce,minlength=nc); off=np.concatenate([[0],np.cumsum(cnt)[:-1]])
        k=rng.poisson(.5*cnt*(cnt-1)*w/dx*vm*dt); cc=np.repeat(np.arange(nc),k); cc=cc[cnt[cc]>1]; p=off[cc]+(rng.random(len(cc))*cnt[cc]).astype(int); q=off[cc]+(rng.random(len(cc))*cnt[cc]).astype(int); perm=rng.permutation(len(cc)); p,q,cc=p[perm],q[perm],cc[perm]; pend=np.arange(len(cc))
        while len(pend):
            pp,qq=p[pend],q[pend]; al=np.concatenate([pp,qq]); _,ix=np.unique(al,return_index=True); fl=np.zeros(2*len(pend),bool); fl[ix]=True; first=fl[:len(pend)]&fl[len(pend):]&(pp!=qq); same=pp==qq; t=pend[first]
            if len(t)==0 and not same.any(): break
            i,l=p[t],q[t]; gn=np.linalg.norm(V[i]-V[l],axis=1); hit=rng.random(len(t))<gn/vm[cc[t]]; i,l,gn=i[hit],l[hit],gn[hit]; z=2*rng.random(len(i))-1; f=2*math.pi*rng.random(len(i)); s=np.stack([z,np.sqrt(1-z*z)*np.cos(f),np.sqrt(1-z*z)*np.sin(f)],1); c=(V[i]+V[l])/2; V[i]=c+gn[:,None]/2*s; V[l]=c-gn[:,None]/2*s
            pend=pend[~(first|same)]
        if st>steps//3 and st%5==0:
            e2=(V**2).sum(1); W=[np.ones(len(X))]+[1.*(np.abs(V[:,0])<r_*a) for r_ in RR]+[e2*(e2>(b*a)**2) for b in BB]+[np.sqrt(e2)]
            for d,q_ in enumerate(W): acc[:,d]+=np.bincount(ce,weights=q_,minlength=nc)*w/dx
            bi=np.clip(np.digitize(V[:,0],edges)-1,0,nb-1); h0+=np.bincount(ce*nb+bi,minlength=nc*nb).reshape(nc,nb)*w/dx; h2+=np.bincount(ce*nb+bi,weights=e2/a**2,minlength=nc*nb).reshape(nc,nb)*w/dx; na+=1
    A=acc/na; h0/=na; h2/=na; F=h0+h2; rp=r1
    smp=[]
    for r,u,T in ((1,u0,1.),(r1,u1,T1)):
        v=rng.normal(size=(2000000,3))*math.sqrt(T)+[u,0,0]; bi=np.clip(np.digitize(v[:,0],edges)-1,0,nb-1); smp.append(np.bincount(bi,weights=1+(v**2).sum(1)/a**2,minlength=nb)*r/len(v))
    F1=(F[0::2]+F[1::2])/2; xs=(np.arange(len(F1))+.5)*2*dx
    print(f'Mach {M}: max rho/rho_+ = {A[:,0].max()/rp:.3f}; sup_x int_(|xi|<ra)f/(r rho_+), r=.05,.1,.2,.4: {np.round([A[:,1+i].max()/(r_*rp) for i,r_ in enumerate(RR)],2)}; sup_x int_(|v|>B)|v|^2f/P, B=2a,3a,4a: {np.round([A[:,5+i].max()/P for i in range(3)],4)}; inf_x int|v|f/j = {A[:,8].min()/u0:.3f}')
    print('   weighted L^1 distance of xi-marginals over rho_+, max over x, for h=.2,.4,.8,1.6:',np.round([np.abs(F1[k_:]-F1[:-k_]).sum(1).max()/rp for k_ in (1,2,4,8)],3),'; to M_- at x=1:',np.round(np.abs(F1[5]-smp[0]).sum()/rp,3),'; to M_+ at x=23:',np.round(np.abs(F1[-6]-smp[1]).sum()/rp,3),'; |M_- - M_+|:',np.round(np.abs(smp[0]-smp[1]).sum()/rp,3),flush=True)
for M in [float(x) for x in sys.argv[1:]] or (2.,8.): run(M)
