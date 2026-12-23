# Curated by Paata Ivanisvili
"""Builds certificate6.json (floating-point search).  usage: python3 make6.py out.json lambda_start lambda_end"""
from search6 import *
def prange(l1,l2):
    s=Cell(l1,l2,1.,np.sqrt(l2)); a=s.sup('N-',lambda x:-x**6); b=s.sup('N+',lambda x:x**6); return s,a,b
def width(l):
    for a,w in ((1.06,.004),(1.09,.005),(1.12,.006),(1.16,.008),(1.22,.012),(1.32,.02),(1.5,.03),(1.9,.05),(9,.06)):
        if l<a: return w
def run(out,l1,l2max):
    t0=time.time(); strips=[]; recs=[]; z=dict(gm=20.,x1=1.58,ep=.15,x2=1.45,dd=.3,ey=.3) if l1<1.1 else dict(gm=6.,x1=1.8,ep=.2,x2=1.66,dd=.22,ey=.5); z0=dict(z); fac=1.; wN=.002; nsol=0
    save=lambda: json.dump(dict(note='Curated by Paata Ivanisvili',K={str(p):KT[p] for p in PS},strips=strips,cells=recs),open(out,'w'))
    while l1<l2max-1e-9:
        l2=f9(min(l2max,l1+width(l1)*fac)); s0,cl,ch=prange(l1,l2)
        if cl is None or ch is None:
            e=s0.empty()
            if e: e.update(l1=l1,l2=l2,N1=1.0,N2=f9(np.sqrt(l2)+1e-9),ki=s0.ki); strips.append(dict(l1=l1,l2=l2,lo=None,hi=None)); recs.append(e); print('strip',l1,l2,'empty',flush=True); l1=l2; continue
            fac/=1.5; print('strip',l1,l2,'infeasible LP, no certificate',flush=True); 
            if fac<.05: break
            continue
        Nl=max(1.,-cl[0]); Nh=ch[0]; N1=Nl; R=[]; good=True; zz=dict(z)
        while N1<Nh-1e-12:
            N2=f9(min(Nh,N1+wN)); N2=Nh if Nh-N2<.15*wN else N2; s=Cell(l1,l2,N1,N2); e=s.empty(); nsol+=1; r=None
            if e: r=(e['t'],e)
            else:
                b=solve(s,**zz)
                q=zz
                if b[0]<-5: b=solve(s,**z0); q=z0
                if b[0]<.004: b,q=improve(s,q,b,.005,5.)
                if b[0]>.0008:
                    b=solve(s,final=True,**q)
                    if b[0]>=5e-4: r=b; zz=q
            if r is None:
                wN/=1.6
                if wN<2e-4: good=False; break
                continue
            d=r[1]; d.update(l1=l1,l2=l2,N1=N1,N2=N2,ki=s.ki); R.append(d); N1=N2; wN=min(wN*1.4,.05)
        if not good:
            fac/=1.5; wN=.001; print('  strip',l1,l2,'fails at N=%.5f'%N1,'t=%.5f'%b[0],zz,'%.0fs'%(time.time()-t0),flush=True)
            if fac<.08: print('STUCK',flush=True); break
            continue
        strips.append(dict(l1=l1,l2=l2,lo=cl,hi=ch,ki=s0.ki)); recs+=R; z=zz; c=[d for d in R if d['kind']=='cell']; print('[%.5f,%.5f] N[%.5f,%.5f] cells %d (%d empty) min t %.5f'%(l1,l2,Nl,Nh,len(R),len(R)-len(c),min([d['t'] for d in c] or [9])),{k:round(v,3) for k,v in z.items()},'total %d %.0fs'%(len(recs),time.time()-t0),flush=True); l1=l2; fac=min(1.6,fac*1.25); save()
    save(); print('END at',l1,'strips',len(strips),'records',len(recs),flush=True)
if __name__=='__main__': run(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]))
