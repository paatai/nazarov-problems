# Curated by Paata Ivanisvili
import sys
exec(open('final.py').read())
import os
fn='/tmp/work/bp5i/gbox_%s_%d_%d.npz'%(cls,n,Mr)
crs='/tmp/work/bp5i/coarse_%s.npz'%cls
lo=np.full(N,.858);hi=np.full(N,1.166)
if os.path.exists(fn): d=np.load(fn);lo,hi=d['lo'],d['hi']
elif os.path.exists(crs) and n>8:
    d=np.load(crs);lo[:]=float(d['lo'].min())-.001;hi[:]=float(d['hi'].max())+.001
    t0=time.time();lo2,hi2=tighten(lo,hi,nodes=[0,AX['5'],AX['3']]);print('axes',lo2[[0,AX['5'],AX['3']]],hi2[[0,AX['5'],AX['3']]],'time for 6 LPs %.1f'%(time.time()-t0),flush=True);lo,hi=lo2,hi2
else:
    for rd in range(5):
        t0=time.time();old=(hi-lo).mean();lo,hi=tighten(lo,hi);print('tighten %d range [%.4f,%.4f] width %.4f time %.1f'%(rd,lo.min(),hi.max(),(hi-lo).mean(),time.time()-t0),flush=True)
        if old-(hi-lo).mean()<3e-4: break
    np.savez(fn,lo=lo,hi=hi)
KT=ks.max()
def attempt(lo,hi,extra,verbose=True):
    U0,Ug,L0,Lg=zrows(lo,hi);P_=system(lo,hi,extra);e0,er=erow(lo,hi)
    zu=np.zeros(len(ks));zl=np.zeros(len(ks))
    for k in range(len(ks)):
        v=P_.max(Ug[k])
        if v is None: return 'inf',None
        zu[k]=U0[k]+v;zl[k]=L0[k]-P_.max(-Lg[k])
    H2=lo.min()**-2
    s=zl+zu;c=np.zeros(ncol);c0=0.
    for k in range(len(ks)):
        w=H2*muk[k]
        if s[k]>=0: c+=w*s[k]*Ug[k];c0+=w*(s[k]*U0[k]-zl[k]*zu[k])
        else: c+=w*s[k]*Lg[k];c0+=w*(s[k]*L0[k]-zl[k]*zu[k])
    v=P_.max(c-er);emin=e0-P_.max(-er)
    return v+c0-e0,dict(emin=emin,zl=zl,zu=zu,crude=H2*(muk*np.maximum(zl**2,zu**2)).sum(),H2=H2,sec=H2*(muk*(zu-zl)**2/4).sum())
if __name__=='__main__':
    t0=time.time();v,inf=attempt(lo,hi,None)
    print('whole region: max(D_psi - e) <= %.5f  e_min %.5f crude %.5f secant loss %.5f H2 %.3f time %.1f'%(v,inf['emin'],inf['crude'],inf['sec'],inf['H2'],time.time()-t0))
    for k in range(min(8,len(ks))): print('  z_%d in [%.4f,%.4f] mu %.2f'%(ks[k],inf['zl'][k],inf['zu'][k],muk[k]))
