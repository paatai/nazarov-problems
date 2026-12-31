# Curated by Paata Ivanisvili
import sys,subprocess
sys.path.insert(0,'/tmp/two')
from two import *
def loadB(fn):
    L=[l for l in open(fn) if not l.startswith('#')];sm,hw=map(float,L[0].split());g=list(map(float,L[1].split()));v=list(map(float,L[2].split()));nh=int(L[3]);Ck=[tuple(map(float,l.split())) for l in L[4:4+nh]];n=int(L[4+nh]);return sm,hw,g,v,Ck,np.array([list(map(float,l.split())) for l in L[5+nh:5+nh+n]])
class EvB:
    def __init__(o,fn,s,Kt=70):
        sm,hw,o.g,o.v,Ck,A=loadB(fn);o.P=PT(s,Ck);Z=A[:,:3];W=W_(Z);sc=np.where(Z[:,0]==1,1.,np.where(W<1,W**(-.25*(s-sm)),W**(-.5*(s-sm))));o.T,o.wT,h0,r,wa=o.v;hk=h0*r**np.arange(Kt);o.Z=np.concatenate([Z,np.stack([0*hk,0*hk,hk**2],1)]);o.w=np.concatenate([A[:,3]*sc,wa*hk**(2-s/2)])
    def S(o,Y): P=o.P;X=X_(Y);W=W_(Y);nu=P.s/4 if o.g[1]>0 else (P.s-1)/2;N=X**P.q*(W/(1+W))**nu;return (2*(KT(P,Y,o.Z) @ o.w+o.wT*tK(P,Y,o.T))-o.g[0]*g0f(P,Y)-o.g[1]*ksh(P,Y)-o.g[2]*X**-P.q/(2*P.q)-o.g[3]*psi(P,Y))*N
def Aij(a,b): P=a.P;return a.w @ KT(P,a.Z,b.Z) @ b.w+a.wT*(tK(P,b.Z,b.T) @ b.w)+b.wT*(tK(P,a.Z,a.T) @ a.w)+a.wT*b.wT*tE(P,a.T)
if __name__=="__main__":
    tag=sys.argv[1];rng=np.random.default_rng(3)
    for nd in '0abi':
        fn='B%s_%s.txt'%(tag,nd);sm,hw=loadB(fn)[:2];pts=[]
        for i in range(24):
            c=int(rng.integers(0,2));m=int(rng.integers(-12,-2)) if c else int(rng.integers(-9,12));al=round(rng.uniform(-2,2),3);be=round(rng.uniform(0,4),3) if i%3 else 0.
            if max(abs(al),be**.5)<1: al=1.5
            pts.append((round(sm+rng.uniform(-hw,hw),6),c,m,al,be))
        open('ptsB.txt','w').write(''.join('%.6f %d %d %.3f %.3f\n'%p for p in pts));o=subprocess.run(['./verify_B',fn,'P','ptsB.txt'],capture_output=True,text=True);o=o.stdout.strip().split('\n');d=[]
        for p,l in zip(pts,o):
            x=list(map(float,l.split()));s,c,m,al,be=p;lam=2.**m;v0=EvB(fn,s).S(np.array([[c,lam*al,lam*lam*be]]))[0];d.append(abs(v0-x[0]))
        print(nd,'max difference %.2e'%max(d),'range of values',min(float(l.split()[0]) for l in o),max(float(l.split()[0]) for l in o));print(subprocess.run(['./verify_B',fn,'T','ptsB.txt'],capture_output=True,text=True).stdout.strip()[-200:])
    for a,b in (('0','a'),('a','b'),('b','i')):
        for s in (sm,):
            A,B=EvB('B%s_%s.txt'%(tag,a),s),EvB('B%s_%s.txt'%(tag,b),s);g,h=A.g,B.g;print(a,b,'python matrix at sm: %.6f %.6f %.6f'%(g[2]*g[0]+g[3]*g[1]-Aij(A,A),.5*(g[2]*h[0]+g[3]*h[1]+h[2]*g[0]+h[3]*g[1])-Aij(A,B),h[2]*h[0]+h[3]*h[1]-Aij(B,B)))
