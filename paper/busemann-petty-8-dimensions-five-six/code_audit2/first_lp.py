# Curated by Paata Ivanisvili
# Theorem 1, first proof (Sections 5 and 7.1): all cells, primal linear programs; every bound (N1,b,b',S_omega,S_y,mu_j,T,D1,EF) is computed again
import json,sys,time
from lpcore import *
dim=int(sys.argv[1]); every=int(sys.argv[2]) if len(sys.argv)>2 else 1; off=int(sys.argv[3]) if len(sys.argv)>3 else 0
D=Dim(dim); n=dim; recs=json.load(open('../code/p8_n%d_certificates.json'%n)); t0=time.time(); L4,L2=4*(n+2),2*n+8; print('n=%d phi %.8f Y %.8f M %.8f c: %s'%(n,D.phi,D.Y,D.M,[round(D.c(p),5) for p in (1,3,4,6,8,12,20,40)]))
G0=lambda v,x: v**(n+1)*(1-x)+(1-x**-n)/n
def supG(v,x0): return G0(v,np.maximum(x0,1/v))
def omega(x,r1):
    if n==5: f=lambda x: sqrt(r1)*(2/3*(x+r1)**1.5-2*r1*(x+r1)**.5)
    else: f=lambda x: sqrt(r1)*(np.sqrt(x*(x+r1))*(x/2-3*r1/4)+3*r1**2/4*np.log((np.sqrt(x)+np.sqrt(x+r1))/sqrt(r1)))
    return f(x)-f(1.0)
def cell(r):
    c=r['cell']; la,lb,Na=c[0],c[1],c[2]; Nb=c[3] if c[3] else sqrt(lb); Nb=min(Nb,sqrt(lb)); rr=(c[4] or .8) if n==6 else 0; sb=Nb**(1/n); R0=sqrt((n+1)*lb/2); X_=[X for X in np.r_[np.arange(1.04,1.6,.05),np.arange(1.6,R0-.02,.1)]]; steps=[sb*(1+.02*j) for j in range(1,61)]
    P=CellLP(D,la,lb,Na,Nb,breaks=steps+X_+[1.0],G=701 if dim==6 else 1201); x,y,Q=P.x,P.y,P.Q; one=0*x+1
    e=P.maxE(0*x)
    if e is None: return ('empty',None,None)
    if 'empty' in r: return ('NOT EMPTY',None,None)
    N1=min(P.maxE(x**n),Nb)
    if 'range' in r or 'Ntop' in r: return ('range',max(1,P.minE(x**n)),N1)
    r1=max(P.r0,rr*P.sa) if n==6 else P.r0; w=omega(x,r1); b=P.maxE(-w); bp=max(0,P.minE(-w)) if n==6 else 0.
    p=r['p'] if n==6 else r['final'][0][2]['p'] if (r['final'][0][0]=='F') else list(r['D1p'])+list(r['Tp'][2:]); c1,k1,c2,k2=p
    if n==5: c1T,k1T,c2T,k2T=(r['D1p'][0],r['D1p'][1],r['Tp'][2],r['Tp'][3])
    else: c1T,k1T,c2T,k2T=p
    def S(f):
        if n==5: return np.inf
        s=np.inf
        for _ in range(3): s=min(s,sqrt(max(P.maxE(LS(f,sqrt(D.d2)*s)),0)))
        return s
    Sw,Sy=S(w-c1T*Q-k1T),S(y-c2T*Q-k2T)
    de,be,C=r['maj'] if n==6 else (0.,0.,r['C'])
    v=np.unique(np.r_[np.linspace(D.Y/P.smax,D.M*min(1,N1/sqrt(la)),8001),np.linspace(.93,1.07,8001)]); v=v[(v>=D.Y/P.smax)&(v<=D.M*min(1,N1/sqrt(la)))]; hh=sqrt(la/(n+2))*D.chistar(P.smin*v)/sb; M=de+be*(v-1)+C*(v-1)**2
    note=''
    if n==6 or r['steps']:
        gam=np.array([(M-supG(v,np.maximum(hh,1+.02*j if j else 0.))).min() for j in range(61)])
        if gam[0]<-1e-6: note='H fails %.1e'%gam[0]
        gam=np.maximum.accumulate(np.maximum(gam,0.))
        if n==5:
            st=np.array(r['st'][:61]); note+='' if (st<=gam[:len(st)]+1e-7).all() else ' st>gam %.1e'%(st-gam[:len(st)]).max(); gam=st
        gf=lambda t: gam[np.clip(np.floor((t-1)/.02+1e-9).astype(int),0,60)]
    else:
        g1,g2=r['g']; gf=lambda t: g1*np.maximum(t-1,0)**2/(1+g2*np.maximum(t-1,0)); ts=np.r_[np.linspace(P.r0/sb,1,400),np.linspace(1.0005,R0/P.sa,2500)]; mg=min((M[hh<=t]-gf(t)-G0(v[hh<=t],t)).min() if (hh<=t).any() else 9 for t in ts); note='' if mg>-1e-7 else 'H fails %.1e'%mg
    # g(x) for W
    if n==6:
        xs=np.linspace(P.r0/sb,1,3001); Pv=[]
        for a,bb in zip(xs[:-1],xs[1:]):
            o=hh<=bb; Pv.append(((v[o]**-(n+1.))*(M[o]-gam[0]-(1-bb**-n)/n)).min()-(1-a) if o.any() else 1.)
        Pv=np.minimum.accumulate(np.maximum(Pv,0.)); Pf=lambda t: np.where(t>=1,0.,Pv[np.clip(((t-xs[0])/(1-xs[0])*3000).astype(int),0,2999)])
        s=1+np.linspace(0,1,801)**1.5*(R0/P.r0-1); k=r1/(r1+x); VV=s[None,:]; ex=VV-1-k[:,None]*(VV**2-1)+VV*Pf(x[:,None]/(P.sa*VV)); ex[VV.repeat(len(x),0)>np.maximum(1,x/P.r0)[:,None]*(1+1e-9)]=9; g=ex.min(1)
    else: g=0*x
    W=lambda c_,k_: L4*(w**2+(b+bp)*w+b*bp)-L2*LS(w-c_*Q-k_,sqrt(D.d2)*Sw)+x**(n-1)*g
    if n==6 and r['broad']:
        used={j for z_ in (r['T'],r.get('F',[0,0])) if len(z_)>2 for _,j,_q in z_[2]}; mu=[min(1,max(P.maxE((x>X)*1.),1e-13)) if j in used else 1. for j,X in enumerate(X_)]
        def broad(ws,scale):
            wi={}
            for i,j,q in ws: wi[i]=wi.get(i,0)+q
            part=np.cumsum([0.]+[wi.get(i,0) for i in range(60)]); g0=(gam*scale-part).min(); Br=0*x
            for i,j,q in ws:
                if j<0: Br=Br+q*(x>=steps[i])
                elif X_[j]>steps[i]*(1+1e-9): Br=Br+q*D.cap(D.capr(mu[j])+math.acos(steps[i]/X_[j]))/mu[j]*(x>X_[j])
            return g0+Br
        gm=broad(r['T'][2],1.)
    else: gm=gf(x/sb)
    U0=de+C*(D.nu4**2*y*y+(D.nu2**2-D.nu4**2)*LS(y-c2T*Q-k2T,sqrt(D.d2)*Sy)); T=P.maxE(U0-gm); D1=P.minE(W(c1T,k1T)); DT=N1**((n-1)/n)*(1+T)-1
    if D1>DT: return ('E2',D1-DT,note)
    if n==6: th,w0,N0=r['fin']['th'],r['fin']['w0'],r['fin']['N0']
    else: q=r['final'][0]; th,w0,N0=q[1],None,None; f5=q[2]
    if n==5:
        # free parameters of (5.9) chosen by the auditor: theta = chord slope, N0, w0 from the optimum of a first LP
        a_,b_=max(D1,0),DT; th=(log(1+b_)-log(1+a_))/(b_-a_) if b_-a_>1e-12 else 1/(1+a_); N0,w0=N1,T; best=-9
        for it in range(3):
            al=min(log(1+a_)-th*a_,log(1+b_)-th*b_); U=C*(D.nu4**2*y*y+(D.nu2**2-D.nu4**2)*LS(y-c2*Q-k2,np.inf))-gm; F=al+th*W(c1,k1)-(n-1)/n*(log(N0)-1+x**n/N0)-log(1+w0)-(U-w0)/(1+w0); z=P.minE(F); best=max(best,z); k=max(1e-9,abs(F).max()); rs=linprog(F/k,A_ub=P.H,b_ub=np.zeros(len(P.H)),A_eq=P.Aeq,b_eq=[1,0],bounds=(0,None),method='highs'); N0=float(rs.x@x**n); w0=float(rs.x@U)
        return ('E3' if best>0 else 'FAIL',best,note)
    a_,b_=max(D1,0),DT; al=min(log(1+a_)-th*a_,log(1+b_)-th*b_); gF=broad(r['F'][2],1/(1+w0))*(1+w0) if r['broad'] else gm
    F=al+th*W(c1,k1)-(n-1)/n*(log(N0)-1+x**n/N0)-log(1+w0)-(U0-gF-w0)/(1+w0); z=P.minE(F); return ('E3' if z>0 else 'FAIL',z,note)
cnt={}; mn={}; bad=[]; iv={}
for i,r in enumerate(recs):
    if n==5 and i==0: continue
    if 'range' in r or 'Ntop' in r: k,a,b_=cell(r); iv[(r['cell'][0],r['cell'][1])]=(a,b_); cnt['range']=cnt.get('range',0)+1; continue
    if i%every!=off: continue
    k,m,note=cell(r); cnt[k]=cnt.get(k,0)+1
    if m is not None and (k not in mn or m<mn[k][0]): mn[k]=(m,i)
    if k in ('FAIL','NOT EMPTY') or note: bad.append((i,k,m,note)); print('record',i,k,m,note,flush=True)
# covering
cv={}
for r in recs[1 if n==5 else 0:]:
    c=r['cell']; k=(c[0],c[1])
    if 'range' in r or 'Ntop' in r: continue
    cv.setdefault(k,[]).append((c[2],c[3] if c[3] and c[3]<9 else sqrt(c[1])))
ks=sorted(cv); okl=all(a[1]==b[0] for a,b in zip(ks,ks[1:])); okN=all((sorted(cv[k])[0][0]<=(iv[k][0] if k in iv else 1)+1e-7 and sorted(cv[k])[-1][1]>=(iv[k][1] if k in iv else sqrt(k[1]))-1e-7 and all(a[1]>=b[0]-1e-15 for a,b in zip(sorted(cv[k]),sorted(cv[k])[1:]))) for k in ks)
print('n=%d'%n,cnt,'smallest margins',mn,'intervals %d from %.6f to %.10f contiguous %s, N covered %s; problems %d; %.0fs'%(len(ks),ks[0][0],ks[-1][1],okl,okN,len(bad),time.time()-t0))
