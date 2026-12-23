# Curated by Paata Ivanisvili
# Section 7.5, inequality (7.1) in all cells, with the exact function chi (all theta)
import json,sys
from lpcore import *
z=json.load(open('../code/second_n6_certificates.json')); D=Dim(6); worst=(9,None)
# supremum over x>=x0 with a table of x_v (interpolated) and the envelope: value at max(x0,x_v)
xt=np.linspace(.3,4,400001); vt=(2/(xt**5+xt**7))**(1/7); o=np.argsort(vt); xv=lambda v: np.interp(v,vt[o],xt[o]); G=lambda v,x: v**7*(1/x-x)+(1-x**-6)/3
for i,c in enumerate(z['cells']):
    if c['kind']=='empty': continue
    la,lb,Na,Nb=c['l1'],c['l2'],c['N1'],c['N2']; smin=max(1,sqrt(la)/Nb); smax=sqrt(lb)/Na; sb=Nb**(1/6); C=c['C'] if c['kind']=='ball' else c['g'][2]; de,be=(0,0) if c['kind']=='ball' else c['g'][:2]
    v=np.unique(np.r_[np.linspace(D.Y/smax,D.M/smin,20001),np.linspace(.97,1.03,6001)]); v=v[(v>=D.Y/smax)&(v<=D.M/smin)]; ch=np.where(smin*v*D.phi>=D.phith[0],np.interp(smin*v*D.phi,D.phith,D.chith),sqrt(3)); hh=sqrt(la/8)*ch/sb; M=de+be*(v-1)+C*(v-1)**2; X=xv(v)
    lev=[(0.,0.)]
    for a,b in zip(c['z'],c['gl']):
        if b>lev[-1][1]: lev.append((a,b))
    for a,b in lev:
        adm=(M-G(v,np.maximum(np.maximum(hh,a),X))-b).min(); worst=min(worst,(adm,i))
        if adm<-1e-9: print('cell',i,'level',a,b,'not admissible by',adm)
print('phi monotone:',(np.diff(D.phith)>0).all(),' smallest margin of (7.1):',worst,flush=True)
