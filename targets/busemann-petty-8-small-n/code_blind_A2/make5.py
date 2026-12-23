# Curated by Paata Ivanisvili
"""Builds certificate5.json (floating-point search): strips in lambda, cells in N, sub-cells in r0=min rho, and the cell of the ball.
usage: python3 make5.py [output file]   (about 8 minutes)"""
from search5 import *
OUT=sys.argv[1] if len(sys.argv)>1 else 'certificate5.json'; D0=1.004; LMAX=2.2193; t0=time.time(); rec=[]; strips=[]; stat=[0,0]
def save(f,strips,rec): f.write('{"note": "Curated by Paata Ivanisvili",\n"strips": [\n'+',\n'.join(json.dumps(z) for z in strips)+'],\n"cells": [\n'+',\n'.join(json.dumps(z) for z in rec)+']}\n')
def ball(l2,rs):
    lo,hi=Nrange(1.0,l2); Nm=hi[0]; ra=rs; x=grid(ra,l2,260); y,X,W,Q,G=funcs(x,1.0,l2,1.0,Nm,ra,None); ac,Gc,th2=curve(1.0,l2,1.0,Nm); far=abs(ac-1)>1e-3
    Cs=max(3.0,(Gc[far]/(ac[far]-1)**2).max())*1.0005; v2=Nm**.8; xf=grid(ra,l2,1500); yf,Xf,Wf,Qf,Gf=funcs(xf,1.0,l2,1.0,Nm,ra,None); q=lpsup(Qf,yf,Gf); q[0]=max(q[0],0)*1.01+3e-6
    s=x-1; ok=abs(s)>2e-3; x,y,X,W,Q,s=[u[ok] for u in (x,y,X,W,Q,s)]; S=W/s;qq=Q/s**2;P=X/s;Y=y/s; k=cp.Variable();d=cp.Variable();t=cp.Variable()
    L=28*S*S-28*q[0]*qq-(.8*x**3+.6*x**2+.4*x+.2)-v2*Cs*Y*Y/64-t
    pr=cp.Problem(cp.Maximize(t),[cp.SOC(L+1,cp.vstack([2*np.sqrt(18)*(S-k*P),2*np.sqrt(3/64*v2*Cs)*(Y-d*P),L-1]),axis=0)]); pr.solve(solver=cp.CLARABEL)
    e=dict(kind='ball',l1=1.0,l2=l2,N1=1.0,N2=Nm,ra=ra,rb=None,Cs=f9(Cs),Q=[f9(v) for v in q],F=[f9(k.value),f9(d.value)],t=float(t.value)); emp=sub(1.0,l2,1.0,Nm,np.sqrt(3/7)*(1-1e-12),rs,[5.])
    return e,emp,hi
def ok(z,N1): return z is not None and (z['kind']=='empty' or z['t']>=max(.004*(N1-1),5e-6))
gs=[5.,5.6]
def gam_list():
    g=gs[0]; return sorted(set([max(0,round(g*.93-.02,3)),round(g,3),round(g*1.07+.02,3)]))
def cover(l1,l2,N1,N2):
    ra=np.sqrt(3*l1/7)*(1-1e-12); out=[]
    for _ in range(9):
        z=sub(l1,l2,N1,N2,ra,None,gam_list()); stat[0]+=1
        if ok(z,N1): out.append(z); gs[0]=z['g'][2] if z['kind']=='cell' else gs[0]; return out
        found=False
        for st in (.10,.07,.05,.036,.026,.018,.012,.008):
            rb=round(ra+st,4)
            if rb>.9: continue
            z=sub(l1,l2,N1,N2,ra,rb,gam_list()); stat[0]+=1
            if ok(z,N1): out.append(z); ra=rb; found=True; break
        if not found: return None
    return None
def nrange_cells(l1,l2,N1,N2,depth=0):
    c=cover(l1,l2,N1,N2)
    if c is not None: return c
    if depth>=4: return None
    m=round((N1+N2)/2,9); a=nrange_cells(l1,l2,N1,m,depth+1)
    if a is None: return None
    b=nrange_cells(l1,l2,m,N2,depth+1); return None if b is None else a+b
if __name__=='__main__':
    for rs in (.72,.73,.735,.74,.75):
        e,emp,hi=ball(D0,rs); print('ball r*=%.3f t=%.4f Cs=%.4f Nmax=%.6f'%(rs,e['t'],e['Cs'],e['N2']),'small r0:',emp['kind'] if emp else None,flush=True)
        if emp and emp['kind']=='empty' and e['t']>.05: break
    rec+= [emp,e]; strips.append(dict(l1=1.0,l2=D0,lo=None,hi=hi)); l1=D0; w=.0015
    while l1<LMAX-1e-9:
        w=min(w*1.5,.12)
        while True:
            l2=round(min(LMAX,l1+w),6); lo,hi=Nrange(l1,l2); Nl,Nh=max(1.0,-lo[0]),hi[0]; c=[]; n=4 if l1<1.4 else 2; ed=[Nl+(Nh-Nl)*u for u in ((0,.12,.3,.6,1) if n==4 else (0,.4,1))]; ed=[f9(v) for v in ed]; ed[0]=min(ed[0],Nl); ed[-1]=max(ed[-1],Nh)
            good=True
            for a,b in zip(ed,ed[1:]):
                z=nrange_cells(l1,l2,a,b, 2 if w>.004 else 0)
                if z is None: good=False; break
                c+=z
            if good: break
            w/=1.6
            if w<2e-4: print('STUCK at',l1,flush=True); sys.exit(1)
        strips.append(dict(l1=l1,l2=l2,lo=lo,hi=hi)); rec+=c; stat[1]+=1
        print('[%.5f,%.5f] N[%.5f,%.5f] sub-cells %d total %d gam %.2f calls %d %.0fs'%(l1,l2,Nl,Nh,len(c),len(rec),gs[0],stat[0],time.time()-t0),flush=True); l1=l2
    save(open(OUT,'w'),strips,rec); print('DONE strips',len(strips),'records',len(rec),flush=True)
