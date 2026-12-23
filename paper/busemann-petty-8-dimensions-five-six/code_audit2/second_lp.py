# Curated by Paata Ivanisvili
# Section 7.5: all 105 cells, primal linear programs
import json,sys,time
from lpcore import *
z=json.load(open('../code/second_n6_certificates.json')); D=Dim(6); n=6; t0=time.time(); print('phi %.8f Y %.8f M %.8f'%(D.phi,D.Y,D.M))
mins=[]; bad=[]; cnt={}
def supG(v,x0):                       # sup over x>=x0 of v^7(1/x-x)+(1-x^-6)/3
    a,b=np.full_like(v,.2),np.full_like(v,5.); 
    for _ in range(60): m=(a+b)/2; up=v**7*(m**5+m**7)<2; a=np.where(up,m,a); b=np.where(up,b,m)
    x=np.maximum(x0,a); return v**7*(1/x-x)+(1-x**-6)/3
for i,c in enumerate(z['cells']):
    la,lb,Na,Nb=c['l1'],c['l2'],c['N1'],c['N2']; brk=[c[k] for k in ('x1','x2') if k in c]+list(c.get('lev',[])); P=CellLP(D,la,lb,Na,Nb,ps2=(),ps3=(1,3,4,6,8,12,20),one=False,breaks=brk,G=2401); x=P.x; cnt[c['kind']]=cnt.get(c['kind'],0)+1
    if c['kind']=='empty':
        e=P.maxE(0*x); ok=e is None; print(i,'empty:',ok); bad+=[] if ok else [i]; continue
    if P.maxE(0*x) is None: mins.append((9.,i)); continue
    C=c['C'] if c['kind']=='ball' else c['g'][2]; de,be=(0,0) if c['kind']=='ball' else c['g'][:2]; v=np.unique(np.r_[np.linspace(D.Y/P.smax,D.M/P.smin,20001),np.linspace(.95,1.05,8001)]); v=v[(v>=D.Y/P.smax)&(v<=D.M/P.smin)]
    hh=sqrt(la/8)*np.where(P.smin*v*D.phi>=D.phith[0],np.interp(P.smin*v*D.phi,D.phith,D.chith),sqrt(3))/P.sb   # all theta in [0,1]; M=de+be*(v-1)+C*(v-1)**2
    # gamma from the file: values gl at levels z; admissible?
    lev=[(0.,0.)]
    for a,b in zip(c['z'],c['gl']):
        if b>lev[-1][1]: lev.append((a,b))
    adm=min((M-supG(v,np.maximum(hh,a))-b).min() for a,b in lev)
    if adm<-1e-9: print(i,'gamma not admissible',adm); bad.append(i)
    x1,x2=c['x1'],c['x2']; Q=P.Q; y=P.y; Qh=np.minimum(x,x1)**8-1; Qt=Q-Qh; cp=c['dd']; G=y-cp*Q; Gh=(np.minimum(x,x2)**5-1)-cp*(np.minimum(x,x2)**8-1); Gt=G-Gh; BQ=max(0,P.maxE(Qt)); BG=max(0,P.maxE(np.abs(Gt)))
    ep,ey=c['ep'],c['ey']; k,k0,d0=(c['k'],1.,0.) if c['kind']=='ball' else c['F'][:3]
    E1=(1+ep)*(x**2-k*Qh-k0)**2+20*(1+1/ep)*k*k*BQ*Qt; E2=(1+ey)*(Gh-d0)**2+20*(1+1/ey)*BG*np.abs(Gt)
    Br=0*x
    for X,om in zip(c['lev'],c['om']):
        mu=P.maxE((x>X)*1.0); mu=min(1,max(mu,1e-14))
        for (a0,g0),(a,g) in zip(lev,lev[1:]):
            if X>P.sb*a: Br=Br+om*(g-g0)*D.cap(D.capr(mu)+math.acos(P.sb*a/X))/mu*(x>X)
    if c['kind']=='ball':
        m1=P.minE(x**2); F=x**4+8*(x**4-(1+m1)*x**2+m1)-5*E1-1-2/3*(x**6-1)-Nb**(2/3)*C*(D.nu4**2*y*y+(D.nu2**2-D.nu4**2)*E2)+Na**(2/3)*Br; q=F-16/5*(1-m1)*y-.5*(x-1)**2; w=np.abs(x-1)>1e-3; r=(q[w]/(x[w]-1)**2).min(); print(i,'ball cell [%.4f,%.4f]: min (F1-..-(x-1)^2/2)/(x-1)^2 = %.4f'%(la,lb,r)); bad+=[] if r>0 else [i]; continue
    lo_,hi_=P.minE(x**2),P.maxE(x**2); m=(lo_+hi_)/2; et=(hi_-lo_)/2; N0=c['Nh']
    F=x**4+8*(x**2-m)**2-8*et**2-5*E1-N0**(2/3)-2/3*N0**(-1/3)*(x**6-N0)-Nb**(2/3)*(de+C*(D.nu4**2*y*y+(D.nu2**2-D.nu4**2)*E2))+Na**(2/3)*Br
    e=P.minE(F); mins.append((e,i)); 
    if not e>0: bad.append(i); print(i,'NOT positive',e,la,lb,Na,Nb)
mins.sort(); print(cnt,'bad',bad,'smallest min E F:',[(round(a,6),b) for a,b in mins[:6]],'%.0fs'%(time.time()-t0))
