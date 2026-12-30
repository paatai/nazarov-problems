# Curated by Paata Ivanisvili
import numpy as np, sys, io, contextlib
from multiprocessing import Pool
from flint import acb_mat, acb, arb, ctx
from peaks import setup, ev, val, realzeros
from kern import moments
def Kxx(cl,E,x0):
    idx,c=setup(cl,E,900,x0); return float(val(cl,idx,c,x0).real.log().mid())
def study(q):
    s,k,E=q; m=2*k-1; S=round(s*m*16)/16; cl=[(-S/2,k),(S/2,k)]
    g=np.linspace(0,E[0][0],17); v=[Kxx(cl,E,float(x)) for x in g]; i=int(np.argmax(v)); lo,hi=g[max(0,i-1)],g[min(16,i+1)]
    for _ in range(4):
        gg=np.linspace(lo,hi,7); v=[Kxx(cl,E,float(x)) for x in gg]; i=int(np.argmax(v)); lo,hi=gg[max(0,i-1)],gg[min(6,i+1)]
    x0=float(gg[i]); V=max(v)/(2*m); idx,c=setup(cl,E,1500,x0)
    zE=[realzeros(cl,idx,c,A,B,1500) for (A,B) in E]; t=[z for b in zE for z in b]; lab=['L']*len(zE[0])+['R']*len(zE[1])
    zall=realzeros(cl,idx,c,x0+1e-3,1.0,5000); extra=[z for z in zall if (not t) or min(abs(float((z-w).mid())) for w in t)>1e-6]; ga=[z for z in extra if E[0][1]<float(z.mid())<E[1][0]]; ng=len(ga)
    need=m-len(t); n0=len(t)
    if need<0: return q,x0,V,n0,ng,None
    ga=sorted(ga,key=lambda z:-float(z.mid()))[:need]; t+=ga; lab+=['G']*len(ga)
    if len(t)!=m: return q,x0,V,n0,ng,None
    A=acb_mat([ev(cl,idx,z) for z in t]+[ev(cl,idx,x0)]); rhs=acb_mat([[(-val(cl,idx,c,t[j],1) if i==j else acb(0)) for j in range(m)] for i in range(m+1)]); X=A.solve(rhs)
    xs=[]
    for (a,b) in E:
        gr=np.linspace(a,b,500); v=np.array([float(abs(val(cl,idx,c,float(x))).log().mid()) for x in gr]); xs+=[(float(gr[i]),v[i]) for i in range(len(gr)) if (i==0 or v[i]>=v[i-1]) and (i==len(gr)-1 or v[i]>=v[i+1])]
    mx=max(v for _,v in xs); qd=float((val(cl,idx,c,x0,1)/val(cl,idx,c,x0)).real.mid()); out=[];bad=0
    for x,v in xs:
        e=ev(cl,idx,x); qq=val(cl,idx,c,x); Y=[-float((sum((e[r]*X[r,j] for r in range(m+1)),acb(0))/qq).real.mid()) for j in range(m)]
        L=sum(y for y,l in zip(Y,lab) if l=='L'); R=sum(y for y,l in zip(Y,lab) if l!='L'); D=(qd+R) if x<=E[0][1] else -L
        bad+=sum(1 for y,tt in zip(Y,t) if (float(tt.mid())<x and y<0) or (float(tt.mid())>x and y>0)); out.append(D/m)
    return q,x0,V,n0,ng,(bad,len(xs)*m,max(out),min(out))
if __name__=="__main__":
    Es=[[(.1,.3),(.7,1.)],[(.05,.45),(.8,1.)],[(.3,.4),(.6,1.)]]
    jobs=[(s,12,E) for E in Es for s in (1.5,2.,2.25,2.5,2.75,3.,3.25,3.5,3.75,4.,4.5,5.,6.)]
    with Pool(8) as P:
        for q,x0,V,n0,ng,r in P.imap(study,jobs):
            print("E=%s s=%.2f x*=%.3f V=%.3f zeros in E %d (m=%d), zeros in the gap %d:"%(q[2],q[0],x0,V,n0,2*q[1]-1,ng), "skipped" if r is None else "wrong signs %d/%d, D/m in [%.2f,%.2f]"%(r[0],r[1],r[3],r[2]),flush=True)
