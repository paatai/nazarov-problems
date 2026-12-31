# Curated by Paata Ivanisvili
"""Audit: compare the certified bounds V_low <= V <= V_up (own code and target code) and Lambda', q, r with the true values from the float candidate."""
import sys; sys.path.insert(0,'.'); sys.path.insert(1,'../code_A')
import numpy as np
import io, contextlib
import own_zones as oz, own_chain, ownlib as L
from ownlib import *
import cand2
import cert_zones as cz, cert_chain as cc, zonelib as zl
d=own_chain.run(verbose=False); L.ctx.prec=420
C=cand2.Cand(4,6)
K=Kx=None; eps=arb(0); own=[]
with contextlib.redirect_stdout(io.StringIO()):
    for i in range(4):
        F=Fn(d['T'][i]); Z=oz.Zone(i,F,d['Z'][i],d['V'][i],K,Kx,eps,own_chain.tz(F,d['Z'][i]),own_chain.gz(Fn(d['T'][i+1]),d['Z'][i+1])); Z.run(); own.append(Z); K,Kx,eps=Z.Kn,Z.Kx,Z.en
    dd=cc.run(verbose=False); zl.init(128); K=Kup=ep=None; tar=[]
    for i in range(4):
        T=+dd['T'][i]; Z=cz.Zone(i,T,+dd['Z'][i],+dd['V'][i],K,Kup,ep,cz.PAR[min(i,4)],+(dd['T'][i+1]/dd['T'][i])); Z.Lnext=cc.gz(+dd['T'][i+1],+dd['Z'][i+1])
        if i==0: Z.eps=arb(0); Z.K=arb("1e30")
        Z.run(); tar.append(Z); K,Kup,ep=Z.Knext,Z.Kupnext,Z.epsnext
for i in range(4):
    z=C.zones[i]; tr,tq=z['th'][0][0],z['th'][-1][1]; ts=np.linspace(tq+1e-6,tr-1e-6,200)
    V=np.array([C.V(i,t)[0] for t in ts])
    for name,Z in (('own',own[i]),('target',tar[i])):
        up=np.array([float(Z.Vup(arb(float(t)))) for t in ts]); lw=np.array([float(Z.Vlow(arb(float(t))).lower()) for t in ts])
        print('zone',i,name,'min(Vup-V)=%.2e max(Vup-V)=%.2e min(V-Vlow)=%.2e max(V-Vlow)=%.2e | lam(r) true %.6f <= Lp %.6f | theta(q)=%.5f > theta(rho)=%.5f'%((up-V).min(),(up-V).max(),(V-lw).min(),(V-lw).max(),z['br'][0],float(Z.Lp),tq,float((Z.xr_ if name=='own' else Z.thr).mid())))
