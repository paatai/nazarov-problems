# Curated by Paata Ivanisvili
# EXPLORATORY: python3 test_cells.py n lambda_hat width K cells tau-intervals r1/s0:tf:x0:xt [C1]
# example (tau = 0.2, not closed): python3 test_cells.py 7 1.0 .004 5 0,1 .2-.215 .8:.03:1.0:1.75
import sys; a_=sys.argv[:]; sys.argv=['x',a_[1]]; sys.dont_write_bytecode=True
import p8_truncated as P
from p8_truncated import *
P.OPT['C1']=float(a_[8]) if len(a_)>8 and float(a_[8])>0 else None
la,wd,K=float(a_[2]),float(a_[3]),int(a_[4]); ks=[int(z) for z in a_[5].split(',')]; T=[tuple(float(x) for x in z.split('-')) for z in a_[6].split(',')]; M=[tuple(float(x) for x in z.split(':')) for z in a_[7].split(',')]; t0=time.time()
for t1,t2 in T:
    P.OPT['xt']=M[0][3]
    q=Cell(la,la+wd,t1,t2,1.0,99.0,x0=M[0][2]); f=q.co({n:1}); N1=q.ub(f)[0]; Nm=-q.ub(-f)[0]; Nm=max(1.0,Nm)
    if not np.isfinite(N1): print('lh %.3f tau [%.3f,%.3f]: N'%(la,t1,t2),N1,Nm); continue
    for i in ks:
        a,b=Nm+(N1-Nm)*i/K,Nm+(N1-Nm)*(i+1)/K; p=[.03,-.005,.6,-.02]
        for rr,tf,x0,xt in M:
            P.OPT['xt']=xt; s,v,p2,q=run(la,la+wd,t1,t2,a,b,p,rr,tf,x0); I=getattr(q,'info',{}); w=getattr(q,'law',None)
            print('n %d lh %.3f tau [%.3f,%.3f] N [%.4f,%.4f] x0 %.2f rr %.2f tf %.2f xt %.2f: %s %.5f'%(n,la,t1,t2,a,b,x0,rr,tf,xt,s,v),'plain',getattr(q,'plain',''),'| gx',np.round(getattr(q,'gx',np.zeros(1)),3)[:8:2],'C %.2f th7 %.0f B7 %.3f R %.2f'%(getattr(q,'C',0),getattr(q,'th7',0),getattr(q,'B7',0),q.R),' '.join('%s %.4f'%(k,z) for k,z in I.items()),('LF %s kf %.4f mu %.4f By %.4f'%([int(z) for z in q.LFs],q.kf,q.mu,q.By) if I else ''),[(round(float(q.c[j]),3),float('%.2g'%w[j])) for j in np.nonzero(w>1e-6)[0]][:9] if w is not None else '','%.0fs'%(time.time()-t0),flush=True)
