# Curated by Paata Ivanisvili
# UNFINISHED WORK (n = 6): certified cells upwards from lambda = 1.40.  Usage: run_up.py 6 1.4 2.6666667 .02
import sys; a_=sys.argv[:]; sys.argv=['x',a_[1]]; from p8_n6_partial import *
lam,end=float(a_[2]),float(a_[3]); wd=float(a_[4]); t0=time.time(); p=[.0085,-.03,.15,-.1]; tot=0
while lam<end-1e-12:
    lb=min(lam+wd,end); q=Cell(lam,lb,1.0,9.0); f=q.co({n:1}); o=q.ub(f)
    if o[0]==np.inf:                                                          # no law: E(lam x^n - x^{n+2}) > 0 follows from the other constraints
        q.H=q.H[2:]; q.HS=q.HS[2:]; o=(-np.inf,) if -q.ub(-q.co({n:lam,n+2:-1},.1),tries=6)[0]>0 else o
    if o[0]==-np.inf: print('lam [%.4f,%.4f] no law %.0fs'%(lam,lb,time.time()-t0),flush=True); lam=lb; wd=min(wd*1.5,.2); continue
    N1=min(o[0],math.sqrt(lb)); Nm=-q.ub(-f)[0]; edges=np.linspace(max(1.0,Nm),N1,7); ok=True; mn=9; kind={}
    for a,b in zip(edges[:-1],edges[1:]):
        r=run_cell(lam,lb,a,b,p,quick=True); res=r[1][0]
        if not r[0]:
            r=run_cell(lam,lb,a,b,p,rr=.9,quick=True); res=r[1][0]
        if not r[0]: ok=False; break
        p=r[2]; kind[res[0]]=kind.get(res[0],0)+1
        if res[0]=='F': mn=min(mn,res[1])
    if not ok:
        wd/=2
        if wd<.002: print('stops at lam=%.4f N [%.4f,%.4f]:'%(lam,a,b),r[1],'%.0fs'%(time.time()-t0)); break
        continue
    tot+=6; print('lam [%.4f,%.4f]: %d cells closed'%(lam,lb,6),kind,('smallest certified E F %.5f'%mn if mn<9 else ''),'%.0fs'%(time.time()-t0),flush=True); lam=lb; wd=min(wd*1.4,.06)
else: print('COMPLETE',a_[2],end,tot,'cells %.0fs'%(time.time()-t0))
