# Curated by Paata Ivanisvili
# UNFINISHED WORK (n = 6): certified cells downwards from lambda = 1.40, with the broad effect (M3).  Usage: run_down.py 6 1.4 .008 600
import sys; a_=sys.argv[:]; sys.argv=['x',a_[1]]; from p8_n6_partial import *
top,wd,limit=float(a_[2]),float(a_[3]),float(a_[4]); t0=time.time(); p=[.0098,-.02,.17,-.06]; K=8
while time.time()-t0<limit:
    la=round(top-wd,6); q=Cell(la,top,1.0,9.0); f=q.co({n:1}); N1=min(q.ub(f)[0],math.sqrt(top)); Nm=max(1.0,-q.ub(-f)[0]); e=np.linspace(Nm,N1,K+1); ok=True; mn=9; kinds={}
    for a,b in zip(e[:-1],e[1:]):
        good=False
        for rr,tf in ((.9,.06),(.8,.06),(.97,.05)):
            q=Cell(la,top,a,b,rr,tf*(la-1)); o=q.ub(q.co({n:1}))
            if o[0]==-np.inf: good=True; s,v='empty',9; break
            q.N1=min(o[0],q.Nb); q.table(); s,v,p2=q.solve(p,False)
            if s in('F','D1','empty'): good=True; p=p2; break
            if q.levels(0):
                s,v,p3=q.solve(p2,True)
                if s in('F','D1','empty'): good=True; p=p3; s=s+'b'; break
        if not good: ok=False; break
        kinds[s]=kinds.get(s,0)+1
        if s[0]=='F': mn=min(mn,float(v))
    if ok: print('lam [%.4f,%.4f]: %d cells closed'%(la,top,K),kinds,'smallest certified E F %.5f'%mn,'%.0fs'%(time.time()-t0),flush=True); top=la; wd=min(wd*1.3,.01)
    else:
        print('   not closed: lam [%.4f,%.4f] N [%.4f,%.4f] %s %.5f'%(la,top,a,b,s,v),flush=True); wd/=2
        if wd<.0012: break
print('certified down to lam = %.4f, %.0fs'%(top,time.time()-t0))
