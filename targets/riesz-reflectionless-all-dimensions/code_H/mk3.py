# Curated by Paata Ivanisvili
# final certificate: several H terms, spline rays, s in [sm-hw,sm+hw]
import qf2
from qf2 import *
from dual import *
A9b=[.05,.12,.2,.35,.5,.65,.8,.88,.95]
def write3(fn,sm,hw,H,Dc,w,kap):
    rw=Dc.ringw(w); rd=lambda x:float('%.9g'%x); kap=round(kap,7)
    with open(fn,'w') as f:
        f.write('# Curated by Paata Ivanisvili. Lines: sm hw ; T kap wT h0 r wa ; number of H terms, then C a tau ; number of rings, then centre c, dx, b=h^2, weight at s=sm\n')
        f.write('%.6f %.6f\n%.9g %.7f %.9g %.9g %.6g %.9g\n%d\n'%(sm,hw,Dc.T,kap,rw[0],Dc.h0,Dc.r,rw[-1],len(H))); f.write(''.join('%.6g %.6g %.6g\n'%tuple(h) for h in H)); keep=[i for i in range(Dc.ng) if abs(rw[1+i])>0]; f.write('%d\n'%len(keep))
        for i in keep: z=Dc.Z[i]; f.write('%d %.6g %.6g %.9g\n'%(int(z[0]),z[1],z[2],rd(rw[1+i]*Dc.nat[i])))
def load3(fn):
    L=[l for l in open(fn) if not l.startswith('#')]; sm,hw=map(float,L[0].split()); v=list(map(float,L[1].split())); nh=int(L[2]); H=[tuple(map(float,l.split())) for l in L[3:3+nh]]; n=int(L[3+nh]); return sm,hw,v,H,np.array([list(map(float,l.split())) for l in L[4+nh:4+nh+n]])
class Ev3:
    def __init__(o,fn,s,Kt=70):
        sm,hw,v,H,A=load3(fn); o.T,o.kap,o.wT,h0,r,wa=v; o.P=Par2(s,H); Z=A[:,:3]; W=W_(Z); sc=np.where(Z[:,0]==1,1.,np.where(W<1,W**(-.75*(s-sm)),W**(-.5*(s-sm)))); hk=h0*r**np.arange(Kt)
        o.Z=np.concatenate([Z,np.stack([0*hk,0*hk,hk**2],1)]); o.w=np.concatenate([A[:,3]*sc,wa*hk**(3-1.5*s)])
    def S(o,Y): N=Nm(o.P,Y); return (2*(K(o.P,Y,o.Z) @ o.w+o.wT*tailK(o.P,Y,o.T))-qf2.gf(o.P,Y)-o.kap*ph(o.P,Y))*N
    def E(o): return o.kap-(o.w @ K(o.P,o.Z,o.Z) @ o.w+2*o.wT*(tailK(o.P,o.Z,o.T) @ o.w)+o.wT**2*tailE(o.P,o.T))
def build(sm,hw,H,mu,fn,A=A9b,De=.7,tx=-6.,oz=-7.,zt=6.,k=1.,lam=1e-4,check=True,**kw):
    b=lambda lo,hi:[(a,De,lo,hi) for a in A]; t=time.time(); Y=fine(k=k); Dc=DicS(sm,b(tx,.4),b(oz,zt),tx=tx,oz=oz,**kw); Ms=[Mat(Par2(sm+d,H),Dc,Y) for d in ((0,-hw,hw) if hw>0 else (0,))]
    w,kap,E,mn,u=solve_d(Ms,mu,lam=lam,main=2 if hw>0 else 0); write3(fn,sm,hw,H,Dc,w,kap); print('sm %.5f hw %.5f mu %.4f rings %d cols %d E(mid,lo,hi) %s kap %.5f min S %.5f wT %.4f wa %.4f max|w| %.2f %.0fs'%(sm,hw,mu,Dc.ng,Dc.n,np.round(E,5),kap,mn,w[0],w[-1],np.abs(w[1:-1]).max(),time.time()-t),flush=True)
    if check:
        Y2=fine(k=.61)
        for d in np.linspace(-hw,hw,5 if hw>0 else 1): e=Ev3(fn,sm+d); v=np.concatenate([e.S(Y2[i:i+1500]) for i in range(0,len(Y2),1500)]); i=np.argmin(v); print('   s %.5f from file: E %.5f min S %.5f at c %d dx %.3g b %.3g'%(sm+d,e.E(),v[i],Y2[i,0],Y2[i,1],Y2[i,2]),flush=True)
if __name__=="__main__":
    sm,hw,mu=map(float,sys.argv[1:4]); H=eval(sys.argv[4]); fn=sys.argv[5]; kw=eval(sys.argv[6]) if len(sys.argv)>6 else {}; build(sm,hw,H,mu,fn,**kw)
