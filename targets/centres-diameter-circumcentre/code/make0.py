# Curated by Paata Ivanisvili
"""Produces certificates of type M0 with SDPA and verifies them with verify0.py.  usage: make0.py d threads delta1 delta2 ... (rational strings like 11/25)"""
import sys,time,pickle,os
import numpy as np, minvd
from minvd import *
from fractions import Fraction
import verify0
def cert(d,dl,cfg=(3,2,2,4,1,2,3,2),threads=1):
    minvd.DIM=d; dl=Fraction(dl); o=Minv(0,*cfg); c=o.cons0(float(dl),(0,1)); c['ineq']=[]; c['supp']=float(dl); nk=len(c['const'])
    M,ph,m,x,sizes,nf,desc=o.solve(c,threads=threads,ret=True); free=x[:nf]; blocks=[]; k=nf; cut=lambda e:(e[0],e[1],e[3],e[4])
    for n,ds in zip(sizes,desc):
        Q=x[k:k+n*n].reshape(n,n); k+=n*n
        if len(ds)==4: name,ball,psi,items=ds; role='P' if psi else 'S'; lo='u' if ball else '1'
        else:
            name,items=ds; lo='LT' if name in ('T0','T1','PT0','PT1') else '1'; role={'T0':'S','T1':'S','PT0':'P','PT1':'P','L':'L','Li':'Li','Lt':'Lt'}[name]
        it=[]
        for q in items:
            if role=='L': (ty,_),e=q; it.append((ty,cut(e)))
            elif role in ('Li','Lt'): it.append(('1',cut(q)))
            else: it.append((q[0],cut(q[1])))
        blocks.append((role,lo,it,Q))
    fr=[]; nm=len(o.mult); j=0
    for name in ('t','s'):
        D={}
        for q in o.mult:
            (e,v),=q.items(); D[cut(e)]=D.get(cut(e),0.0)-(-free[j]*v)*(-1)*(-1) if False else D.get(cut(e),0.0)-free[j]*v; j+=1
        fr.append((name,D))
    for i in range(nk): fr.append(('k%d'%(i+1),{(0,0,0,0):-free[j]})); j+=1
    return dict(d=d,delta=(dl.numerator,dl.denominator),M=float(M),blocks=blocks,free=fr,phase=ph,cfg=cfg)
if __name__=="__main__":
    d=int(sys.argv[1]); th=int(sys.argv[2])
    for a in sys.argv[3:]:
        t0=time.time(); c=cert(d,a,threads=th); t1=time.time(); R,err,sh=verify0.verify(c); dl=float(Fraction(a)); print("d=%d delta=%s M=%.6f rigorous bound %.6f (residual %.1e, shift %.1e) bound/sqrt(2(1+delta))=%.5f %s solve %.0fs verify %.0fs"%(d,a,c['M'],float(R.p)/float(R.q),err,sh,float(R.p)/float(R.q)/np.sqrt(2*(1+dl)),c['phase'],t1-t0,time.time()-t1),flush=True)
