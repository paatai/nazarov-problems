# Curated by Paata Ivanisvili
# makes a certificate for s in [sm-hw,sm+hw]; one geometric tail at 0 with weight wa h^(3-3s/2)
from qf import *
class Dic1(Dic):
    def __init__(o,*a,**k): Dic.__init__(o,*a,**k); o.n=o.ng+2
    def B(o,s):
        ng=o.ng; Z=o.Z[:ng]; W=W_(Z); sc=np.where(Z[:,0]==1,1.,np.where(W<1,W**(-.75*(s-o.sm)),W**(-.5*(s-o.sm)))); hk=o.h0*o.r**np.arange(o.Kt); a0=3-1.5*s
        w=np.concatenate([o.nat*sc,hk**a0]); rows=np.arange(ng+o.Kt); cols=np.concatenate([1+np.arange(ng),np.full(o.Kt,ng+1)]); return sp_.csr_matrix((w,(rows,cols)),shape=(len(o.Z),o.n))
def make(sm,hw,CH,tH,mu,fn,ygrid=None,main=None,**kw):
    Y=ygr(dt=.4,na=21) if ygrid is None else ygrid; Dc=Dic1(sm,**kw); t=time.time(); Ms=[Mat(Par(sm+d,CH,tH),Dc,Y) for d in ((0,-hw,hw) if hw>0 else (0,))]
    w,kap,E,st=solve(Ms,2 if hw>0 else 0,mu); print('sm %.5f hw %.5f CH %.4f tH %.3f mu %.4f rings %d E(mid,lo,hi) %s kap %.5f %s wT %.5f wa %.5f max|w| %.2f %.0fs'%(sm,hw,CH,tH,mu,Dc.ng,np.round(E,5),kap,st,w[0],w[-1],np.abs(w[1:]).max(),time.time()-t),flush=True)
    rd=lambda x:float('%.9g'%x); kap=round(kap,7); ws=[rd(x*n) for x,n in zip(w[1:-1],Dc.nat)]
    with open(fn,'w') as f:
        f.write('# sm hw ; CH tH T kap wT h0 r wa ; number of rings ; rings: centre c, dx, b=h^2, weight at s=sm (Curated by Paata Ivanisvili)\n')
        f.write('%.6f %.6f\n%.6g %.6g %.9g %.7f %.9g %.9g %.6g %.9g\n%d\n'%(sm,hw,CH,tH,Dc.T,kap,w[0],Dc.h0,Dc.r,w[-1],Dc.ng))
        for z,x in zip(Dc.Z[:Dc.ng],ws): f.write('%d %.6g %.6g %.9g\n'%(int(z[0]),z[1],z[2],x))
    return Dc,Ms,w,kap,E
def load(fn):
    L=[l for l in open(fn) if not l.startswith('#')]; sm,hw=map(float,L[0].split()); v=list(map(float,L[1].split())); n=int(L[2]); A=np.array([list(map(float,l.split())) for l in L[3:3+n]]); return sm,hw,v,A
class Ev:   # independent evaluation of the certificate from the file, for given s
    def __init__(o,fn,s,Kt=70):
        sm,hw,v,A=load(fn); o.CH,o.tH,o.T,o.kap,o.wT,h0,r,wa=v; o.P=Par(s,o.CH,o.tH); Z=A[:,:3]; W=W_(Z); sc=np.where(Z[:,0]==1,1.,np.where(W<1,W**(-.75*(s-sm)),W**(-.5*(s-sm)))); hk=h0*r**np.arange(Kt)
        o.Z=np.concatenate([Z,np.stack([0*hk,0*hk,hk**2],1)]); o.w=np.concatenate([A[:,3]*sc,wa*hk**(3-1.5*s)])
    def S(o,Y): N=Nm(o.P,Y); return (2*(K(o.P,Y,o.Z) @ o.w+o.wT*tailK(o.P,Y,o.T))-gf(o.P,Y)-o.kap*ph(o.P,Y))*N
    def E(o): return o.kap-(o.w @ K(o.P,o.Z,o.Z) @ o.w+2*o.wT*(tailK(o.P,o.Z,o.T) @ o.w)+o.wT**2*tailE(o.P,o.T))
if __name__=="__main__":
    sm,hw,CH,tH,mu=map(float,sys.argv[1:6]); fn=sys.argv[6]; make(sm,hw,CH,tH,mu,fn); Y=ygr(dt=.23,na=37)
    for d in np.linspace(-hw,hw,5): e=Ev(fn,sm+d); v=e.S(Y); i=np.argmin(v); print('   s %.5f from file: E %.5f min S %.5f at c %d dx %.3g b %.3g'%(sm+d,e.E(),v[i],Y[i,0],Y[i,1],Y[i,2]))
