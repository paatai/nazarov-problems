# Curated by Paata Ivanisvili
# Hostile audit A2, evidence only: particle simulation (DSMC, no-time-counter) of the stationary hard-sphere shock in the shock frame, to look at the quantities of the proof:
# sup_x int|v|^2 f / P and the energy of grazing particles |xi|<r|v| (Lemma 4.1), int|v|^{7/2} f averaged over unit intervals of s (Lemma 5.1), u=j/rho in (0,a], fluxes.
# Units: rho_-=1, T_-=1, mean free path of order 1 (kernel |v-v_*|, normalized sigma), i.e. exactly equation (1.1).
import numpy as np, math, sys
def run(M,L=None,nc=240,ppc=60,seed=1,steps=6000):
    rng=np.random.default_rng(seed); u0=M*math.sqrt(5/3); a=u0+1/u0; u1=1.25*a-u0; T1=u1*(a-u1); r1=u0/u1; j=u0; P=u0*u0+1; E=u0*(u0*u0+5); L=L or (24.); dx=L/nc; w=dx/ppc                 # w: mass of a particle
    X=[];V=[]
    for c in range(nc):
        up=c<nc//2; r,u,T=(1,u0,1.) if up else (r1,u1,T1); m=int(round(r*dx/w)); X.append((c+rng.random(m))*dx); V.append(rng.normal(size=(m,3))*math.sqrt(T)+[u,0,0])
    X=np.concatenate(X);V=np.concatenate(V); vm=np.full(nc,4*math.sqrt(T1)+u0); dt=.25*dx/(u0+3*math.sqrt(T1)); acc=np.zeros((nc,11)); RR=(.05,.1,.2,.4); na=0
    for st in range(steps):
        X=X+V[:,0]*dt
        for side,(r,u,T) in enumerate(((1,u0,1.),(r1,u1,T1))):                                      # inflow from Maxwellian reservoirs
            H=(abs(u)+6*math.sqrt(T))*dt; m=rng.poisson(r*H/w); x=rng.random(m)*H; v=rng.normal(size=(m,3))*math.sqrt(T)+[u,0,0]; xx=(-x if side==0 else L+x)+v[:,0]*dt; ok=(xx>0)&(xx<L); X=np.concatenate([X,xx[ok]]);V=np.concatenate([V,v[ok]])
        ok=(X>0)&(X<L); X=X[ok];V=V[ok]; o=np.argsort((X/dx).astype(int),kind='stable'); X=X[o];V=V[o]; ce=(X/dx).astype(int); cnt=np.bincount(ce,minlength=nc); off=np.concatenate([[0],np.cumsum(cnt)[:-1]])
        lam=.5*cnt*(cnt-1)*w/dx*vm*dt; k=rng.poisson(lam); cc=np.repeat(np.arange(nc),k); ok=cnt[cc]>1; cc=cc[ok]; p=off[cc]+(rng.random(len(cc))*cnt[cc]).astype(int); q=off[cc]+(rng.random(len(cc))*cnt[cc]).astype(int)
        perm=rng.permutation(len(cc)); p,q,cc=p[perm],q[perm],cc[perm]; used=np.zeros(len(X),bool); pend=np.arange(len(cc))
        while len(pend):                                                                                    # process collisions in vectorized rounds without repeated particles
            pp,qq=p[pend],q[pend]; first=np.zeros(len(pend),bool); al=np.concatenate([pp,qq]); _,ix=np.unique(al,return_index=True); fl=np.zeros(2*len(pend),bool); fl[ix]=True; first=fl[:len(pend)]&fl[len(pend):]&(pp!=qq); same=pp==qq
            t=pend[first]
            if len(t)==0 and not same.any(): break
            i,l=p[t],q[t]; g=V[i]-V[l]; gn=np.linalg.norm(g,axis=1); hit=rng.random(len(t))<gn/vm[cc[t]]; i,l,gn=i[hit],l[hit],gn[hit]; z=2*rng.random(len(i))-1; f=2*math.pi*rng.random(len(i)); s=np.stack([z,np.sqrt(1-z*z)*np.cos(f),np.sqrt(1-z*z)*np.sin(f)],1); c=(V[i]+V[l])/2; V[i]=c+gn[:,None]/2*s; V[l]=c-gn[:,None]/2*s
            pend=pend[~(first|same)]
        if st>steps//3 and st%5==0:
            e2=(V**2).sum(1); W=[np.ones(len(X)),V[:,0],V[:,0]**2,V[:,0]*e2,e2,e2**1.75,np.abs(V[:,0])*e2]+[e2*(np.abs(V[:,0])<r_*np.sqrt(e2)) for r_ in RR]
            for d,q_ in enumerate(W): acc[:,d]+=np.bincount(ce,weights=q_,minlength=nc)*w/dx
            na+=1
    A=acc/na; rho=A[:,0]; ds=rho*dx; s=np.cumsum(ds); m7=[(A[:,5]*ds)[(s>=s0)&(s<s0+1)].sum() for s0 in np.arange(0,s[-1]-1,.5)]
    mid=slice(nc//12,-nc//12)
    print(f'Mach {M}: density {rho[3]:.2f}->{rho[-4]:.2f} (Rankine-Hugoniot {r1:.2f}); fluxes/(j,P,E): {np.round([A[mid,1].mean()/j,A[mid,2].mean()/P,A[mid,3].mean()/E],3)}, spread {np.round([A[mid,1].std()/j,A[mid,2].std()/P,A[mid,3].std()/E],3)}')
    print(f'   sup int|v|^2 f/P = {A[:,4].max()/P:.3f} (Maxwellians: {(u0**2+3)/P:.3f}, {r1*(u1**2+3*T1)/P:.3f}); max of int_s^(s+1)int|v|^3.5 f / a^3.5 = {max(m7)/a**3.5:.2f}; u/a in [{(j/rho/a).min():.3f},{(j/rho/a).max():.3f}]; max rho/rho_+ = {rho.max()/r1:.3f}')
    print('   energy of the particles with |xi|<r|v|, sup over x, divided by r*sup int|v|^2 f, for r=.05,.1,.2,.4:',np.round([A[:,7+k].max()/(r_*A[:,4].max()) for k,r_ in enumerate(RR)],3))
for M in [float(x) for x in sys.argv[1:]] or (2.,5.,20.): run(M)
